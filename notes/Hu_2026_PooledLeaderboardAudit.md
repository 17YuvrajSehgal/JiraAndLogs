# Pooled leaderboard audit of microservice RCA benchmarks (Hu, Liu, Fu)

## Citation

- **APA:** Hu, L., Liu, T., & Fu, Y. (2026). What a pooled leaderboard does not say: Auditing the scope and provenance of method comparisons in microservice RCA benchmarks. Preprint. (Venue, arXiv id and DOI: see "To verify".)
- **In-text:** (Hu et al., 2026)
- **PDF:** `referenced-research-papers/Hu_2026_PooledLeaderboardAudit.pdf`
- **Version:** Preprint, 21 pages. No venue is named in the text. The replication package is on an anonymous link (anonymous.4open.science, p. 18), which suggests it was under review. Page numbers here are the preprint's and may differ in a published version. Notes were written from extracted text, not the rendered PDF, so figures were not seen.
- **Cite key:** hu2026pooledleaderboard

```bibtex
@misc{hu2026pooledleaderboard,
  author  = {Hu, Lining and Liu, Ting and Fu, Yuzhuo},
  title   = {What a Pooled Leaderboard Does Not Say: Auditing the Scope and Provenance of Method Comparisons in Microservice RCA Benchmarks},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {},
  note    = {Preprint. arXiv id from search metadata (2606.29159) is NOT printed in the paper text: to verify}
}
```

Authors and affiliation as printed on p. 1: Lining Hu, Ting Liu, Yuzhuo Fu (corresponding), all School of Electronic Information and Electrical Engineering, Shanghai Jiao Tong University, China.

## Why it matters for our paper (2–4 lines)

This is the closest existing "benchmark validity audit" in the RCA area. It shows that method rankings on public RCA benchmarks depend on which sub-application is looked at and on hidden pipeline choices (input table, failed outputs, seed, scoring rule). It only covers fault localization on telemetry. It does not touch incident retrieval, triage, or ticket corpora. So it supports a measurement-study framing for ARISE (intro, related work, threats) and leaves the retrieval side open for us.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical audit / replication study. No new RCA method (p. 3). |
| Data source | Three public offline RCA benchmark families: OpenRCA, RCAEval (RE1 main, RE2 as second release), PetShop (p. 4-5) |
| Scope (country, system, domain) | Microservice root cause localization from telemetry (metrics; logs and traces in RE2). Demo apps: Online Boutique, Sock Shop, Train Ticket; OpenRCA Bank, Market-1, Market-2, Telecom; PetShop 4 traffic scenarios (p. 4-5) |
| Period | Paper survey covers RCA papers 2021 to 2026; repositories checked on 2 and 3 October 2026 (p. 15) |
| Sample size (N, unit) | Main analysis: 11 subsystems, 778 cases. RE2 adds 270 cases (p. 5). 16 methods: 10 published, 3 simple probes, 3 shipped baselines (p. 2). One frozen per-case table of 19,893 rows (p. 6). Paper survey: 23 papers (p. 15) |
| Main method | Rerun released implementations under one recorded reference configuration. Score every case. Compare method pairs per subsystem with paired differences and bootstrap CIs. Then change one pipeline choice at a time (p. 6-7, 12) |
| Evaluation (metric, baseline) | Acc@1 (top-1 at service level for RCAEval, node level for PetShop); OpenRCA official partial score. Paired difference per subsystem with 95% percentile bootstrap CI, B = 10,000 (p. 5-6) |
| Main finding (one line, with number) | Of 23 pooled leads between published methods, 7 reverse on at least one subsystem; 14 of 15 leads with margin above the cross-subsystem spread hold everywhere, 6 of 8 below it reverse (p. 7) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: RCA benchmarks rank methods by one score pooled over several applications. That pooled lead does not say (a) on which systems it holds and (b) how the score was produced.
- They audit both on OpenRCA, RCAEval and PetShop, with 16 methods, 11 subsystems, plus a second release of three applications.
- Headline: 15 leads have margin above the spread and 14 hold everywhere. 8 have margin below the spread and 6 reverse.
- On the second release one third of comparisons change sign.
- On several subsystems a simple probe or a shipped baseline beats every published method.
- One runner reads a different input table than its documentation describes. That alone reverses a comparison with CIs excluding zero both ways.
- An unpinned dependency and a duplicated column header each make a method return its input column order with no error.
- Of 23 RCA papers examined, none releases the per-case outputs needed to check these things.
- Recommendation: state subsystems, spread, input table, handling of failed outputs, denominator, and release per-case outputs.

### 1. Introduction (p. 1-3)

- Core idea: "a method is adopted for one system, and a pooled ranking is read as a guide to that choice" (p. 1). A pooled win can be true for the mix and false for your system.
- Two unstated premises: scope (which systems) and provenance (how the score was made) (p. 1).
- Three motivating observations (p. 1-2): papers report per-system results but claim superiority over the whole benchmark; per-case outputs are rarely released; releases leave choices to the person running them and some choices change scores silently.
- Recent work (Fang et al., their ref [8], SimpleRCA, FSE 2026) asks if benchmarks are hard enough. This paper asks a different thing: which comparisons hold across subsystems (p. 2).
- Important caveat stated early: "We compare these runs, not the numbers the original papers report" (p. 2). On OpenRCA no published comparison of these methods exists, so that comparison is the authors' own construction (p. 2).
- RQ1 (scope): how stable are comparisons across subsystems and across a second release? RQ2 (provenance): which pipeline choices change comparisons and by how much? (p. 2)
- Findings list (p. 2-3), details below.
- Contributions (p. 3): (i) a matched per-case table over 3 families and 16 methods, plus two cheap integrity checks anyone can run; (ii) numbers for both premises; (iii) a reporting format and recommendations for maintainers.
- The two integrity checks: does the runner read the input table the documentation describes, and does a method's ranking equal its input column order (p. 3).

### 2. Background and Research Questions (p. 3-4)

- Task definition: a method gets telemetry from a window around a failure and returns a ranked list of candidate root causes, usually services or components (p. 3).
- Scoring: Acc@1 (true root cause ranked first), or in OpenRCA the fraction of required answer items that are correct (p. 3).
- Scope limit: only offline benchmarks that release cases, ground truth and a scoring rule. Out of scope: single-application testbeds such as TrainTicket, competitions, and interactive benchmarks where an agent queries a live system or snapshot through tools (their refs [3, 13, 35], i.e. AIOpsLab, ITBench, Cloud-OpsBench) (p. 3).
- A pooled score is the product of a pipeline: which table the runner reads, what happens on failure, which cases enter the denominator, how cases are scored and weighted. "The benchmark papers state the scoring rule; the other choices are made in code." (p. 3)
- "Subsystem" = one application or traffic scenario inside a benchmark family (p. 3-4).

