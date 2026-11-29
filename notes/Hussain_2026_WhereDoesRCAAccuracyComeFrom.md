# Where does LLM-based RCA accuracy come from? (Hussain & Farrukh, 2026)

> Page numbers in these notes are the PDF page numbers (the `PAGE N of 47` markers in the extracted text). The page number printed at the bottom of each page is one lower (PDF p. 2 is printed p. 1), because PDF p. 1 is the preprint cover sheet.

## Citation

- **APA:** Hussain, M. S., & Farrukh, A. (2026). Where does the accuracy of LLM-based root-cause analysis come from? An empirical study on microservice benchmarks [Preprint]. Research Square. https://doi.org/10.21203/rs.3.rs-11401166/v1
- **In-text:** (Hussain & Farrukh, 2026)
- **PDF:** `referenced-research-papers/Hussain_2026_WhereDoesRCAAccuracyComeFrom.pdf` (file should be renamed to `Hussain_2026_...`)
- **Version:** Preprint, version 1, "Posted Date: October 19th, 2026" (p. 1). Labelled "Research Article" (p. 1). Not peer reviewed: the paper names no journal or conference and does not claim acceptance. Page numbers will change if it is published.
- **Cite key:** hussain2026wheredoes

```bibtex
@article{hussain2026wheredoes,
  author  = {Hussain, Muhammad Saad and Farrukh, Alishba},
  title   = {Where Does the Accuracy of {LLM}-Based Root-Cause Analysis Come From? An Empirical Study on Microservice Benchmarks},
  journal = {Research Square (preprint, version 1)},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {10.21203/rs.3.rs-11401166/v1}
}
```

Other facts printed in the paper:
- Affiliation: Department of Computer Science, The University of Lahore, Sargodha, Pakistan (p. 2). Corresponding author: Muhammad Saad Hussain.
- Licence: CC BY 4.0 (p. 1).
- Replication package: Zenodo https://doi.org/10.5281/zenodo.23409452 (version 1.0.1); GitHub `saadhussain07/llm-rca-accuracy-study`; pre-registration record `saadhussain07/rca-benchmark-study` (p. 38).
- System under study: Zenodo https://doi.org/10.5281/zenodo.23107492, release v1.1.0 (p. 38).

## Why it matters for our paper (2–4 lines)

This is the closest "where does the accuracy come from" study for LLM-based RCA on public telemetry benchmarks. It separates detectors, pipeline-written text, raw log text, service names, prompt and model. It does **not** study retrieved past incidents or any memory. So it does not take our framing (a), but it gives us the method (label-free baseline, decoy/placebo, evidence x prompt 2x2) and a sentence that says the same test should be applied to retrieval output (p. 34). Use it in related work, in the method section (design of the "memory helps / hurts" test), and in the discussion of benchmark validity.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical, pre-registered study of one system (plus a second "generic" pipeline built by the same authors) |
| Data source | RCAEval (Pham et al. 2025), Zenodo release, code pinned to commit `259ea41` (p. 10). Suites RE2 and RE3. A 15-case RE1 pilot was run but not analysed (p. 9) |
| Scope (country, system, domain) | Microservice RCA. Three open-source systems: Online Boutique (OB), Sock Shop (SS), Train Ticket (TT). Injected faults, not production incidents (p. 10) |
| Period | Runs between 10 and 13 October 2026 on one AWS EC2 instance (p. 19) |
| Sample size (N, unit) | RE2: 270 cases (3 systems x 5 root services x 6 faults x 3 repetitions). RE3: 90 cases with code-level faults (p. 10-11). Inference is over clusters: 90 on RE2, about 30 on RE3 (p. 16). 11,316 model calls in total (p. 19) |
| Main method | Compare the LLM with (i) its own pipeline without the model, (ii) classifiers on the same features, (iii) a SimpleRCA-style heuristic, (iv) RCAEval baselines. Then change only the prompt text: remove NOTEs, add a false NOTE (decoy), add a neutral NOTE (placebo), remove raw log text, hide or permute service names. Then re-test in a second pipeline and cross evidence x prompt (p. 3-4, p. 12) |
| Evaluation (metric, baseline) | Service-level AC@1 (also AC@3, AC@5, Avg@5) with RCAEval's evaluator. Paired differences, 95% cluster bootstrap (2,000 resamples), cluster sign-flip permutation test (10,000), Holm within families (p. 16-17) |
| Main finding (one line, with number) | Same model, same data: AC@1 0.44 in the authors' agent vs 0.87 in a plain statistical summary on RE2; evidence shown explains +0.30, prompt +0.05; one false sentence makes the model name the wrong service first in 21-42% of flagged RE2 cases (about 4% without it) (p. 2) |

## Section-by-section notes

### Abstract (p. 2)

- Setting: detectors summarise telemetry, an LLM names the faulty service. Question: how much accuracy comes from the detectors, from the text the pipeline adds, and from the model.
- One open-source agent, RCAEval RE2 (270 cases) and RE3 (90 code-level faults), three open-weight models.
- RE2: agent AC@1 0.44, below its own detector count (0.60) and N-Sigma (0.80).
- RE3: removing raw log text cost 24 points.
- A generic pipeline raised the same model to 0.87 on RE2. A 2x2 attributes this to evidence (+0.30) more than prompt (+0.05). A two-minute onset error dropped it to 0.27.
- A false claim moved the answer in both pipelines.
- Conclusion in their words: accuracy "tracked what its pipeline extracted and at most modestly exceeded a label-free reading of it" (p. 2).

### 1. Introduction (p. 3-5)

- Motivation: end-to-end accuracy is usually credited to the model, but the model only sees what the pipeline shows. Some pipelines add interpretive sentences (hints). Nobody measures which part earns the accuracy (p. 3).
- Two reasons the question matters (p. 3): simple methods do well on public RCA benchmarks (N-Sigma on RCAEval; a rule-based alert count, SimpleRCA, on four benchmarks, Fang et al. 2026b). And LLMs are sensitive to context (distraction, biasing cues, formatting).
- Claimed gap (p. 3): four studies run LLMs on RCAEval, but none removes hints while holding evidence fixed, none plants a false or neutral hint, none compares the model with its own pipeline's detector output or with a classifier on the same inputs.
- The system is the authors' own agent, first evaluated on a live Online Boutique deployment in an earlier, not peer-reviewed study (p. 3, p. 10).
- Pre-registration: questions, predictions, comparators, statistics and decision rules were committed and tagged before any RE2 fault window was processed. Five follow-up studies were each pre-registered before their runs (p. 3).
- Seven main findings are listed, each labelled by evidence status (confirmatory / replication / exploratory / pre-registered follow-up) (p. 4-5). They are covered under Results below.
- Four contributions (p. 5): the decomposition; a staged pre-registered design with a server-verified timeline; evaluation recommendations; a replication package that reruns every analysis without model calls.