### 3. Audit Design (p. 4-7)

**3.1 Benchmarks and subsystems (p. 4-5)**

- OpenRCA: 4 subsystems (Bank n=136, Market-1 n=70, Market-2 n=78, Telecom n=51; n from Table 1, p. 8). Each query asks for component, reason and/or time. Official scorer gives the fraction of required items that match (component and reason by exact string, time within 60 s) (p. 4).
- The audited methods rank metrics, so the authors wrote a wrapper for OpenRCA. Window: 4-hour baseline plus 30 minutes either side of the window midpoint. Component = first ranked metric in the candidate set. Reason = mapped from the metric type. Time = moment of largest deviation (p. 4).
- "No published work compares these methods on OpenRCA, whose own leaderboard ranks LLM agents; the comparison is our construction through this wrapper" (p. 4). So OpenRCA results are not an audit of an existing leaderboard.
- RCAEval: RE1 (metrics only, five fault types) gives 3 subsystems (OB, SS, TT; 125 cases each). RE2 (six fault types; metrics, logs, traces; 90 cases each) is used only as a second release, not counted as extra subsystems. Top-1 at service level, default window of 20 minutes around the injection time (p. 5).
- PetShop: 4 traffic scenarios (high n=26, low n=26, temporal-1 n=8, temporal-2 n=8), scored by its official harness at node level (p. 5, 8).
- Total: k = 11 subsystems, 778 cases; RE2 adds 270 (p. 5).

**3.2 Methods and roles (p. 5)**

- Published methods: BARO, CIRCA, epsilon-Diagnosis, RCD, CausalRCA on RE1. On RE2 also SimpleRCA, TraceRCA, MicroRank, and BARO multi-source. On OpenRCA: BARO, epsilon-Diagnosis, RCD. On PetShop: CIRCA, RCD, epsilon-Diagnosis, counterfactual attribution, BARO.
- They run the implementations the benchmarks ship, at the release current when the audit began.
- SimpleRCA: they use the authors' RCAEval branch, which reproduces to two decimals every value its authors report on RE2 and RE3 (p. 5).
- Probes (added by the authors): max-|Z| (metric with largest absolute z-score after the fault), alert-count (service with most metrics with z-score above 3), CD-1min (a threshold detector written for OpenRCA at one-minute resolution) (p. 5).
- Shipped baselines: traversal, ranked correlation, random walk, all distributed with PetShop (p. 5).
- Methods not run everywhere: MicroRank and TraceRCA need traces (only RE2-OB and RE2-TT). CausalRCA would need about 4,900 GPU-hours on OpenRCA. CIRCA fails on OpenRCA (singular correlation matrix when there are more metrics than time points). MicroCause took more than 10 minutes per case and was not run (p. 5).
- Randomness: RCD and CausalRCA are randomized. Three seeds, per-case score averaged over seeds. Exception: PetShop's own RCD, run once (p. 5).

**3.3 Reference configuration and integrity checks (p. 5-6)**

- Input table problem: RE1-SS and RE1-TT ship two metric tables per case. Raw export `data.csv` (421-439 columns on SS, 1,180-1,446 on TT). Reduced table `simple_data.csv` (58-64 and 199-239 columns) (p. 6, footnote 1).
- The released runner reads the raw export. The code that would switch to the reduced table is commented out. But the metric counts in the repository documentation match the reduced table (p. 6).
- Evidence for which table the original numbers used: BARO's Avg@5 on the reduced tables is 0.960 (SS) and 0.779 (TT), close to the reported 0.95 and 0.81. On raw exports it is 0.576 and 0.261 (p. 6). So they take the reduced tables as reference. They admit the raw export is "an equally literal reading of the runner" (p. 6).
- Silent failure 1 (dependency drift): CausalRCA calls a PageRank function that scikit-network removed in version 0.32. Requirements only set a lower bound. The exception is caught and the input column order is returned. Under scikit-network 0.33.0 the ranking equalled column order in 30 of 30 permutation-test cases; under 0.31.0 in 0 of 30 (p. 6).
- Silent failure 2 (bad data): a duplicated column header in 50 of the 125 RE1-OB tables. CIRCA fails and returns column order, and epsilon-Diagnosis ranks the duplicated column first, in 49 cases each (p. 6).
- Both are fixed in the current upstream RCAEval release. The authors apply the same fix and keep as-shipped outputs for Section 5.2 (p. 6).
- Conventions: invalid output = error, no candidate, or (OpenRCA) wrapper fallback to default. Invalid outputs score 0. Denominator is always the full case set. Coverage below 1 is marked (p. 6).

**3.4 Statistics (p. 6-7)**

- Subsystem effect: mean paired difference of case scores between method A and B on subsystem s. 95% CI by percentile bootstrap over cases, B = 10,000 (p. 6).
- Pooled difference: unweighted mean of subsystem differences, so each subsystem counts once. Weighting by cases instead "changes the reversal count of 1 pair only" (p. 6).
- Point-estimate reversal: a subsystem whose difference has the opposite sign to a non-zero pooled difference. CI-supported reversal: its CI is also entirely on the opposite side of zero (p. 6).
- The pooled difference itself does not need to exclude zero for a "reversal" to be counted (p. 6). This matters: some "reversals" are of leads that were never significant.
- CIs are nominal, not adjusted for multiple comparisons (p. 6).
- "Sign change" also counts a difference that becomes zero or stops being zero (p. 6).
- Two key quantities per pair: pooled margin (absolute pooled difference) and between-subsystem spread (sample standard deviation of the subsystem differences) (p. 6-7).
- Random-effects prediction intervals are in the replication package, but with k of 4 or fewer they rest on two degrees of freedom, so the authors draw no conclusion from them (p. 7).
- Held-out test: hold out each subsystem, rank methods on the rest, check each adjacent pair on the held-out one. Regret = best accuracy on s minus the pooled winner's accuracy on s (p. 7).
- Cross-family set: 6 methods with outputs on all 11 subsystems (BARO, RCD, epsilon-Diagnosis, 3 probes; 15 pairs). Scales differ, so only signs are compared (p. 7).

**3.5 Use of LLM tools (p. 7)**

- LLM sessions were used only to find tables and repository contents for the paper survey in Section 6. Every statement was verified by an author. "No LLM produced or scored a method output." (p. 7)

### 4. RQ1 (Scope) (p. 7-12)

**4.1 Comparisons between published methods (p. 7-10)**

- 23 pairs: 10 on RE1, 10 on PetShop, 3 on OpenRCA (p. 7).
- 10 of them involve epsilon-Diagnosis, which is never more accurate than the other method on any subsystem. None of these reverses (p. 7). So about 43% of the pairs are trivially stable because one method is very weak.
- 7 of 23 reverse on at least one subsystem, 2 with CI support, both on one PetShop scenario (p. 7).
- Margin vs spread: 15 pairs have margin above spread and 14 hold everywhere. Exception: CIRCA vs counterfactual attribution on PetShop high traffic, -0.038 [-0.269, 0.192]. 8 pairs have margin below spread and 6 reverse, including both CI-supported reversals (p. 7).
- With probes and shipped baselines: 25 of 34 below the line reverse, 2 of 64 above it (p. 7).
- Same split inside tables the benchmark papers already publish (RCAEval RE2-TT by fault type; PetShop by scenario and fault type): 27 of 31 below-spread pairs reverse on some stratum, against 2 of 39 above (p. 7).
- Robustness: dropping the two 8-case PetShop scenarios leaves 5 reversing pairs, 1 with CI support. At a Bonferroni-adjusted level 1 CI-supported reversal remains (p. 7-8).
- RE1: 1 of 10 pairs reverses, without CI support. BARO beats each of the other four on all three apps, pooled margins 0.147 to 0.656. The unstable pair is CausalRCA vs RCD: pooled -0.030 [-0.077, 0.017], made of +0.075 (OB), -0.213 (SS), +0.048 (TT). Both are randomized and the pooled sign itself changes with the seed (+0.027, -0.035, -0.083) (p. 8).
- OpenRCA (authors' wrapper): BARO 0.127, RCD 0.100, epsilon-Diagnosis 0.041. BARO over RCD +0.027 [0.002, 0.051], but Telecom reverses it (-0.010 [-0.058, 0.035]). The reversal rests on a few queries, and 2 of the 3 RCD seeds show a reversal, on different subsystems (p. 8-9).
- PetShop: least stable. 5 of 10 pairs reverse, 2 with CI support. Both CI-supported reversals come from one cell: RCD scores 0 of 26 on high traffic. BARO (+0.154 [0.038, 0.308]) and counterfactual attribution (+0.308 [0.154, 0.500]) beat it there while trailing it pooled, with pooled CIs that include zero. Keeping only the two scenarios with at least 25 cases leaves 3 reversing pairs, 1 with CI support (p. 10).

**4.2 Same applications, second release (p. 10)**

- RE2 differs from RE1 in many ways at once: new fault instances, a sixth fault type, added logs and traces, different sampling (1,441 rows per case against 721 on RE1-SS), more metric kinds (70-78 columns on OB against 51-60) (p. 10).
- Four metric-only methods run with the same code on both. Of 18 application-level comparisons, 12 keep their sign and 6 change it. 5 of the 6 involve BARO (p. 10).
- 2 comparisons have CIs on opposite sides of zero, both on Sock Shop: BARO vs CIRCA from +0.144 [0.064, 0.232] to -0.711 [-0.800, -0.611]; BARO vs CausalRCA from +0.672 to -0.081 [-0.163, -0.004] (p. 10).
- Restricting RE2 to RE1's five fault types leaves the count at 12 of 18 (p. 10). So the sixth fault type is not the cause.
- Inside RE2 itself, 10 of 28 published pairs reverse across the three apps, 6 with CI support (p. 10).
- Why BARO collapses: accuracy falls from 0.736 to 0.144 on OB and 0.848 to 0.067 on SS. It is not a silent failure. The root cause is still in its top three in 0.878 of OB cases and 0.956 of SS cases. RE2's reduced table adds disk I/O and socket metrics. BARO ranks the disk I/O of the application's database first in 77 of 90 OB cases and 81 of 90 SS cases, whatever the fault (p. 10).
- Independent agreement: Fang et al. report top-1 of 0.14 on both applications for their own BARO baseline on RE2 (p. 10).
- Meaning: the set of metric kinds collected decided the winner. That is a telemetry-collection choice, not a method property.

**4.3 Choosing a method for an unseen subsystem (p. 10-11)**

- 36 adjacent-pair decisions (RE1 12, OpenRCA 8, PetShop 16). In 8 the higher-ranked method is less accurate on the held-out subsystem (2 with a CI excluding zero). 2 more are ties (p. 10-11).
- All 8 wrong choices fall on pairs that are below the line in Section 4.1 (using all subsystems) (p. 11).
- Important caveat buried here: "Computed on the remaining subsystems alone, margin and spread do not single out the wrong choices: 4 of the 19 decisions whose margin exceeds the spread there are wrong, and 4 of the 17 others" (p. 11). So the margin-vs-spread rule does not predict out of sample.
- Regret: pooled winner chosen without the held-out subsystem has positive regret on 3 of 11 subsystems (up to 0.125). With probes and shipped baselines, 9 of 11 (up to 0.375) (p. 11).
- Concrete cost: on RE2, CIRCA has the highest pooled accuracy (0.663) but scores 0.544 on Train Ticket against SimpleRCA's 0.800 (p. 11).

**4.4 Probes and shipped baselines (p. 11)**

- 98 pairs with probes and baselines. 27 reverse, 8 with CI support (RE1 8/4 of 28; OpenRCA 7/0 of 15; PetShop 12/4 of 55).
- Probes do not win or lose everywhere: CD-1min is best on RE1-SS but below BARO on RE1-TT. Alert-count leads OpenRCA's pooled ranking.
- PetShop: the shipped ranked-correlation baseline has the highest pooled accuracy (0.639). Its pooled advantage over every published method except CIRCA has a CI excluding zero.
- "A leaderboard that lists only published methods therefore ranks methods that a shipped baseline of the same benchmark outperforms." (p. 11)

**4.5 Across benchmark families (p. 11-12)**

- 6 methods on all 11 subsystems, 15 pairs. 10 pairs have subsystem differences of both signs. The other 5 all involve epsilon-Diagnosis, which always loses.
- Dropping any one family leaves both signs in 28 of 30 pair-by-family cases. Dropping any two subsystems, in 549 of 550.
- Meaning: among the 5 non-trivial methods there is no ordering that holds on every subsystem (p. 12).

### 5. RQ2 (Provenance) (p. 12-15)

- Four stages: input representation, failure handling, denominator, weighting and scoring. For each, compare the reference configuration with one alternative on the same cases and methods (p. 12).
- Summary: the first two stages produced opposite conclusions with CIs excluding zero on both sides. The last two moved, on OpenRCA, only differences already close to zero (p. 12).

**5.1 Input representation (p. 12-13)**

- Raw vs reduced table on RE1: BARO falls from 0.848 to 0.200 on SS and from 0.560 to 0.120 on TT. CIRCA from 0.704 to 0.200 and from 0.328 to 0.000. Alert-count and CD-1min improve on TT. epsilon-Diagnosis and RCD barely move (p. 12).
- "The raw export is not a uniform penalty; it reorders the methods." (p. 12)
- Among published methods, 5 of 12 SS and TT comparisons change sign. This is the largest share at any stage (p. 13).
- Key example: CIRCA leads RCD by +0.315 [0.195, 0.432] on SS and +0.240 [0.149, 0.328] on TT with reduced tables. With raw exports RCD leads by -0.096 [-0.184, -0.005] and -0.091 [-0.139, -0.048]. All four intervals exclude zero (p. 13).
- On SS the best published method changes from BARO to RCD (p. 13).
- All pairs: 16 of 42 comparisons change sign. On RE2 the raw table changes 5 of 18 comparisons among the methods they could run on it (p. 13).

**5.2 Silent failures (p. 13)**

- Duplicated header: CIRCA on RE1-OB is 0.432 as shipped and 0.672 after the fix (0.220 and 0.820 on the 50 affected cases).
- As shipped, CausalRCA beats CIRCA on OB by +0.184 [0.077, 0.291], a CI-supported reversal of CIRCA's pooled lead. After the fix it is -0.056 [-0.144, 0.035]. CIRCA vs RCD on OB changes from -0.115 to +0.131.
- Of 30 published comparisons on RE1, 2 change sign. The shipped files produce 2 reversals (1 with CI support) that disappear after the fix.
- "Neither failure raises an error or lowers coverage; the one check that reveals both is whether a method's ranking equals the order of the input columns." (p. 13)

**5.3 Denominator and reported numbers (p. 14)**

- 25 of 149 method-by-subsystem cells (seeds counted separately) have coverage below 1.
- Examples: TraceRCA and MicroRank fail on the same 17 RE2-TT cases (73 valid of 90). epsilon-Diagnosis is valid on 19 of 51 OpenRCA Telecom queries. One CausalRCA seed learns an empty graph in 43 RE2-TT cases (47 valid).
- Scoring only valid outputs changes 1 of 71 published comparisons on RE2 and 2 of 146 among all pairs, all on RE2-TT (CIRCA vs TraceRCA from +0.011 to -0.113). None of the 364 comparisons in the other families changes. So the denominator is a small effect here.
- But it matters for matching published numbers: TraceRCA and MicroRank outputs match every per-fault value RCAEval reports on RE2-TT (18 cells each, within 0.01) only if the 17 failed cases are dropped, although the paper's metric definition divides by all cases. Over all cases TraceRCA's Acc@1 is 0.533, not the reported 0.66.
- Seed: CausalRCA's code defines a seed but never applies it. On RE2-TT, where RCAEval reports 0.22, the three seeds give 0.267, 0.133, 0.222.
- Any single seed instead of the three-seed mean changes the sign of 3 of 21 published comparisons involving a randomized method on RE1, 2 of 19 on RE2, and 3 of 8 on OpenRCA.

**5.4 Fault composition (p. 14)**

- Re-weighting so shared fault classes count equally. RCAEval is balanced by design, so nothing changes.
- OpenRCA subsystems share only CPU and network faults. Restricting to these changes the sign of 3 of 12 published comparisons and 13 of 60 overall, none with a CI excluding zero. PetShop: 1 of 40 and 2 of 220.

**5.5 Scoring rule (p. 14)**

- OpenRCA strict rule (only fully correct answers): sign changes in 4 of 12 published comparisons (11 of 60 overall). Threshold at 0.5: 0 and 3.
- All 4 published sign changes are differences that become exactly zero. On Market-1, BARO, RCD and epsilon-Diagnosis score 0.000, 0.000, 0.000 under the strict rule and 0.057, 0.051, 0.038 with partial credit.
- Meaning: on that subsystem the published ordering "comes entirely from partially correct answers" (p. 14).
- All OpenRCA scores lie between 0.036 and 0.242 (official) and 0.000 and 0.157 (strict). Scores are near the floor, so the rule can only move small differences.
- Where scores are not at the floor the rule moves more: on RE2-OB, BARO is 0.144 at top-1 and 0.878 at top-3 (p. 14).

**5.6 Reading the four stages together (p. 14-15)**

- Both silent failures were found in RCAEval, the only family whose released runner could be executed as shipped. OpenRCA releases no runner for these methods. None was found in PetShop's harness (p. 14).
- The largest provenance effect is a choice of the release, not the runner: which metric kinds it records changed BARO's accuracy as much as the input representation did (p. 14-15).
- Suggested audit order: first the least visible things (which table the runner reads, which metric kinds it contains, whether rankings equal column order), then the denominator, and only then weighting and scoring rule (p. 15).

### 6. Can either premise be checked from published papers? (p. 15-16)

- 23 microservice RCA method and benchmark papers from 2021 to 2026. A convenience sample built from the benchmark papers, the methods they compare, and citing papers with obtainable full text (p. 15).
- 17 of 23 evaluate more than one system and all 17 give a per-system score. So scope is visible, but without uncertainty (p. 15).
- Repositories checked on 2 and 3 October 2026: 7 papers release per-case outputs of at least one method. For 3 (BARO, RCAEval, "How Far Are We") it is one tutorial case. 3 release outputs of the authors' own method (OpenRCA's agent, CausalRCA, CHASE). CIRCA releases all methods for its simulation study but not its production dataset. For 2 papers the release was unreachable (p. 15).
- None of the 21 checkable papers releases per-case outputs for every method on every dataset of its main comparison (p. 15).
- RCAEval's own paper does not say which of the two tables its reported numbers use (p. 15).
- Example of an over-broad claim quoted from RUN (their ref [20]) (p. 15).