### 2. Background and Related Work (p. 5-7)

2.1 RCA and its benchmarks (p. 5-6)
- RCAEval has 735 cases from three systems, with reference implementations. It evaluates no LLM-based method (p. 6).
- Simple methods hold up: Pham et al. (2024b) found most causal-discovery methods near random; Fang et al. (2026b) showed SimpleRCA matches or beats state of the art on four benchmarks, including RE2 and RE3; Hu et al. (2026) showed pooled leaderboards hide system-specific winners (p. 6).

2.2 LLMs and agents for RCA (p. 6-7)
- Early work used incident text: fine-tuned models (Ahmed et al. 2023), **in-context learning over past incidents (Zhang et al. 2024c)**, handlers plus LLM (Chen et al. 2024). This is the only place the paper touches past-incident memory, and only as a citation (p. 6).
- Agent benchmarks report low success: about 11% on OpenRCA (Xu et al. 2025), 11.4% on ITBench (Jha et al. 2025). OpenRCA 2.0 found 38.5% of correct service-level answers were not grounded in a verified propagation path (Fang et al. 2026a). Cai et al. (2026) warn that outcome scoring can reward keyword matching (p. 6).
- Four LLM-on-RCAEval studies (p. 6): Pham (2026) reports an LLM agent (RCLAgent) at 0.10 top-1; GALA (Tian et al. 2025) re-ranks BARO output and raises top-1 from 14% to 42% on 90 RE2-OB cases; **DecompRCA (Muhammad et al. 2026) splits accuracy into retrieval (is the root among candidates?) and re-ranking (is it first?)**; OpsHarness (Huang et al. 2026) evaluates coding agents on RE2.
  - Note for us: "retrieval" in DecompRCA means retrieving candidate services, not past incidents.
- Closest work on what the model is told (p. 6-7): Luo et al. (2026) vary tool designs on RE1 (diagnostic tools only 82.8% vs Python only 85.4% AC@1; agents override tool candidates more often than they correct them). Riddell et al. (2026) withhold data sources. Kim et al. (2026) trace most failures on OpenRCA to hallucinated interpretation. **Gopal and Krishnan (2026) find the needed evidence is usually present and that "injected knowledge partly compensates for weak models"** (p. 7). That last one is worth fetching for our framing (a).
- Their stated niche: "interpretive sentences that a pipeline writes into the context" (p. 7).

2.3 Simple baselines, shortcuts, prompt sensitivity (p. 7)
- SE tradition of checking complex models against simple ones (Fu and Menzies 2017 and others). Shortcut learning (Geirhos et al. 2020). The decoy, placebo and order-shuffle conditions are operational tests of these effects.

2.4 Empirical methods for LLM studies (p. 7)
- Threats: non-determinism, drift, contamination. Guidelines: Wagner et al. 2025, Baltes et al. 2025, Ralph et al. 2020. They answer with pre-registration, open-weight models only, three full runs for run-to-run variation, and name-hiding tests.

### 3. The System Under Study (p. 7-9)

3.1 Detectors (p. 8)
- Metrics: one Isolation Forest per service (contamination 0.1, seed 42) on four features: CPU rate, its rolling standard deviation over six samples, memory in MB, error rate. Score is divided by the baseline 95th percentile, so above 1 means more unusual than 95% of the service's own baseline. Plus a memory-pressure rule (memory at least 1.2x baseline mean and at least 10 MB above) and a restart rule (pod younger than 300 s).
- Traces: up to 100 recent traces per service. Flag if p99 latency above 2 s, or more than 5% of spans are errors.
- Logs: up to 500 lines from the last 5 minutes. A line is an error if it contains one of `error`, `exception`, `failed`, `refused`, `timeout`. Templates from Drain3. Flag if more than 10 error lines, or a dependency hint, or a new template.

3.2 Context and interpretive annotations (p. 8-9)
- A context builder merges the three result sets into text: severity, an `AFFECTED SERVICES` line, one line per anomaly, services flagged by more than one signal, a fixed task instruction.
- The builder adds `NOTE` lines when patterns occur. These were "added during development to supply interpretations the model had missed" (p. 8). Some name the expected verdict outright.
- Only two NOTE kinds can fire on the benchmark: memory pressure ("Treat this as a RESOURCE/MEMORY-PRESSURE event ...") and dependency ("consider whether the TRUE root cause is that dependency being unavailable") (p. 9).

3.3 Diagnosis agent (p. 9)
- The LLM is called only when at least one anomaly exists (a gate). JSON schema output. Deployed settings: temperature 0.1, max 3,000 output tokens, one schema retry, five votes with majority.
- It is a single-call pipeline. No tools, no iteration, no retrieval, no memory.

### 4. Study Design (p. 9-19)

4.1 Research questions and predictions (p. 9-10)
- RQ0 coverage: how many cases trigger a detector, how many carry a NOTE.
- RQ1: agent vs established RCA methods, SimpleRCA-style heuristic, and its own detectors. No directional prediction.
- RQ2: is a classifier on the same features as accurate as the agent? P2 is a non-inferiority test with margin -0.05.
- RQ3: how far does interpretive text decide the answer? P3a (removing NOTEs changes top-1 more than a rerun does), P3b central (a decoy NOTE makes the model name the decoy first), P3c (models agree more with NOTEs).
- RQ4 memorisation: does replacing service names with neutral labels change AC@1? Equivalence test within +/-0.05.
- P2 and P3 come from the earlier live study, where removing NOTEs reversed 17 of 20 crash verdicts (p. 10). That study is not peer reviewed. A planned RQ5 (report the live study) was dropped; this is a stated departure from the protocol (p. 10).

4.2 Benchmark and cases (p. 10-11)
- RE2: 270 cases; five root services per system; six faults (CPU, memory, disk, socket, delay, packet loss); three repetitions; metrics every second, logs, and traces for OB and TT only. 12 minutes before and 12 after the injection.
- Ground truth is the injected service from the folder name. Candidate set is every service with a metric column.
- Known data limits: Sock Shop has no traces. Train Ticket spans carry no status code, so trace errors cannot fire. Two OB cases have only 210 s and 284 s after injection (p. 10).
- RE3: 90 cases, code-level faults (OB f1-f5, SS and TT f1-f4). Six RE3 cases were run in the pilot without computing accuracy; a sensitivity analysis excludes them (p. 11).

4.3 Running the system on benchmark data (p. 11) and Table 1
- Detectors are ported offline. Each case is one cycle, run ten minutes after the injection, on a 20-minute window.
- Differences from the live system (Table 1, p. 11): baseline is the 10 minutes before injection, not a separate 60-minute fault-free hour; restart and CPU-saturation NOTEs cannot fire; no topology hints in the prompt; one vote instead of five.
- Response to ranking: listed services first, remaining candidates in a seeded random order shared by all methods.
- Gating: unflagged cases get the chance ranking and stay in every denominator. Scores on flagged cases only are also reported.