### 7. Discussion and Recommendations (p. 15-17)

**7.1 Stating both premises (p. 15-16)**

- Proposed one-line context for every pooled comparison:
  - scope: pooled difference [CI], subsystems won/tied/lost of k, worst subsystem difference [CI]
  - provenance: coverage, input table, invalid outputs
- Example (RCD vs BARO on PetShop): +0.135 [-0.041, 0.300], 3/0/1 of 4, high traffic -0.154 [-0.308, -0.038], 1.00 vs 1.00, official harness, scored 0 (p. 15).
- "The line is a reporting format, not a decision rule" (p. 16).
- "a count such as 'leads on 3 of 4 subsystems' says more than 'outperforms'" (p. 16).

**7.2 For benchmark maintainers (p. 16)**

1. Name the input table and preprocessing in code, not only in documentation.
2. Pin dependency versions. A failing method should fail visibly, not return a default ranking.
3. Validate input tables before release.
4. Report coverage and a full-case denominator with every score.
5. Release per-case outputs of every reported method.
- The current upstream RCAEval release already includes fixes for (2) and (3).

**7.3 Relation to benchmark-difficulty critiques (p. 16-17)**

- Fang et al. show a simple rule-based method reaches the reported state of the art and propose a harder benchmark. This paper keeps benchmarks fixed and asks which comparisons hold. The authors say the two concerns are independent and the remedies combine (p. 16-17).
- Agreement point: SimpleRCA is also best on RE2-TT in their runs (p. 17).

### 8. Related Work (p. 17)

- ML benchmark validity: pooled leaderboards hide condition-specific behaviour; test-set replication and label errors reorder methods; hidden stratification and underspecification; benchmark-quality checklists.
- Empirical SE: reporting guidelines (Kitchenham et al.); "bad smells" in analytics papers (Menzies and Shepperd); in defect prediction the research group explained more variance than the classifier (Shepperd et al.); cross-project results depend on datasets and metrics; validation technique changes rankings (Tantithamthavorn et al.).
- RCA benchmarks: RCAEval, OpenRCA, PetShop, LEMMA-RCA (offline); AIOpsLab, ITBench (live), Cloud-OpsBench (recorded snapshots).
- Evaluating RCA evaluation: Pham et al. (ASE 2024) found no method stands out in all situations. The authors say they do not re-establish that; they add pairwise per-subsystem analysis with matched per-case outputs.
- LLM agent RCA failure studies (their refs [14, 30]) "concern a different evaluation mode from ours" (p. 17).
- Nothing on incident retrieval, similar-incident search, ticket triage, or ticket corpora appears anywhere in the related work.

### 9. Threats to Validity (p. 17-18)

- Construct: different scoring across families; they only compare signs across families. Both reversal definitions reported.
- Internal: "Our own first RE1 runs also read the raw exports; we noticed only because BARO's Avg@5 did not match its authors' numbers." (p. 17). Four guards: anchor to published numbers where possible, check rankings against column order, apply upstream fixes, record every run's configuration.
- The OpenRCA wrapper is their own design. The mapping from metric type to failure reason may suit some methods better. Results "hold under this wrapper and not necessarily under another" (p. 18).
- Probes: max-|Z| and alert-count have fixed rules. CD-1min's thresholds were set on OpenRCA before the audit, so its OpenRCA results are not out of sample (p. 18).
- External: 11 subsystems are not a sample of deployments; "we make no claim beyond them". RE2 tests carry-over between releases, not between systems. RE1 and RE2 differ in collection, sampling, metric kinds and faults, and "the released data do not allow these to be separated" (p. 18).
- Limited to offline benchmarks with matched cases; "interactive agent benchmarks may behave differently" (p. 18).
- Conclusion: CIs are not adjusted for multiplicity. With Bonferroni over 82 subsystem comparisons, 31 of 46 CIs that exclude zero still do, and 1 of the 2 CI-supported RQ1 reversals remains (counterfactual attribution vs RCD on high traffic). The survey was checked by one author on two dates (p. 18).

### 10. Conclusion (p. 18)

- Restates: spread decides whether a pooled lead holds everywhere; every wrong held-out choice was on a below-spread lead; on the second release one method's response to new metric kinds explains five of six sign changes; input table, failed outputs and denominator changed conclusions without an error.
- No explicit future-work section. The only forward-looking content is the recommendations in Section 7.

### Data Availability (p. 18)

- Anonymous replication package: frozen per-case table with SHA-256 digest, run ledger, scripts, adapted SimpleRCA code, integrity-check diagnostics, survey data, extra tables. A quick check regenerates every number, table and figure from the per-case table in a few minutes. Benchmark data is not redistributed.

### Appendices

- None. The paper ends with references (p. 19-21, 50 references).

## Tables and figures explained

**Fig. 1 (p. 2).** Not seen (figure dropped in text extraction). Caption: (a) two pooled comparisons of similar size; (b) the same split by subsystem, one consistent and one reversed on a subsystem with a CI excluding zero; (c) the two RCAEval input tables reverse CIRCA vs RCD on two applications.

**Fig. 2 (p. 4).** Not seen. Caption: overview diagram of the audit.

**Table 1 (p. 8).** Accuracy of every method on every subsystem. Acc@1, except OpenRCA (official partial score). Invalid outputs score 0. Dagger = coverage below 1. Bold (best in column) is lost in extraction.

- RE1 (OB / SS / TT, n=125 each): BARO 0.736 / 0.848 / 0.560; CIRCA 0.672 / 0.704 / 0.328; epsilon-Diagnosis 0.032 / 0.144 / 0.000; RCD 0.541 / 0.389 / 0.088; CausalRCA 0.616 / 0.176 / 0.136; max-|Z| 0.504 / 0.744 / 0.424; alert-count 0.392 / 0.376 / 0.048; CD-1min 0.728 / 0.928 / 0.280.
- RE2 (OB / SS / TT, n=90 each): BARO 0.144 / 0.067 / 0.667; CIRCA 0.667 / 0.778 / 0.544; epsilon-Diagnosis 0.033 / 0.156 / 0.000; CausalRCA 0.207 / 0.148 / 0.207; SimpleRCA 0.467 / 0.244 / 0.800; TraceRCA 0.100 / not run / 0.533; MicroRank 0.000 / not run / 0.122; BARO multi-source 0.167 / 0.067 / 0.689; max-|Z| 0.778 / 0.844 / 0.411; alert-count 0.211 / 0.389 / 0.211; CD-1min 0.733 / 0.944 / 0.789.
- OpenRCA (Bank / Mkt-1 / Mkt-2 / Tel): BARO 0.160 / 0.057 / 0.106 / 0.183; epsilon-Diagnosis 0.036 / 0.038 / 0.044 / 0.046; RCD 0.089 / 0.051 / 0.066 / 0.193; max-|Z| 0.127 / 0.161 / 0.200 / 0.232; alert-count 0.172 / 0.144 / 0.197 / 0.242; CD-1min 0.165 / 0.161 / 0.192 / 0.163.
- PetShop (High / Low / Tmp-1 / Tmp-2): BARO 0.154 / 0.154 / 0.250 / 0.250; CIRCA 0.269 / 0.385 / 0.500 / 0.625; epsilon-Diagnosis 0.000 / 0.000 / 0.000 / 0.125; RCD 0.000 / 0.346 / 0.625 / 0.375; counterfactual 0.308 / 0.154 / 0.125 / 0.250; max-|Z| 0.077 / 0.192 / 0.375 / 0.375; alert-count 0.038 / 0.000 / 0.000 / 0.250; CD-1min 0.000 / 0.038 / 0.125 / 0.125; traversal 0.385 / 0.577 / 0.625 / 0.875; ranked correlation 0.731 / 0.577 / 0.750 / 0.500; random walk 0.000 / 0.000 / 0.125 / 0.000.
- What it means:
  - On RE2 a z-score threshold probe (CD-1min: 0.733, 0.944, 0.789) beats or nearly matches every published method on all three apps, and max-|Z| wins RE2-OB (0.778). Published methods are not clearly better than one-line rules there. (I checked the row means: they match the pooled values the text gives, e.g. alert-count 0.189 on OpenRCA, ranked correlation 0.639 on PetShop.)
  - OpenRCA scores are all below 0.25. Everything is near the floor, so rank differences there are tiny in absolute terms (0.01 to 0.03).
  - PetShop temporal scenarios have n=8. One case is 0.125 of accuracy. Differences there are very noisy.
  - BARO is the clear RE1 winner and collapses on RE2 OB and SS. Same code, same apps.