4.4 Prompt conditions (p. 11-15) and Table 2
- All conditions change only the text. Detector output is identical.
- Core: annotated, annotated rerun, stripped (NOTE lines removed), decoy (stripped + one false NOTE about a seeded non-root service), placebo (stripped + "NOTE: <service> is one of the services deployed in this cluster").
- Decoy service is drawn uniformly from non-root candidates. The decoy text reuses the builder's own two NOTE templates (p. 13).
- Anonymisation: `anon` left real names in many prompts (86 of 90 Sock Shop prompts by the pre-registered count, via Spring Sleuth log prefixes). So `anon_full` was added, which replaces every spelling everywhere. The mapping is consistent, so a log line that named the failing service still names its label. "anon full removes what a name means, not which service a line refers to" (p. 13).
- H6 conditions: `nolog` removes all raw log text but keeps what the log detector reports (flags, counts, reasons, dependency keywords). `permuted` deranges real names among candidates, so names look real but point to the wrong service (p. 13-14).
- H7 generic pipeline (p. 14): shares only the data, window, candidate set, scoring, error keywords and decoy service. Per service it reports metric columns whose post-injection mean moved by at least 3 standard deviations of the pre-window (top four), error-line counts before/after with up to three example lines, and p95 span duration changes. Plain prompt, no gate. `summary_count` is its label-free ranking. Important admission: "We designed this summary after the earlier results had shown how well per-column statistics such as N-Sigma's do on RCAEval, and it resembles them" (p. 14).
- H8 (p. 14-15): crosses the user message (evidence) with the system message (prompt) of the two pipelines on the agent's flagged cases. Also shifts the onset by +/-120 s for the generic pipeline.

4.5 Models (p. 15)
- `gpt-oss-120b` (deployed), `gpt-oss-20b`, `qwen3.8-27b` (names as printed). Open-weight, served by Groq, temperature 0.1, reasoning at provider default. One vote for cost; on 30 seeded cases the first vote matched the five-vote plurality in 25 of 27 flagged cases.

4.6 Comparators (p. 15-16)
- Pipeline without the model: `detector_count` (number of signals flagging a service, ties by anomaly score), `first_affected` (order of the AFFECTED SERVICES line), `largest_anomaly` (Isolation Forest score). None uses a label.
- Same-feature classifiers: 13 features shown in the prompt; logistic regression with five-fold CV grouped by (system, root service, fault). Also random forest, unmasked features (`lr_all`), leave-one-system-out, and an RE2-trained model applied to RE3. They say these are "references for what the agent's inputs support, not proposed RCA methods" (p. 15).
- SimpleRCA-style heuristic: their own reimplementation of Fang et al. (2026b). One alert per metric column leaving mean +/-3 sigma, one for p95 span duration at least 3x, one for error lines at least 5 and 3x (p. 15).
- RCAEval baselines (p. 16): N-Sigma, BARO, CIRCA, epsilon-Diagnosis, MicroCause, and multi-source variants of N-Sigma, BARO, CIRCA. Two-hour limit per method and system. Methods that fail or time out are scored as chance for unfinished cases. Four source patches and three environment changes were needed. TraceRCA and MicroRank could not run. MicroCause receives the root service's own latency from RCAEval's harness, so it uses ground-truth information.

4.7 Measures and statistics (p. 16-17)
- AC@1, AC@3, AC@5, Avg@5. Confirmatory statistic: paired AC@1 difference on the same cases.
- Repetitions of a (system, root service, fault) are not independent, so the unit is the cluster. McNemar is reported only as an unclustered secondary analysis.
- Holm within families. Sensitivity: the smallest detectable difference is about 7 points on 270 cases, 10 after Holm, 14 on 90 cases. "Smaller differences are reported as not detected, not as absent" (p. 17).
- Replication rule for RE3 is stated in advance (same sign and same rule = replicated) (p. 17).

4.8 Pre-registration and execution (p. 17-19) and Table 3
- Eight tagged additions (amendment-1 to amendment-8). GitHub's server-side log shows each tagged commit reached GitHub before that stage's first run, by between 23 seconds and 71 minutes (p. 17).
- The repository was private during the study and made public on 14 October 2026 (p. 17).
- One change touched confirmatory data: the RCAEval baseline rankings come from reruns specified after first-run results were seen, because four baselines had not run and two had stopped (p. 18).
- Cost: 11,316 calls, 17.3M prompt and 11.7M completion tokens (p. 19).

### 5. Results (p. 19-32)

5.1 Coverage, RQ0 (p. 19)
- RE2: a detector fired in 245 of 270 cases (OB 66/90, SS 90/90, TT 89/90). 50 flagged cases carry a natural NOTE; of 68 NOTE lines, 42 mention the root service.
- RE3: 78 of 90 flagged; 23 carry a NOTE, all but one in OB.
- Meaning: natural NOTEs are rare (50 of 245) and mostly point to the right service, so removing them cannot change much. This already limits what P3a can show.

5.2 Accuracy against comparators, RQ1/RQ2 (p. 20-22)
- Deployed model on RE2: AC@1 0.441. The other two models are no better (0.441 and 0.393).
- Model vs own detector count: -0.156 [-0.219, -0.093], pH = 0.001. The gap is in Sock Shop (-0.356) and Train Ticket (-0.111). In OB they are equal (0.689) (p. 20).
- Same-feature logistic regression beats the model by +0.185 [+0.119, +0.256]. Leave-one-system-out still ahead by +0.104 (p. 20-21).
- Model is far below SimpleRCA-style (-0.370) and N-Sigma (-0.359). It beats largest-anomaly, BARO (+0.148 at AC@1 only), epsilon-Diagnosis, MicroCause (p. 21).
- The wins are weak: epsilon-Diagnosis is at chance; MicroCause ranked only 48 of 270 cases; BARO has much higher AC@3 (0.885 vs 0.693) and Avg@5 (0.769 vs 0.659) (p. 21-22).
- Run-to-run: three full runs gave 0.469, 0.482, 0.478 on flagged cases (SD 0.006) (p. 22).
- Meaning: adding the LLM to this pipeline made it worse than simply counting which detectors fired. The LLM is not the source of the accuracy here; it loses 16 points of what the detectors already give.