**Fig. 3 (p. 9).** Not seen. Caption: scatter of pooled margin against between-subsystem spread, diagonal = margin equals spread. Left: every pair in the main analysis. Right: pairs inside RCAEval's Table 6 and PetShop's Table 8.

**Fig. 4 (p. 9).** Not seen. Caption: every published-method pair by family with subsystem differences and CIs.

**Table 2 (p. 10).** Subsystem differences (A minus B) on RE1 vs RE2 for 6 pairs and 3 apps. Bold (CIs on opposite sides of zero) is lost in extraction.

| Pair | OB RE1 | OB RE2 | SS RE1 | SS RE2 | TT RE1 | TT RE2 |
| --- | --- | --- | --- | --- | --- | --- |
| BARO vs CausalRCA | +0.120 | -0.063 | +0.672 | -0.081 | +0.424 | +0.459 |
| BARO vs CIRCA | +0.064 | -0.522 | +0.144 | -0.711 | +0.232 | +0.122 |
| BARO vs epsilon-Diagnosis | +0.704 | +0.111 | +0.704 | -0.089 | +0.560 | +0.667 |
| CausalRCA vs CIRCA | -0.056 | -0.459 | -0.528 | -0.630 | -0.192 | -0.337 |
| CausalRCA vs epsilon-Diagnosis | +0.584 | +0.174 | +0.032 | -0.007 | +0.136 | +0.207 |
| CIRCA vs epsilon-Diagnosis | +0.640 | +0.633 | +0.560 | +0.622 | +0.328 | +0.544 |

- What it means: the swings are huge, not marginal. BARO vs CIRCA on Sock Shop moves by 0.855 accuracy points between releases of the same application. Train Ticket is stable for every pair. So "same app, new data collection" can be a bigger change than "different app".

**Table 3 (p. 11).** Pooled winner and regret (accuracy lost on a subsystem by trusting the pooled winner).

- RE1 published: BARO 0.715, regret 0 everywhere. RE1 all methods: BARO still wins pooled, but max regret 0.080 on RE1-SS (CD-1min is better there); held-out max 0.280.
- RE2 published: CIRCA 0.663, max regret 0.256 on RE2-TT. RE2 all: CD-1min 0.822, max regret 0.044.
- OpenRCA published: BARO 0.127, max regret 0.010. All: alert-count 0.189, max 0.017; held-out 4 of 4 with regret, max 0.078.
- PetShop published: CIRCA 0.445, max regret 0.125. All: ranked correlation 0.639, max regret 0.375 on Temporal-2.
- What it means: regret among published methods is small on RE1 and OpenRCA and real on RE2 (0.256 means one in four cases lost). The large regrets appear mostly when probes and shipped baselines are allowed in. The 0.375 on PetShop is 3 cases out of 8.

**Table 4 (p. 12).** How many comparisons change sign or reversal status per pipeline stage. One comparison = one method pair on one subsystem.

| Factor | Family | Published: comp / sign / rev | All pairs: comp / sign / rev |
| --- | --- | --- | --- |
| Input representation | RE1 | 12 / 5 / 1 | 42 / 16 / 8 |
| Input representation | RE2 | none | 18 / 5 / 7 |
| Silent failure (duplicated header) | RE1 | 30 / 2 / 2 | 84 / 3 / 4 |
| Denominator (valid only) | RE1 | 30 / 0 / 0 | 84 / 0 / 0 |
| Denominator | RE2 | 71 / 1 / 1 | 146 / 2 / 2 |
| Denominator | OpenRCA | 12 / 0 / 0 | 60 / 0 / 0 |
| Denominator | PetShop | 40 / 0 / 0 | 220 / 0 / 0 |
| Fault re-weighting | RE1 | 30 / 0 / 0 | 84 / 0 / 0 |
| Fault re-weighting | RE2 | 71 / 0 / 0 | 146 / 0 / 0 |
| Fault re-weighting | OpenRCA | 12 / 3 / 3 | 60 / 13 / 15 |
| Fault re-weighting | PetShop | 40 / 1 / 1 | 220 / 2 / 1 |
| Scoring (strict = 1) | OpenRCA | 12 / 4 / 0 | 60 / 11 / 8 |
| Scoring (at least 0.5) | OpenRCA | 12 / 0 / 0 | 60 / 3 / 3 |
| Seed (one vs three-seed mean) | RE1 | 21 / 3 / 4 | 39 / 5 / 6 |
| Seed | RE2 | 19 / 2 / 2 | 28 / 4 / 4 |
| Seed | OpenRCA | 8 / 3 / 3 | 20 / 3 / 3 |

- What it means: the input table is the biggest lever (5 of 12 = 42% of published comparisons flip). Seed choice is second in practice: 3 of 21 (14%) on RE1 and 3 of 8 (38%) on OpenRCA flip when one seed replaces a three-seed mean. Denominator barely matters (1 of 153 published comparisons). Scoring rule and fault weighting only move near-zero differences on OpenRCA.

**Fig. 5 (p. 13).** Not seen. Caption: RE1 accuracy of each method on the reduced table and on the raw export. Key values are given in the text of Section 5.1.

**Table 5 (p. 16).** The 23 surveyed papers with year, venue, whether per-system scores are reported, and what per-case outputs the release contains. Papers: BARO, CIRCA, RCD, TraceRCA, RCAEval, SimpleRCA, OpenRCA, PetShop, Eadro, mABC, MULAN, OCEAN, TVDiag, CHASE, How Far Are We, LEMMA-RCA, SparseRCA, TraceContrast, TraceDiag, RUN, DynaCausal, CausalRCA, Too Many Cooks. "All methods" column: "no" for 20, "partial" for CIRCA, unknown for 2 unreachable releases. Meaning: full recomputation of a main comparison without rerunning methods is possible for zero of the 21 checkable papers.

## Key findings to cite (with page numbers)

- 7 of 23 pooled leads between published RCA methods reverse on at least one subsystem; 2 with CI support (p. 7).
- 14 of 15 leads with pooled margin above the between-subsystem spread hold on every subsystem; 6 of 8 below the spread reverse (p. 7). With probes and baselines: 2 of 64 against 25 of 34 (p. 7).
- Same pattern inside tables already published by the benchmark papers: 27 of 31 against 2 of 39 (p. 7).
- Leave-one-subsystem-out: the pooled ranking picks the worse of two adjacent methods in 8 of 36 decisions (p. 10-11).
- Second release of the same apps: 6 of 18 comparisons change sign, 5 involving BARO (p. 10). BARO drops from 0.736 to 0.144 (OB) and 0.848 to 0.067 (SS) because it ranks a newly recorded disk I/O metric first in 77 of 90 and 81 of 90 cases (p. 10).
- Simple probes and shipped baselines beat published methods: CD-1min pooled 0.822 on RE2 against the best published 0.663 (p. 11); PetShop's ranked-correlation baseline 0.639 against the best published 0.445 (p. 11).
- Input table choice reverses CIRCA vs RCD with CIs excluding zero both ways: +0.315 [0.195, 0.432] against -0.096 [-0.184, -0.005] on SS (p. 13). 5 of 12 published comparisons change sign (p. 13).
- A duplicated column header in 50 of 125 RE1-OB tables moves CIRCA from 0.432 to 0.672 once fixed (p. 6, 13).
- An unpinned dependency makes CausalRCA return its input column order in 30 of 30 test cases (p. 6).
- A single seed instead of a three-seed mean changes the sign of 3 of 21 (RE1), 2 of 19 (RE2) and 3 of 8 (OpenRCA) published comparisons involving a randomized method (p. 14).
- CausalRCA's code defines a seed but never applies it; three runs on RE2-TT give 0.267, 0.133, 0.222 against a reported 0.22 (p. 14).
- TraceRCA's reported 0.66 on RE2-TT is reproduced only if 17 failed cases are dropped; over all cases it is 0.533 (p. 14).
- OpenRCA strict scoring makes BARO, RCD and epsilon-Diagnosis all score 0.000 on Market-1, against 0.057, 0.051, 0.038 with partial credit (p. 14).
- 0 of 21 checkable RCA papers release per-case outputs for every method on every dataset of the main comparison (p. 15).

## Quotable sentences

(Spaces restored by me; the text extraction ran words together. Check wording against the PDF before quoting.)

> "A pooled comparison can be valid for the evaluated mixture without establishing an advantage on each constituent system; yet a method is adopted for one system, and a pooled ranking is read as a guide to that choice." (p. 1)

> "A leaderboard reports the margin; the spread is what it withholds." (p. 7)

> "The raw export is not a uniform penalty; it reorders the methods." (p. 12)

> "two analyses of the same released cases, each a literal reading of the release, report opposite conclusions with the same apparent support." (p. 13)

> "Neither failure raises an error or lowers coverage; the one check that reveals both is whether a method's ranking equals the order of the input columns." (p. 13)

> "A leaderboard that lists only published methods therefore ranks methods that a shipped baseline of the same benchmark outperforms." (p. 11)

> "Where the lead does not hold everywhere, a count such as 'leads on 3 of 4 subsystems' says more than 'outperforms'." (p. 16)

> "We do not propose an RCA method." (p. 3)

> "Our conclusions are limited to offline benchmarks with matched cases; interactive agent benchmarks may behave differently." (p. 18)

## Methodology weaknesses and things glossed over

- **The margin-vs-spread rule does not predict out of sample.** Computed without the held-out subsystem, 4 of 19 above-spread decisions are wrong and 4 of 17 below (p. 11). This is one sentence in Section 4.3, while the abstract and conclusion present spread as what "decides" whether a lead holds. The headline rule is descriptive only.
- **The rule is close to a tautology.** If the standard deviation of k differences is smaller than the absolute mean, the differences will usually share a sign. With k = 3 or 4 the standard deviation is also a very rough estimate. The authors do not discuss this.
- **Small k.** Each family has 3 or 4 subsystems. All "holds everywhere" statements are about 3 or 4 points.
- **Easy pairs inflate stability.** 10 of 23 published pairs involve epsilon-Diagnosis, which always loses (p. 7). Without them, 7 of 13 pairs reverse. The paper does not give this number.
- **Many "reversals" are of leads that were never significant.** A reversal is counted even when the pooled CI includes zero (p. 6). Both CI-supported RQ1 reversals come from one cell (RCD 0 of 26 on PetShop high traffic) (p. 10). After Bonferroni only 1 remains (p. 18).
- **Tiny subsystems.** Two PetShop scenarios have 8 cases (p. 8). The 0.375 max regret is 3 cases.
- **OpenRCA is not an audit of an existing leaderboard.** The methods are run through the authors' own wrapper; OpenRCA's real leaderboard ranks LLM agents, which are not run (p. 4, 18). All scores there are below 0.25.
- **Authors' own probe is not out of sample on OpenRCA.** CD-1min's thresholds were set on OpenRCA before the audit (p. 18).
- **The reference configuration is itself a choice.** The reduced table is taken as reference because BARO's numbers match it. No other method's reported numbers identify the file (p. 6). The authors' own first runs used the raw export (p. 17).
- **RE1 vs RE2 is confounded.** Collection, sampling, metric kinds and faults all change, and cannot be separated (p. 18). The disk I/O explanation for BARO is convincing but it is an observation, not an ablation (they do not rerun BARO on RE2 with the disk I/O columns removed, as far as the text says).
- **Only three seeds**, and PetShop's RCD is run once (p. 5). Seed spread itself is not given a CI.
- **Bootstrap is over cases only.** It does not include seed variance or subsystem sampling.
- **Released implementations, not tuned ones.** They compare "the released implementations as we ran them" (p. 7). No hyperparameter tuning per subsystem. Original authors may dispute configurations.
- **Paper survey is a convenience sample of 23**, checked by one author on two dates (p. 18). LLM sessions helped locate evidence (p. 7).
- **No learned or LLM-based methods.** All 10 published methods are statistical or causal. Nothing about deep models, LLM agents or retrieval. Costs and run time are not reported except to explain exclusions.
- **Only top-1.** One remark shows top-3 changes the BARO picture completely (0.144 to 0.878, p. 14), but no systematic top-k analysis is done.
- **No explicit future work section.**