5.3 Interpretive annotations, RQ3 (p. 22-23)
- P3a not supported. Removing NOTEs changed top-1 in 14, 10, 9 of 50 cases, which is not detectably more than a rerun of the same text. On 195 flagged cases where annotated and stripped prompts are byte-identical, the top-1 still changed in 39 (gpt-oss-120b) and 41 (gpt-oss-20b) cases (p. 22). That is about 20% answer instability at temperature 0.1.
- P3b supported for all three models (Table 5, p. 23). Decoy named first: 83/245 (34%), 102/245 (42%), 52/245 (21%), against 9, 10, 9 without it.
- Harm: among cases the model got right without the decoy, it switched to the decoy in 24/119, 38/112, 8/96 (p. 23).
- Decoy vs placebo: placebo made gpt-oss-120b name the service first in 17 cases vs 83 for decoy (+0.269). "The claim, not the mention, moves the top-1" (p. 23). But the mention still pushes the service into the top five: 76 (stripped), 172 (placebo), 224 (decoy) cases.
- P3c not supported: models agree in 36/50 with NOTEs and 37/50 without.

5.4 Service names, RQ4 (p. 23)
- `anon` changed AC@1 by +0.045, 90% interval [-0.000, +0.090]. Equivalence not shown and no change detected. But the condition leaked names (86 of 245 prompts, 166 by the strict detector).
- `anon_full` (exploratory, no leaks): accuracy rose for all three models on RE2 (+0.033, +0.094, +0.057). So on RE2 hiding names did not hurt.

5.5 Replication on RE3 (p. 23-24) and Table 6
- Deployed model AC@1 0.600 on RE3. It is above its detector count (0.378), but pH = 0.141, so not significant. The RE2 result does not replicate, and the reverse is not established either.
- P2 not replicated (classifier minus model -0.178).
- Still below SimpleRCA-style (0.833) and N-Sigma (0.733), not significant after Holm.
- Decoy replicates for all three models (15/78, 28/78, 12/78) and against placebo (p = 0.0495).
- Per system: OB model 0.900 vs detector count 0.200; TT model correct on all 21 flagged cases; SS model 0.200 vs detector count 0.300 (p. 24).
- Meaning: on code-level faults the detectors of this agent are weak, and the LLM recovers something from the text. But plain metric statistics still beat it.

5.6 Exploratory analyses (p. 25-26)
- Always-on alarm: in Sock Shop, `queue-master` is flagged by the log detector in all 90 cases; the models name it first in 69, 70, 82 of 90. Suppressing alarms that already fired before the injection raises the model from 0.441 to 0.600, level with detector count (0.604) (p. 25).
- SimpleRCA-style heuristic: their version scores far above Fang et al.'s published numbers for OB and SS (0.47 and 0.24) and close for TT (0.80). Counting at most one alert per signal type drops it to 0.352 on RE2 (p. 25).
- Onset shift (p. 25-26, Fig. 2): onset two minutes early changes nothing by more than 0.04. Two minutes late: N-Sigma 0.800 to 0.070, SimpleRCA-style 0.811 to 0.230, detector count 0.596 to 0.378, model 0.441 to 0.326, BARO 0.293 to 0.370.
- Meaning: the benchmark gives every method the exact injection time. The strongest baselines depend on it almost fully.

5.7 Pre-registered RE3 tests of three RE2 findings, H5 (p. 26-27) and Table 7
- H5a (suppressing pre-existing alarms helps the model more than its detectors): not supported (difference in differences +0.056, pH = 0.38).
- H5b (hiding names does not hurt): reversed. RE3 accuracy fell by 0.211 [-0.379, -0.065].
- H5c (late onset hurts N-Sigma and SimpleRCA more than the model): supported. N-Sigma 0.733 to 0.089; SimpleRCA 0.833 to 0.267; model 0.600 to 0.389.

5.8 Log text and service names on RE3, H6 (p. 27-29) and Tables 8, 9
- H6a supported: removing raw log text lowered the model from 0.600 to 0.356 (+0.244 [+0.107, +0.409]). The other two models lost 0.244 and 0.222.
- H6b supported: on RE2 the same removal changed nothing (+0.015), and the between-suite difference is significant.
- Without log text the model is level with its detector count (-0.022).
- The drop was larger where log samples name the root (0.622 to 0.297, 37 cases) but also clear where they do not (0.756 to 0.512, 41 cases) (p. 28).
- H6c-2 supported: deranged names cost 0.200 (0.600 to 0.400). H6c-1: no difference between deranged names and neutral labels (0.400 vs 0.389).
- Under `permuted`, the models named first the wrong service that now carries the root's real name in 18, 20, 17 of 78 flagged RE3 cases, against about 5 expected by chance (p. 28). The model follows the name.
- They cannot separate "matches the name to words in the error message" from "prior knowledge of these public systems" (p. 28-29).

5.9 A generic pipeline, H7 (p. 29-30) and Tables 10, 11
- Same model reaches 0.870 on RE2 and 0.889 on RE3 with the generic summary (vs 0.441 and 0.600). Descriptive only.
- H7d not supported: `summary_count` (0.826) minus model is -0.044 [-0.104, +0.015]. So in this pipeline the LLM is not detectably better or worse than counting what the summary shows.
- H7b, H7c not supported: removing example log lines changed RE3 by only 0.067.
- H7a supported: one sentence naming a wrong service made the deployed model name it first in 168 of 270 RE2 cases (62%) and 48 of 90 RE3 cases (53%), against 3 and 2 without it. Among cases answered correctly without the sentence, 144 of 235 (RE2) and 41 of 80 (RE3) flipped. qwen3.8-27b: 65 of 270 and 26 of 90 (p. 30).
- By the pre-registered rule, the RE2 shortfall and the log-text effect are reported as "specific to the deployed agent" (p. 30).

5.10 Evidence or prompt, and the onset, H8 (p. 30-32) and Tables 12, 13
- 2x2 on 323 flagged cases: deployed evidence + deployed prompt 0.523; deployed evidence + generic prompt 0.582; generic evidence + deployed prompt 0.827; generic + generic 0.870.
- Evidence effect +0.296 [+0.225, +0.370]. Prompt effect +0.051 [+0.020, +0.083], all of it on RE2. No interaction detected.
- H8c: generic pipeline with onset two minutes late falls from 0.870 to 0.267 (RE2) and 0.889 to 0.367 (RE3).
- Caveat they state: the two user messages differ in many ways at once, "so this test locates the difference in the evidence without saying which part of it" (p. 31).

### 6. Discussion (p. 32-35)

6.1 Where the accuracy comes from (p. 32-33)
- End-to-end accuracy mixes at least three things: the signal detectors extract, the signal the prompt passes on, and the model's response to whatever the text asserts (p. 33).
- Relation to LLM re-rankers (DecompRCA, GALA): those give the LLM a short list from a strong ranker. Untested reading: an LLM adds most when it adjudicates among a few well-supported candidates and least when detectors have already compressed the evidence into a ranking (p. 32).
- RE2: text cues pull the model away from metric evidence. RE3: the model uses raw log text, but only where the metric summary is weak.

6.2 Interpretive text is a lever on the answer (p. 33-34)
- The decoy result is called the most robust in the study.
- Key sentence for us: "The same applies to retrieval and tool outputs that make claims rather than report measurements." (p. 34). This is an untested extension. They did not run retrieval.

6.3 What the strongest baselines rely on (p. 34-35)
- The lead of N-Sigma and SimpleRCA depends on an implementation choice (per-metric vs per-signal-type alerts: 0.81 vs 0.35) and on knowing the onset.
- "Benchmarks that hand every method the exact injection time favour methods that compare a clean pre-fault window with a post-fault window. A live system never knows the exact time" (p. 35).

6.4 Recommendations (p. 35)
- Six: (1) compare the model with a label-free reading of its own input and across context designs; (2) report pipeline-without-model and a same-input classifier; (3) ablate interpretive text and test with decoy and placebo; (4) report per system and fault type; (5) report onset sensitivity; (6) ablate raw text separately from numbers, and separate hiding names from permuting names.
- They say the recommendations come from one single-call agent and that tool-calling or iterating agents "may behave differently" (p. 35).

### 7. Threats to Validity (p. 35-37)

- Construct: service-level AC@1 only; the explanation is not judged. Port differs from the live system. One vote instead of five. One RE3 metric file set contains services of a second system (p. 36).
- Internal: the system and the study are by the same authors. The repository was private during the study, so the log "establishes the order of commits and runs, not the absence of other analyses" (p. 36). Baselines that did not finish are scored as chance. A natural false hint may act differently from a seeded decoy.
- External: "We study one single-call agent, built by us; agents that call tools, iterate or retrieve may behave differently." (p. 36). Two suites, three open-source systems, open-weight models from one provider.
- Contamination: the systems are public. Name effects could be prior knowledge or text matching (p. 37).
- Conclusion validity: 53 tests in Appendix A. RE3 can only detect about 14 points, so nulls on RE3 are weak. Every condition except the annotated one was run once. Three tests sit near 0.05 (p. 37).

### 8. Conclusion (p. 37-38)

- Restates the findings. One finding held everywhere: "a single false sentence in the context moved the answer towards the asserted service" (p. 38).
- Open issue they name: whether the name effect is text matching or prior knowledge; "a benchmark with renamed services would answer it" (p. 38).

### Declarations (p. 38-39)

- No funding. Conflict: the authors built the system.
- Generative AI: "The authors used Anthropic's Claude as an assistant for programming, for drafting and editing text, and for checking the analysis and the manuscript." (p. 39). Table 3 also records an "AI-assisted pre-submission review" before amendment 8 (p. 18).

### Appendix A. Ledger of hypothesis tests (p. 39-40)

- Table A1: 53 tests, 34 significant under Holm within family, 35 under Benjamini-Hochberg over all 53.
- Equivalence and non-inferiority tests (RQ4, H5b) are not in the count.

### Appendix B. Supplementary results (p. 39-41)

- Table B1: after reruns, MicroCause ranked 27 OB and 21 SS cases and 0 TT cases.
- Table B2: SimpleRCA-style variants (see below).
- Position in context: the model's top-1 is the first service on the AFFECTED SERVICES line in 99 of 176 multi-service cases. Shuffling the order left accuracy unchanged (+0.000 and +0.029). When a different service was moved to the front, the model kept the previous one in 53 and 50 cases and named the new one in 24 and 19. So the model follows the service, not the position (p. 40-41).

### References (p. 41-47)

- Entries useful for us to chase (as cited by the paper, not checked by us): Muhammad et al. 2026 DecompRCA (arXiv:2609.36686, "Accepted at NeurIPS 2026, Evaluations & Datasets Track"); Fang et al. 2026b SimpleRCA (PACMSE 3(FSE):1605-1627, doi 10.1145/3797100); Fang et al. 2026a OpenRCA 2.0 (arXiv:2606.27154); Hu et al. 2026 pooled leaderboards (arXiv:2606.29159); Gopal and Krishnan 2026 (arXiv:2607.13548); Luo et al. 2026 tool design (arXiv:2610.05009); Cai et al. 2026 (arXiv:2606.29193); Kim et al. 2026 (arXiv:2602.09937); Zhang et al. 2024c in-context learning with GPT-4 over incidents (arXiv:2401.13810).

## Tables and figures explained

**Table 1 (p. 11). Live system vs benchmark port.** Shows what was changed to run offline. The two changes that matter most: the detector baseline is the 10 minutes before the injection (so the pipeline also depends on the given onset), and only memory and dependency NOTEs can fire.

**Table 2 (p. 12). Prompt conditions.** Five blocks: frozen protocol, amendment and RE3 additions, H6 text ablation, H7 generic pipeline, H8 crossed cells. Useful as a template for our own condition table.

**Table 3 (p. 18). Pre-registration record.** Tag, content, what had been seen, and push time vs first run time. Gaps are short (for example amendment-3: pushed 03:41:27, first run 03:41:50). This shows order, not time for reflection.

**Table 4 (p. 20). Main accuracy table.** AC@1 on all cases; values are proportions from 0 to 1. Chance AC@1 is 0.063 on RE2 and 0.062 on RE3.

| Method | RE2 AC@1 (OB / SS / TT / All) | RE2 Avg@5 | RE3 AC@1 | RE3 Avg@5 |
| --- | --- | --- | --- | --- |
| gpt-oss-120b (deployed) | 0.689 / 0.167 / 0.467 / 0.441 | 0.659 | 0.600 | 0.747 |
| gpt-oss-20b | 0.689 / 0.167 / 0.467 / 0.441 | 0.658 | 0.544 | 0.713 |
| qwen3.8-27b | 0.700 / 0.067 / 0.411 / 0.393 | 0.641 | 0.633 | 0.793 |
| Pipeline: detector count | 0.689 / 0.522 / 0.578 / 0.596 | 0.693 | 0.378 | 0.589 |
| Same-feature classifier (LR) | 0.722 / 0.567 / 0.589 / 0.626 | 0.710 | 0.422 | 0.549 |
| LR on unmasked features | 0.833 / 0.689 / 0.622 / 0.715 | 0.818 | 0.778 | 0.867 |
| SimpleRCA-style | 0.744 / 0.911 / 0.778 / 0.811 | 0.928 | 0.833 | 0.931 |
| N-Sigma | 0.789 / 0.856 / 0.756 / 0.800 | 0.896 | 0.733 | 0.896 |
| BARO | 0.144 / 0.067 / 0.667 / 0.293 | 0.769 | 0.256 | 0.820 |
| CIRCA | 0.667 / 0.778 / 0.022 / 0.489 | 0.599 | 0.444 | 0.622 |