## Open questions the paper leaves

- Do the same scope and provenance problems appear in **incident retrieval / similar-incident / ticket-triage** evaluation? The paper does not look at this at all. Yes, our work can answer it: our relevance-rule result (Hit@5 0.97 to 0.74) is the retrieval analog of their scoring-rule and input-table findings.
- Does ranking stability depend on **corpus size**? Not applicable to their setting (no corpus). Our rank flips with corpus size are a new axis they do not have.
- Is there a rule that **predicts** which leads will fail on a new system? Their margin-vs-spread rule fails out of sample (p. 11). We could test whether per-service or per-fault spread in our data predicts held-out behaviour, but with few subsystems we would hit the same limit.
- Do the findings hold for **LLM agents and interactive benchmarks**? Explicitly left out (p. 3, 18). Our agent runs (non-deterministic) could add evidence on seed and run variance.
- How many seeds are enough? They show one seed is not enough but do not say how many are. Our multi-seed data (seeds 42, 7, 123) could report the same "sign change under single seed" count.
- Do benchmarks **saturate** for classification on injected faults? They touch it only through Fang et al. (p. 16-17). Our saturation finding complements this.
- Does metric-kind sensitivity (the disk I/O effect) also hit methods that read logs and traces? Only metric rankers were tested across releases.
- Do the results carry over from injected faults on demo apps to real production incidents? Not tested; they "make no claim beyond" the 11 subsystems (p. 18).

## How we can use it

- **Related-work sentence (draft):** "Hu et al. (2026) audit three offline RCA benchmarks and show that 7 of 23 pooled leads between published fault-localization methods reverse on at least one application, and that undocumented pipeline choices such as the input table or a single random seed can flip a comparison. Their audit covers telemetry-based fault localization only; we ask the same validity questions for retrieval of past incidents, where the relevance rule and the corpus size play the role that the input table and the subsystem play in their study."
- **Method to borrow:**
  - The one-line reporting format: pooled difference [CI], won/tied/lost of k, worst subsystem [CI], coverage, input, invalid-output handling (p. 15).
  - Paired per-case differences with percentile bootstrap, B = 10,000, per subsystem (p. 6).
  - "Sign change under one condition swap" tables like Table 4, one row per evaluation choice (relevance rule, corpus size, seed, denominator).
  - "Single seed vs multi-seed mean" row as a direct way to show seed risk (p. 12, 14).
  - Simple probes and shipped baselines as a sanity layer (p. 5).
  - Leave-one-subsystem-out regret (p. 7, 11).
  - The cheap integrity check "does the output equal the input order" (p. 13). Our analog: does the ranking equal corpus order or BM25 order.
  - Release a frozen per-case table with a hash (p. 18).
- **Compare with our results:**
  - Their largest scoring-rule effect where scores are not at the floor: BARO 0.144 at top-1 vs 0.878 at top-3 (p. 14). Ours: relevance rule moves Hit@5 from 0.97 to 0.74. Same kind of result, in retrieval.
  - Their seed result (3 of 21, 2 of 19, 3 of 8 sign changes) backs our claim that single-seed intervals understate uncertainty.
  - Their rank reversals are across applications and releases; ours are across corpus size. Different axis, same message.
  - Their probes beating published methods matches our simple-baseline dominance (HGB) and classification saturation on injected faults.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): helps position a measurement framing. It also limits it: the general claim "RCA benchmark rankings are unstable" is now taken. Our novelty has to be the retrieval / ticket-corpus setting and the relevance-rule and corpus-size axes, which they do not cover.
  - R3.1, R3.12 (multiple runs, non-determinism): direct support, with numbers, that single-seed comparisons flip (p. 14). Also a model for how to report it.
  - R3.13 (replicability): their five maintainer recommendations (p. 16) are a checklist we can state we follow (pinned dependencies, full-case denominator with coverage, per-case outputs, named input tables).
  - R2.4 (synthetic vs real): weak link only. The RE1 vs RE2 analysis shows conclusions do not carry over even between two collections of the same apps (p. 10), which is a caution for any synthetic-to-real claim. The paper has no synthetic-vs-real comparison of its own.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The clearest link is on telemetry collection: which metric kinds are recorded (disk I/O and socket metrics added in RE2) changed a method's accuracy from 0.736 to 0.144 (p. 10). For any tool that ranks metrics or trace signals, the set of collected signals is part of the result and must be reported.
- Raw per-container series against aggregated per-service metrics reorder methods (p. 6, 12-13). The same risk applies when choosing between raw trace events and aggregated features.
- The silent-failure check (output equals input order) is a cheap test worth adding to any analysis pipeline over traces or metrics.
- LLM agents: explicitly out of scope (p. 3, 18). OpenRCA's LLM-agent leaderboard is mentioned but not audited (p. 4). So there is no evidence here about agent evaluation. That gap is open.
- No kernel tracing content.

## To verify

- arXiv id 2606.29159 (from search metadata) is not printed in the extracted text. Check it on the PDF first page or arXiv. Possible conflict: an id starting 2606 means June 2026, but the paper says repositories were checked "on 2 and 3 October 2026" (p. 15, 16). Either the id is wrong or it is a later version.
- Venue: none stated. Layout looks like an ACM journal format but that is a guess, so the field is empty. The anonymous replication link (p. 18) suggests a submission under review.
- Year 2026 is inferred from the October 2026 check date and 2026 references; no date is printed in the extracted text.
- Figures 1 to 5 were not seen (text extraction drops figures). Only captions and in-text values are used.
- Table 1: bold markers (best in column) are lost. Dagger positions for a few cells may be shifted by the extraction (for example CD-1min on Telecom, CD-1min on Bank). Values were cross-checked against pooled means in the text and they match, but confirm daggers and bold on the PDF.
- Table 2: signs and numbers were run together in the extraction (for example "+0.120−0.063"). I split them by position; values agree with Table 1 and the text for the pairs I checked. Bold cells are lost.
- Table 4 and Table 5: column alignment was reconstructed from spacing. Counts match the text where the text repeats them.
- All quotes had missing spaces in the extraction. I restored the spaces. Check exact wording and punctuation before using a quote.
- "7 of 13 pairs reverse without epsilon-Diagnosis" in the weaknesses section is my own arithmetic from p. 7 (23 pairs, 10 involve epsilon-Diagnosis, none of those reverse, 7 reverse in total). The paper does not state it.
- Whether BARO was rerun on RE2 with the disk I/O columns removed: the text does not mention it. Check the replication package before claiming they did not.
- Reviewer ids (N.1, R2.4, R3.1, R3.12, R3.13) are mapped using the short descriptions given to me, not by reading PLAN.md.