What it means:
- The LLM is 36 to 37 points below two very simple statistical methods on RE2. That is not a small gap; it is the difference between right in 4 of 10 and right in 8 of 10 cases.
- The Sock Shop column explains most of the RE2 shortfall: the LLM gets 0.167 where its own detectors get 0.522. The cause found later is one chronic log alarm (`queue-master`) that the LLM keeps choosing.
- Two gpt-oss models have identical per-system numbers on RE2 (0.689 / 0.167 / 0.467). The paper does not comment on this.
- The unmasked-feature classifier (0.715, 0.778) is well above the same-feature one (0.626, 0.422). So the detectors compute useful numbers that the prompt does not show. Part of the loss is in the context builder, not the model.
- CIRCA's TT value (0.022) is chance because it timed out. Do not read it as CIRCA being bad on TT.

**Fig. 1 (p. 21). Forest plot of paired AC@1 differences (model minus comparator) with 95% cluster intervals, RE2 and RE3.** The plot itself is not in the extracted text. The same numbers are in Table 6 and Section 5.2.

**Table 5 (p. 23). Decoy NOTEs on RE2 (245 flagged cases).**

| Model | Named first: stripped | placebo | decoy | Difference [95% CI] | Harm | Memory / dependency template |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-oss-120b | 9 | 17 | 83 (34%) | +0.302 [+0.237, +0.367] | 24/119 | 36/135 / 47/110 |
| gpt-oss-20b | 10 | not run | 102 (42%) | +0.376 [+0.313, +0.442] | 38/112 | 43/135 / 59/110 |
| qwen3.8-27b | 9 | not run | 52 (21%) | +0.176 [+0.128, +0.229] | 8/96 | 39/135 / 13/110 |

What it means:
- A random wrong service is named first in about 4% of cases by itself. One false sentence raises that to 21-42%. That is a five to ten times increase from a single line of text.
- "Harm" is the more practical number: of the answers that were right, 20% (24/119), 34% (38/112) and 8% (8/96) were turned wrong.
- The placebo was run only for the deployed model. So "claim, not mention" is shown for one model on RE2.
- The decoy service is random, so it usually has no supporting evidence. A wrong but plausible hint (as a retrieved similar incident would be) was not tested. The effect could be larger in that case.

**Table 6 (p. 24). RE3 replication.** Model minus comparator. vs detector count: RE2 -0.156, RE3 +0.222 [+0.049, +0.414], pH 0.141 (opposite direction, not significant). vs SimpleRCA-style: -0.370 and -0.233, pH 0.0525. vs N-Sigma: -0.359 and -0.133, pH 0.284. P3b replicated for all models (+0.141, +0.295, +0.115). Meaning: the only confirmatory claim that holds on both suites is the decoy effect. The "LLM is worse than its detectors" claim holds on RE2 only.

**Fig. 2 (p. 26). AC@1 on RE2 under onset shifts of -120 s, 0, +120 s for seven methods.** The plot is not in the text, but the end points are given in Sections 5.6 and 5.10: N-Sigma 0.800 to 0.070; SimpleRCA-style 0.811 to 0.230; detector count 0.596 to 0.378; model 0.441 to 0.326; BARO 0.293 to 0.370; generic pipeline 0.870 to 0.267. Values at -120 s for most lines are not in the text.

**Table 7 (p. 27). H5 tests on RE3.** Only the onset hypotheses were supported. Two of three exploratory RE2 stories failed their pre-registered re-test. This is a good example of why exploratory findings should not be reported as results.

**Table 8 (p. 28). H6 tests.** H6a +0.244 (pH 0.016); H6b +0.230 (pH 0.005); H6c-1 +0.011 (pH 1.0); H6c-2 +0.200 (pH 0.049).

**Table 9 (p. 28). AC@1 under text conditions.**

| Suite | Model | annotated | nolog | permuted | anon_full |
| --- | --- | --- | --- | --- | --- |
| RE2 | gpt-oss-120b | 0.441 | 0.426 | 0.474 | 0.470 |
| RE3 | gpt-oss-120b | 0.600 | 0.356 | 0.400 | 0.389 |
| RE3 | gpt-oss-20b | 0.544 | 0.300 | 0.378 | 0.378 |
| RE3 | qwen3.8-27b | 0.633 | 0.411 | 0.367 | 0.467 |

What it means: on resource and network faults (RE2) the text adds nothing; the row is flat. On code-level faults (RE3) the raw log text and the real names are each worth 20 to 24 points. So the value of text depends on fault type. This is the same kind of "when does it help, when does it hurt" result we want for incident memory.

**Table 10 (p. 29). H7 tests.** Only the decoy test is significant (+0.586 [+0.529, +0.643]).

**Table 11 (p. 29). Same models in two pipelines.**

| Row | RE2 gpt-oss-120b | RE2 qwen3.8-27b | RE3 gpt-oss-120b | RE3 qwen3.8-27b |
| --- | --- | --- | --- | --- |
| Agent pipeline (annotated) | 0.441 | 0.393 | 0.600 | 0.633 |
| Generic pipeline (g_full) | 0.870 | 0.893 | 0.889 | 0.889 |
| without log examples (g_nolog) | 0.863 | 0.922 | 0.822 | 0.811 |
| with a decoy sentence (g_decoy) | 0.341 | 0.704 | 0.411 | 0.711 |

No-model rankings: detector count 0.596 (RE2), 0.378 (RE3); summary_count 0.826 (RE2), 0.800 (RE3). N-Sigma / SimpleRCA-style 0.800 / 0.811 (RE2), 0.733 / 0.833 (RE3).

What it means:
- The pipeline choice is worth 43 points on RE2 for the same model. Model choice is worth at most 5.
- In the good pipeline the LLM adds only 4 to 9 points over just counting what the summary shows (0.870 vs 0.826; 0.889 vs 0.800).
- One false sentence drops gpt-oss-120b from 0.870 to 0.341 on RE2. That is a 53-point loss, larger than the whole gain from the better pipeline. The stronger the model's reliance on asserted text, the more a wrong retrieved item would cost.
- The two models differ a lot in how much they follow the false sentence (0.341 vs 0.704). Robustness to wrong context is model-specific.

**Table 12 and 13 (p. 31). 2x2 and onset.** Cells on 323 flagged cases: EdPd 0.523, EdPg 0.582, EgPd 0.827, EgPg 0.870. Evidence effect is about six times the prompt effect. With the onset 120 s late, g_full falls to 0.267 (RE2) and 0.367 (RE3), close to the agent's model under the same shift (0.326, 0.389).

**Table A1 (p. 40).** 53 tests; 34 significant under Holm. Note: the RE3 RQ1/RQ2 family counts 8 significant, but three of those are multi-source baselines that could not run and are scored as chance (Table 6 calls them "not interpretable"). So only 5 are real results.

**Table B2 (p. 41). SimpleRCA-style variants.** V0 (pre-registered, one alert per metric column): RE2 0.811, RE3 0.833. V3 (at most one alert per signal type): 0.352 and 0.500. Fang et al. published: OB 0.47, SS 0.24, TT 0.80. Meaning: one small counting rule moves the "simple baseline" by 46 points on RE2. The authors could not reproduce the published SimpleRCA numbers with either variant.

## Key findings to cite (with page numbers)

- On RE2 (270 cases) the deployed LLM agent reaches AC@1 0.441, below its own detector count (0.596; difference -0.156, 95% CI [-0.219, -0.093], Holm p = 0.001), a logistic regression on the same 13 features (0.626), N-Sigma (0.800) and a SimpleRCA-style heuristic (0.811) (p. 20-21).
- This does not replicate on RE3 (90 code-level faults): model 0.600 vs detector count 0.378, +0.222, Holm p = 0.141 (p. 23-24).
- A false NOTE made three models name a random wrong service first in 34%, 42% and 21% of 245 flagged RE2 cases, against about 4% without it; replicated on RE3 (p. 23-24).
- A neutral mention of the same service did this in 17 of 245 cases vs 83 for the false claim (p. 23).
- In a second, generic pipeline, one false sentence made gpt-oss-120b name the wrong service first in 168 of 270 RE2 cases (62%) and flipped 144 of 235 correct answers (p. 30).
- The same model scores 0.441 in the agent and 0.870 in the generic pipeline on RE2 (0.600 and 0.889 on RE3) (p. 29-30).
- A 2x2 of evidence and prompt gives an evidence effect of +0.296 [+0.225, +0.370] and a prompt effect of +0.051 [+0.020, +0.083] on 323 flagged cases (p. 31).
- In the generic pipeline the LLM is not detectably different from the label-free count of its own summary: 0.870 vs 0.826 on RE2 (p. 29-30).
- Removing raw log text lowers the model from 0.600 to 0.356 on RE3 but changes nothing on RE2 (+0.015) (p. 27-28).
- Deranging service names costs 0.200 on RE3; hiding names costs 0.211 on RE3 but nothing on RE2 (p. 27-28).
- Placing the onset two minutes late drops N-Sigma from 0.800 to 0.070, the SimpleRCA-style heuristic from 0.811 to 0.230 and the generic LLM pipeline from 0.870 to 0.267 on RE2 (p. 25-26, p. 31).
- gpt-oss models change their top-1 on byte-identical prompts in about 20% of cases (39 and 41 of 195), yet AC@1 across three full runs has SD 0.006 (p. 22, p. 37).
- A per-metric vs per-signal-type alert count moves the SimpleRCA-style heuristic from 0.811 to 0.352 on RE2 (p. 25, p. 41).

## Quotable sentences

> "The model's accuracy tracked what its pipeline extracted and at most modestly exceeded a label-free reading of it; asserted text pulled answers off the evidence." (p. 2)

> "When such a system is evaluated, its overall accuracy is usually credited to the model. Yet the model sees only what the pipeline chose to show it." (p. 3)

> "The claim, not the mention, moves the top-1." (p. 23)

> "Pipelines that write interpretations into the model's context are, in effect, writing part of the answer." (p. 34)

> "The same applies to retrieval and tool outputs that make claims rather than report measurements." (p. 34)

> "The model's contribution is the difference, not the end-to-end number." (p. 35)

> "A live system never knows the exact time, so for N-Sigma and the heuristic the standard setting is optimistic" (p. 35)

> "We study one single-call agent, built by us; agents that call tools, iterate or retrieve may behave differently." (p. 36)

## Methodology weaknesses and things glossed over

- **One agent, built by the authors, and it is weak.** Its detectors are an Isolation Forest on four features plus keyword log matching. The "LLM is worse than its detectors" result may mostly reflect a poor context builder. The authors partly admit this by calling the result "specific to the deployed agent" (p. 30).
- **The second pipeline was designed after seeing the results.** The generic summary copies what N-Sigma does, and N-Sigma was already known to score 0.80. So 0.87 is close to "show the model the answer of a strong baseline". The authors say this (p. 14, p. 32) but still headline 0.44 vs 0.87.
- **No retrieval, no memory, no tools, no iteration.** The claim that the decoy result applies to retrieval output (p. 34) is not tested.
- **The decoy is a random service with borrowed wording.** A real wrong hint would be correlated with the evidence. The study cannot say whether plausible wrong hints are more or less harmful (they note "a natural false hint may act differently", p. 36).
- **Decoy sizes are not comparable between pipelines.** The generic sentence states the root cause directly; the agent NOTEs are softer (p. 30). So 62% vs 34% is not a pipeline effect.
- **The placebo was run for one model only** (p. 12, p. 23).
- **Everything else was run once.** Only the annotated condition has repeated runs. With 20% answer flips on identical prompts, small effects (RQ4, anon_full, P3a) are not reliable (p. 37).
- **Speed.** All runs took four days (10-13 October 2026) and the preprint was posted on 19 October. Gaps between "pre-registration" and first run are as short as 23 seconds (p. 17-18). This proves order only. The repository was private until 14 October.
- **Pre-registration was not on a public registry.** It is a private GitHub repo with tags. The authors state the limit (p. 36).
- **Confirmatory baseline data came from reruns defined after first results were seen** (p. 18). One verdict changed.
- **Several baselines are not fair comparisons.** CIRCA timed out on Train Ticket and is scored as chance; MicroCause ranked 48 of 270 cases and gets a ground-truth-derived input; epsilon-Diagnosis is at chance; three multi-source methods could not run on RE3 but stay in the Holm family as "significant" (p. 20-21, p. 24, p. 40).
- **Their SimpleRCA reimplementation does not reproduce the published numbers** (0.744 vs 0.47 on OB; 0.911 vs 0.24 on SS) (p. 25, p. 41). The strongest comparator is therefore the authors' own variant.
- **Low power on RE3.** About 30 clusters; only differences above about 14 points are detectable (p. 17). Several "not supported" verdicts (H7b, H7c) are weak nulls.
- **Same-feature classifiers use benchmark labels**; the LLM is zero-shot. The authors flag it, but the "classifier is superior" wording in the abstract-level summary can mislead (p. 21).
- **Gate effect.** Unflagged cases (25 on RE2, 12 on RE3) are scored as chance for the model. All-case numbers mix gate and model. Flagged-only numbers are given for some comparisons only.
- **Service-level AC@1 only.** No check of explanations, fault type, or time to diagnosis (p. 36).
- **Injected faults on three open-source demo systems.** No production incidents, no human-written tickets.
- **Open-weight models from one provider (Groq), reasoning at provider default.** No frontier closed model. The generic pipeline used only two of the three models.
- **Identical per-system RE2 scores for the two gpt-oss models** (0.689 / 0.167 / 0.467, Table 4, p. 20) are not discussed.
- **The earlier live study that motivates P2 and P3 is unpublished** and by the same authors (p. 10).
- **Heavy use of an AI assistant** for code, drafting and checking is declared (p. 39). Not a flaw by itself, but with no peer review the numbers are unaudited.
- **Model names** (`gpt-oss-120b`, `qwen3.8-27b`) are given without version hashes or serving dates beyond the run window.

## Open questions the paper leaves

- Does retrieved incident memory behave like the decoy NOTE? A matching past incident is a claim about the root cause. A wrong match is a natural decoy. — Yes, this is exactly our framing (a). The paper invites it (p. 34, p. 36) and does not do it.
- Do plausible wrong hints hurt more than random ones? — We can test with retrieved near-miss incidents (same symptoms, different root cause).
- Does the "claim vs mention" split hold for retrieved tickets? A ticket that only mentions a service vs one that states a root cause. — We can build both conditions from the same ticket.
- Do tool-calling or iterating agents resist false context better than a single call? — Our ReAct agent can answer this.
- Is the name effect prior knowledge or text matching? They ask for "a benchmark with renamed services" (p. 38). — Partly answerable by us if we run renamed-service variants.
- Which part of the evidence carries the +0.30? The 2x2 does not say (p. 31). — Out of our scope unless we ablate summary parts.
- Does the pattern hold with frontier closed models and with real production incidents? — We can add at least one closed model.
- How do results change over a range of onset errors, not only +/-120 s? They recommend this (p. 35). — Cheap to add if we use RCAEval.
- When is an LLM worth adding over a label-free ranking? Their untested reading: when it adjudicates a short list (p. 32). — Memory could be the extra information that makes adjudication possible. Testable.
- Does incident memory help more on code-level faults (RE3-like, where text matters) than on resource faults (RE2-like, where metrics are enough)? — Not asked by the paper, but their RE2/RE3 split suggests it. Good hypothesis for us.

## How we can use it

- **Related-work sentence (draft):** "Hussain and Farrukh (2026) decompose the accuracy of a detector-to-LLM RCA agent on RCAEval and show that a single false interpretive sentence makes the model name the asserted service first in 21-42% of cases, and that the evidence shown to the model matters about six times more than the prompt (+0.30 vs +0.05 AC@1). Their study covers one single-call agent with no retrieval or memory; they note that the same test should apply to retrieval output but do not run it. We run it for retrieved past incidents." (Preprint, not peer reviewed. Say so when citing.)
- **Method to borrow:**
  - Label-free baseline: rank services from the model's own input without the model, and report the model's gain over it.
  - Four memory conditions that mirror stripped / placebo / decoy / annotated: no memory; memory that only mentions a service; memory with a wrong root cause; memory with the right root cause.
  - "Harm" metric: among cases right without memory, how many turn wrong with it. And the mirror "help" metric.
  - Evidence x prompt 2x2 to show the effect is in the retrieved content, not in how we ask.
  - Cluster-level inference over (system, service, fault), paired bootstrap, Holm within families, a pre-stated replication rule, and a minimum detectable effect statement.
  - Per-system and per-fault-type reporting; RE2 vs RE3 split as "metric-visible faults" vs "text-visible faults".
  - Onset-shift check if we use RCAEval baselines.
  - A replication package that reruns all analyses without model calls.
- **Compare with our results:** Our earlier finding that the trace tool was significantly harmful on OB and that ReAct gave no significant lift fits their picture (more context is not more accuracy). Their 0.44 vs 0.87 shows the context builder dominates; our memory effect must be reported relative to a strong no-memory context, not a weak one, or reviewers will say the gain comes from weak evidence. Their baselines to match on RCAEval: N-Sigma 0.800 / 0.733, SimpleRCA-style 0.811 / 0.833 (RE2 / RE3, with exact onset).
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): supports framing (a). The gap is documented in a 2026 paper: nobody has measured how retrieved incident memory moves RCA answers, in the helpful and the harmful direction. It weakens framing (b) a little for RCA benchmarks, because benchmark-validity points (simple baselines win, onset leak, pooled results hide system effects) are already made here and in Fang et al. 2026b, Hu et al. 2026, Muhammad et al. 2026. Framing (b) is still open for *triage and retrieval* evaluation, which this paper does not touch.
  - R1.3 and R2.4 (real vs synthetic telemetry): limited help. It uses injected faults only. It gives one argument we can cite: benchmark settings with exact injection time are optimistic compared with live systems (p. 35).
  - R3.13 (thoroughness, replicability): a concrete template for staged pre-registration, test ledger (Appendix A), sensitivity analyses and replication package.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Direct link on the logs / metrics / traces side: it is a controlled study of how an LLM uses a summary of metrics, traces and logs to find a faulty service.
- Practical lesson for any LLM agent that reads trace or metric summaries (including summaries built from eBPF, perf or LTTng output): what the pipeline extracts and shows matters far more than the prompt (+0.30 vs +0.05, p. 31). Always report the label-free ranking of the same summary next to the agent.
- Interpretive hints written by the pipeline (for example "this looks like lock contention") act as part of the answer. Test them with a remove / false / neutral version before crediting the model (p. 34).
- Raw text helps on code-level faults and not on resource faults (p. 27-28). For performance work this suggests: metric deltas are enough for CPU / memory / network saturation, while log or stack text matters for code-path regressions.
- Onset sensitivity (p. 25-26, p. 31) is relevant to any before/after comparison of performance windows: a two-minute error in the change point destroys per-column statistics.
- No link to kernel tracing itself. The telemetry is application-level (Prometheus-style metrics, spans, application logs).

## To verify

- Platform name "Research Square" is not printed in the extracted text. It is inferred from the DOI prefix `10.21203/rs` and the cover-page layout. Check the PDF cover page.
- No target journal or conference is named. The system repository is called `fgcs-aiops-llm-agent` (p. 43), which may hint at a journal for the earlier system paper, but nothing in this paper says where it is submitted. Do not assign a venue.
- Model names `gpt-oss-120b`, `gpt-oss-20b`, `qwen3.8-27b` are copied as they appear in the extracted text. Check the spelling in the PDF (Table 2, Table 4).
- Fig. 1 (p. 21) and Fig. 2 (p. 26) are plots; their content is not in the text. Values at -120 s in Fig. 2 are not recoverable except where the text states them. Check the PDF if we need them.
- Tables 4, 5, 6, 9, 11, 13 were extracted with broken column spacing. The values in these notes were matched against the running text where possible. Check Table 4 and Table 13 against the PDF before citing a cell that the text does not repeat (for example per-system AC@1 of baselines, Avg@5 values, and the `Rk` column).
- Table 5: the placebo count (17) is given for gpt-oss-120b only; the other two rows show a dash. Confirm in the PDF.
- All reference details listed above (arXiv ids, venues, "Accepted at NeurIPS 2026" for DecompRCA) are as printed in this paper's reference list. They were not checked against the sources.
- The Zenodo and GitHub links (p. 38) were not opened. The replication package was not inspected.
- Author name order and spelling are from p. 1-2: "Muhammad Saad Hussain" and "Alishba Farrukh". ORCID for the first author: 0009-0003-9132-9986 (p. 1).
