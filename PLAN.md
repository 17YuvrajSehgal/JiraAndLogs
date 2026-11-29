# Plan: Have We Seen This Before? Finding, Trusting and Refusing Past Incidents for Log-Bearing Bug Reports

Version 0 (draft 2). This file is locked after G2. To change it later, the user types `unlock plan`; the change then goes back to the supervisor.

**Status of this draft (2026-11-28):** rewritten after the owner chose direction B (Q-007), the real-world version of the questions (Q-015), a full rebuild across all usable projects (Q-010), and the true-match definition (Q-011). Draft 1 (controlled telemetry study, the G1 request withdrawn on 2026-11-28) is in git history. Every dataset number below comes from `docs/dataset-study-2026-11-28.md` (scripts in `scratch/ds_*.py`, not yet in the artifact). Numbers marked "estimate" are not measured.

## 1. Problem and motivation

When a new bug report or incident arrives, the first question an engineer asks is "have we seen this before?". If yes, the old issue tells them what was done, who fixed it, and whether this is the same bug coming back. Issue trackers and incident tools answer this with a "similar issues" list, and recent LLM systems put retrieved past incidents into the prompt (`notes/Zhang_2024_ICLRootCausingGPT4.md`, `notes/Guan_2026_OMRAG.md`, `notes/Chen_2024_RCACopilot.md`, `notes/Wang_2025_RepoMem.md`).

Our data shows that the real situation is not "a similar past issue always helps":

- **A true precedent is a minority case.** Of 168,494 fixed bug reports with logs in WoL v2, 7.1% link to an issue resolved before they were filed (section 6 of the dataset study).
- **People often find it late.** On reports with such a link, engineers added it within 1 hour in about half of the cases, but more than 7 days later in 1,980 reports (p90 about 32 days).
- **Look-alikes are common and mostly misleading.** On the 38,001 Challenge 7 reports, when an earlier issue shows the exact same error (same exception and top stack frame), its fix touched one of the same files in only 20.8% of cases. Engineer-linked earlier issues did so in 74.1%.
- **"The same file was fixed before" is not a precedent.** It is true for 92.3% of reports (median 22 such earlier issues), so it only measures how often a file breaks. A frequency baseline must be in every comparison (`notes/Davies_2012_BugReportSimilarity.md`, where a text-free "had a bug before" control matched similar-report retrieval).

So a useful tool must do three things: find the true precedent early, flag when an old bug has come back, and stay silent when there is only a look-alike or nothing. No study measures these on real data.

Our rejected ICSE paper scored ARISE against a relevance rule we wrote ourselves, on synthetic telemetry (reviewer comments N.1, R1.1, R1.3, R1.10, R2.3). This plan replaces both: real reports with logs, and ground truth made by engineers (links) and by git (fix commits).

## 2. Objective

Measure, on log-bearing bug reports from about 52 public projects, how often a true precedent exists at filing time, whether a system can find it earlier than engineers did, whether it can recognise regressions, and how often similar-looking past issues mislead. Build and test an ARISE gate that shows a past issue only when it is likely a true precedent.

## 3. Research questions

Terms (also in `GLOSSARY.md` once approved):
- **True precedent:** an earlier issue, resolved before the new report was filed, that an engineer linked to the report, OR that shows the same error signature AND whose fix changed the same code (Q-011).
- **Look-alike:** an earlier resolved issue with the same error signature whose fix changed different code.
- **Late-found:** the engineer's link to the earlier issue was added more than 7 days after filing.

- **RQ1 How often does the past repeat?** For each report, at filing time: does a true precedent exist, how old is it, and how does this vary across projects and report types (with or without a stack trace, fixed file named or not)? Output: rates with confidence intervals per project.
- **RQ2 Can a system find it sooner than people did?** On late-found reports (1,980 across all projects), given only what was known at filing time, how often do retrievers (BM25, dense, ARISE, an LLM re-ranker) rank the engineer's later link in the top k, and how many days earlier would that be?
- **RQ3 Can a system recognise an old bug that came back?** On reports linked as "Regression" (1,453) and on reports whose bug-introducing commit (found with SZZ) is an earlier fix commit, can a system flag the regression and point to the earlier issue and its fix?
- **RQ4 When does memory mislead?** How often do retrievers return look-alikes instead of true precedents? When look-alikes are given to a downstream consumer (a localizer and 2-3 open LLMs on a sample), does the answer get worse than with no memory, and worse than a frequency prior?
- **RQ5 Can ARISE know when to stay silent?** An ARISE gate decides from the report and the retrieved set whether to show a past issue or say "nothing relevant". Scored with a risk-coverage curve (how many wrong suggestions are shown at each share of reports answered) against always-show, a score threshold, and the frequency prior.
- **RQ6 Do people agree?** 2-3 raters label a sample of 200-400 report and past-issue pairs as true precedent, look-alike or unrelated, with a written rubric and an agreement score. This checks the automatic labels.

Baselines in every comparison: no memory; random earlier issues; most-fixed files (frequency prior); BM25; a dense retriever; nearest-issue label lookup. Every system is scored on the same reports, including reports where a system abstains (`notes/Kim_2013_TwoPhaseBugLocalization.md`).

What stays from the old paper: ARISE's hybrid retrieval and fusion, time-aware memory rules (only issues resolved before filing), and the rigor work (seeds, intervals, paired tests with correction, claim verification).
What is cut: synthetic telemetry datasets (Online Boutique, OTel Demo) as main data, triage classification, the "97% Hit@5" headline, and modelled cost savings.

**Go / no-go check (before large runs, to agree at G2):** on the 31 projects already cloned, (a) the RQ2 pool has at least 1,000 late-found reports with logs after mining, and (b) BM25 alone finds the linked issue in the top 10 for clearly more than random but not almost all late-found reports (if almost all, the task is too easy; if almost none, too hard). If either fails, we report RQ1, RQ3 and RQ4 as a measurement study.

## 4. Data

Sources: Public Jira Dataset v7 (2,686,282 issues, CC-BY-4.0) and World of Logs v2 Jira part (489,560 log-bearing issues), both restored locally in MongoDB; git history of each project.

- **Reports (queries):** issue type Bug, resolution Fixed/Done, log messages present with WoL extraction uncertainty <= 0.05, linked to 1-10 non-merge, non-revert commits on the default branch, fix changes at least one non-test source file (the Challenge 7 rule, re-mined fresh).
- **Projects:** 31 already cloned plus 21 new projects whose commits mention the Jira key for at least 45% of eligible reports (`docs/rebuild-repo-plan.csv`, dataset study section 7). Dropped: closed-source trackers, multi-repo projects, and 6 projects with low commit linkage (FLEX, JBPM, MESOS, SPR, TRAFODION, SQOOP). Expected about 47,000 reports (estimate).
- **Memory:** every issue of the same project resolved before the report was filed, including issues without logs. Duplicate clusters and the report itself are excluded.
- **Closed-source trackers** (10,836 reports) may be used for RQ1 and RQ2 only, as a separate group (Q-016, open).
- **Release:** the mined benchmark is redistributable with attribution (both sources CC-BY-4.0). Cite datasets, not our relation to them.

## 5. Position against prior work (gap)

Full analysis: `literature/gap-analysis.md`, matrix `literature/lit-matrix.csv` (61 notes).

- **Retrieval of past incidents for LLMs** (Zhang 2024, OM-RAG, RCACopilot, RepoMem, OpsAgent): shows gains on average; does not measure how often a true precedent exists, when look-alikes mislead, or abstention.
- **Duplicate detection and link prediction** (`notes/Zhang_2023_DuplicateBugHowFar.md`, `notes/Rakha_2017_RevisitingDuplicateRetrievalEval.md`, `notes/Lueders_2022_BeyondDuplicatesLinkTypes.md`, `notes/Izadi_2022_LinkPredictionLeakage.md`): retrieves earlier duplicates or predicts link types, mostly from text, scored over all reports. Differences: our reports are fixed bugs (true duplicates are closed as Duplicate, so they are not queries), the query has logs, we measure lead time over the engineers who made the link, we separate true precedents from look-alikes, and we test abstention. Lueders 2022 shows detectors confuse other link types with duplicates (57.5% and 44.2%), which supports treating link types separately. Zhang 2023 reports that "different failures with the same underlying fault" are the hardest case for text similarity; logs are where we can test this.
- **History-based bug localization** (`notes/Ye_2016_MappingBugReportsToFiles.md`, `notes/Davies_2012_BugReportSimilarity.md`, `notes/Kochhar_2014_BiasesBugLocalization.md`, `notes/Niu_2024_ABLoTSReplication.md`): uses past fixed reports as a feature; never measures which reports benefit or when history hurts. Localization is a secondary use in RQ4 only.
- **Abstention** (`notes/Kim_2013_TwoPhaseBugLocalization.md`): declines from the report alone at one operating point; no precedent-aware gate and no risk-coverage curve.

**Would a reviewer say "already done"? Maybe, leaning no.** Risks:
1. RQ2 looks like duplicate retrieval. We must show the differences above with numbers (for example, how many late-found links are not Duplicate type).
2. The mechanism (similar past reports) is old (BugLocator, Davies 2012). Our claim is the measurement and the gate, not the retriever.
3. Overlap with our INQUEST paper (under review), which uses 27 of the same projects for file localization. This paper's claims are about precedents; the benchmark is re-mined; INQUEST is cited anonymously (Q-009).
4. Wording: say "log-bearing bug reports from public issue trackers", not "production incidents".
5. The gate may not beat a simple score threshold. That is still reported.

## 6. Feasibility already measured (2026-11-28)

| item | value | source |
|---|---|---|
| eligible reports, all projects | 168,494 | dataset study s.1 |
| linked to an earlier resolved issue | 11,916 (7.1%) | s.6 |
| late-found (> 7 days) | 1,980; 1,121 in the 31 cloned projects | s.6 |
| Regression-typed links | 1,453; 1,061 in the 31 cloned projects | s.6 |
| exact-signature look-alike shares a fixed file | 20.8% (3,024 reports) | s.3 |
| engineer link shares a fixed file | 74.1% (3,930 reports) | s.3 |
| new repos usable | 21 of 27 | s.7 |

Not checked yet: these rates after the new mining rules; signature extraction for C/C++ traces; reliability of link timestamps (bulk edits); SZZ quality on these projects.

## 7. Reviewer comments to answer


**How draft 2 answers the critical comments:**
- **N.1 (novelty):** new main contribution: measurement of true precedents vs look-alikes at filing time, lead time over engineers, regressions, and a gate that abstains (RQ1-RQ5).
- **R1.1, R2.1 (self-defined relevance):** ground truth from engineer links and git fix commits, not our rule.
- **R1.2, R1.10, R2.3, R3.9 (usefulness, hard negatives, judges):** RQ6 human raters on top-ranked results with look-alikes as hard negatives; look-alikes are the main negatives everywhere.
- **R1.3, R2.8 (real data):** all data is real public issue trackers with logs; no synthetic telemetry in the main results.
- **R1.4, R1.8, R1.11, R2.5 (triage):** triage classification is dropped.
- **R2.6, R2.7 (controller, cost):** the old controller and modelled cost are dropped; the gate is defined and scored with risk-coverage.
- **R3.1, R3.2, R3.12, R3.13 (rigor):** seeds, intervals, paired tests, claim verification carried over.

Source: `ICSE/reviewers-comments/R1.txt`, `R2.txt`, `R3.txt`, `final-rejection.txt` (ICSE 2027 #5913, scores 2/2/3, decision: reject).
R1 = Review A, R2 = Review B, R3 = Review C.

The "status" text below is what `icse-review-results/` and `ICSE/reviewer-coverage-table.md` (2026-10-30) say. It was **not re-verified** in this session. Re-verifying it is task T2.1.
Task ids in the table are from draft 1 and are re-assigned in stage 2.

| id | reviewer comment (short) | severity | our response (status as recorded) | task |
|---|---|---|---|---|
| N.1 | All three reviewers: Novelty = 2, "incremental: modest extension, adaptation, combination". Not raised as a question, so the rebuttal could not answer it. | critical | Open. This is the reason for the rejection. Needs a new main contribution, not more rigor. | T1.1 |
| M.1 | The meta-review (#5913D) describes a different paper (coding agents, agent context files). We have no Area Chair view of our paper. | note | Email sent to PC chairs. No reply recorded. | none |
| R1.1 | The 97% Hit@5 rests on an inferred relevance rule (same project + shared component), not validated ground truth. Two tickets can match and still not be helpful. | critical | Partly. Strict rule co-reported (0.744). No evidence of real usefulness in this paper yet. | T1.1 |
| R1.2 | LLM-judge check compares gold matches with random controls. That only shows "less random than random". | critical | Partly. Hard-negative judge run (3.65 vs 3.10, +0.55). Still a model, not people. | T1.2 |
| R1.3 (Q2) | Real corpus is text-only, telemetry datasets are synthetic. The paper cannot show that evidence gathering and capability-gated telemetry reasoning transfer to real telemetry. | critical | Open. Claim was only narrowed. | T2.3 |
| R1.4 | "Triage classification fails on real data" is overstated. It may be noisy labels, missing telemetry, or the resolution-vs-page-worthiness mismatch. | major | Retracted. The 0.500 came from an all-zero feature matrix. Text classifiers reach ROC-AUC 0.57 to 0.70. | T2.1 |
| R1.5 (Q4) | Limited related work. Compare with incident-level systems that already retrieve past incidents (FLASH, Triangle, DeepCT, COMET): inputs, outputs, evaluation, and experiments where possible. | major | Partly. DeepCT + Triangle table done. FLASH and COMET not obtained. No experimental comparison. | T2.2 |
| R1.6 | Word the 97% carefully: "under an inferred project-component relation". | minor | Done in the v2 draft. | T2.1 |
| R1.7 | Report how often project/component metadata is missing, noisy or inconsistent. | major | Done: 75.3% coverage, 23.9% of held-out queries dropped (n = 5,150 not 6,773). Output not stored in a file. | T2.1 |
| R1.8 | Triage labels come from Jira resolution status. Final resolution is not on-call ticket-worthiness or page-worthiness. Qualify the "collapses to chance" claim. | major | Partly. Renamed "resolution-derived labels", stated as a limitation. | T2.1 |
| R1.9 | Artifact: paper says WoL-v3, the link only has WoL-v2. | major | Partly. Bundler fixed and dry-run checked. Not published. | T3.1 |
| R1.10 (Q1) | Provide human judgments that the matches are genuinely useful prior incidents. | critical | Open. No human study run. | T1.2 |
| R1.11 (Q3) | Would the triage conclusion hold under human-annotated page-worthiness labels (urgent / valid not urgent / no action)? | major | Open. Needs human labels, or the claim must be dropped. | T1.2 |
| R2.1 (Q1) | The relevance rule uses component overlap and so does the graph retriever. The 0.970 may partly reflect the labeling rule. How do you make sure the evaluation does not favour ARISE? | critical | Answered by four leakage checks (graph uses LLM-extracted entities, 9.9% vocabulary overlap, graph is the worst retriever). Three of the four have no stored output. | T2.1 |
| R2.2 (Q1) | The strict rule is more meaningful, but the graph also uses symptom overlap. How do the other methods perform under the strict rule? | major | Done: 9-system strict panel, 23 of 24 comparisons significant after BH. | T2.1 |
| R2.3 | Random controls are easy negatives. Stronger: engineers judging the actual top-ranked results against hard alternatives from the same project. | critical | Partly. Done with an LLM judge, not engineers. | T1.2 |
| R2.4 | Synthetic-vs-real comparison is overstated. Task and input both change, so it shows a difference between datasets, not transfer failure. | major | Reframed as two operationalizations in the v2 draft. | T2.1 |
| R2.5 (Q3) | The paper does not say what features the standard classifiers use on Jira, which has no numeric telemetry. | critical | This exposed the zero-filled-feature defect. Retracted and re-run on text. | T2.1 |
| R2.6 (Q2) | MAXCONF(R) is not defined. If it is the max RRF score, the 0.5 threshold is meaningless (max is about 0.049). Define it and its scale, and say how 0.5 was chosen. | major | Defined as its own equation in the v2 draft. Thresholds were never tuned; a sensitivity sweep now exists. Code facts still open: reformulation is a no-op and no LLM call happens at decision time. | T2.4 |
| R2.7 | Controller and cost evaluation lack details. How are the cost savings measured? | major | Partly. Cost is an estimate (counts x a price table), not measured. Wording fixed, robustness check added. No real measurement. | T2.4 |
| R2.8 | Novelty detection and evidence gathering are not fully evaluated on real data. | major | Demoted to negative / unvalidated results. No tool has a measurable benefit. | T2.3 |
| R2.9 | How confidence scores are calculated is hard to follow. | minor | Rewritten in the v2 draft. | T3.2 |
| R3.1 (Q1) | Lack of multiple runs. A fixed seed is not enough for a stochastic process. | major | Done: 5 seeds on all three datasets (bi-encoder), 5 seeds hybrid on WoL only. | T2.1 |
| R3.2 (Q2) | Figure 4 has no confidence intervals and one point per setting, unlike Figure 3. | major | Done. One claim withdrawn because its interval includes zero. | T2.1 |
| R3.3 | Not clear which documents are used ("logs, metrics, traces"). The formalism is hand-wavy. Where does an incident come from, who wrote it, what is the core document? | major | Rewritten in the v2 draft. | T3.2 |
| R3.4 | Intro sentence "near-perfect there yet no better than chance on real incidents" is not understandable. | minor | Rewritten (and the claim itself is retracted). | T3.2 |
| R3.5 | Contribution sentence "identifying retrieval ... as the challenge that does" does not parse. | minor | Rewritten. | T3.2 |
| R3.6 | Why a windowed approach and not a continuous one? | minor | Justified in the v2 draft (the window is the unit the label exists at). | T3.2 |
| R3.7 | Where do labels come from? LLM labelling is suggested, a manual process is implied but never described. | major | All label sources documented. Stated that no human labelled anything. | T3.2 |
| R3.8 | "Release a human-annotation kit": unclear what this means. | minor | The kit did not exist. Sentence corrected. | T3.2 |
| R3.9 | LLM-as-judge has no methodology in the paper. | major | Prompt, model, sampling and scale documented. Protocol replaced by the hard-negative design. | T1.2 |
| R3.10 | "Hybrid-RRF" in Figure 3 is never defined; RRF appears once. | minor | Name unified to "hybrid fusion". | T3.2 |
| R3.11 | When is fine-tuning done? Per incident? Is the model carried over? | major | Documented: offline, once per dataset, frozen at evaluation. Still to disclose: it trains on train + validation. | T3.2 |
| R3.12 | GPU and multicore runs are not deterministic even with fixed seeds, so statistics over repeated runs are needed. | major | Confirmed by our own re-run (0.9050 became 0.8981 with the same config). Seed-aware intervals added. | T2.1 |
| R3.13 | Analysis is not consistently thorough; parts could not be replicated by a research assistant for lack of detail. | major | `verify_claims.py` (19 of 19 passing on 2026-10-27), 8 exact baseline reproductions. Five claims still have no stored output. | T2.1 |

Provisional tasks named above: T1.1 new main contribution with an evaluation against external ground truth; T1.2 human study (relevance, usefulness, page-worthiness); T2.1 re-verify every v2 rigor result and store the missing outputs; T2.2 related-systems comparison; T2.3 real or realistic telemetry, or cut the claims; T2.4 controller and cost made real and measured; T3.1 publish the v3 artifact; T3.2 writing and clarity.

## 8. Sub-objectives (tasks)

Each RQ is broken into tasks. One task = one contract. Work happens one task at a time in stage 3, in this order: T0.x, then T1.1, T2.1, T3.1, T4.1, T4.2, T5.1, T6.1, T7.x. Every task writes a `RUNLOG.md` line per run, fixes seeds, and stores every reported number in a result file under its folder. "Same reports" means every system in a table is scored on the identical report set.

### T0.1: Re-mine the benchmark on 52 projects

- **Goal:** one fresh, uniform dataset of reports, fix commits, gold files and time-safe memory for all usable projects.
- **Method:** port `industry-c7/scripts/mine_benchmark.py` and `build_memory_pools.py` into `experiments/t0_1/`, with one config per project (Jira key prefixes, repo, source extensions, link convention: subject / body / `Fixes:` trailer) for the 31 cloned and 21 new projects in `docs/rebuild-repo-plan.csv` (keep list). Report rule as in PLAN section 4. Memory = every issue of the project resolved before the report's creation, including issues without logs and without fix commits (fix files attached when known); duplicate cluster and the report itself excluded. Snapshot = parent of the first fix commit.
- **Evidence:** `experiments/t0_1/benchmark/<project>.jsonl`, `<project>-memory.jsonl`, `datasheet.json` with the yield of every filter per project.
- **Done when:** `python experiments/t0_1/check_benchmark.py` passes: (a) no report's fix commit is reachable from its snapshot; (b) no memory item was resolved after its report was created; (c) no memory item is the report or in its duplicate cluster; (d) the datasheet funnel sums match the jsonl line counts. The total report count is stated (expected about 47,000, estimate).
- **Files it may change (scope):** `experiments/t0_1/**`

### T0.2: Precedent labels (true precedent / look-alike / none)

- **Goal:** for every report, the labels RQ1-RQ5 need, built only from engineer links and git.
- **Method:** (1) engineer links: every link from a report to an issue resolved before filing, with link type and the time the link was added (Jira changelog); flag links added in bulk (more than 20 link edits by one user within one minute) as untimed. (2) error signature: exception class + first stack frame for Java, Python and C/C++ (gdb/backtrace and `assert` lines) traces; log template from the first error line with Drain (fixed parameters, seed). (3) labels per report-earlier issue pair: true precedent = engineer link, OR same signature AND the two fixes share a changed source file; look-alike = same signature AND no shared fixed file (both fixes known); late-found = first link added more than 7 days after filing.
- **Evidence:** `experiments/t0_2/labels/<project>.jsonl`; `summary.json` with counts per label and project; a hand-checked sample of 50 signatures per language family in `signature_check.md`.
- **Done when:** `python experiments/t0_2/check_labels.py` passes (every true-precedent target resolved before filing; no label uses information after filing except the link-added time, which is only used to define "late-found"); the 150-signature hand check has at least 90% correct extraction per language family, or the failing family is reported and excluded.
- **Files it may change (scope):** `experiments/t0_2/**`

### T0.3: Go / no-go check

- **Goal:** decide whether RQ2 has enough cases and a useful difficulty level before the large runs.
- **Method:** on the 31 already cloned projects after T0.1 and T0.2: count late-found reports; run BM25 (report summary + description + logs as query, earlier resolved issues as corpus) and random earlier issues; measure Hit@10 of the engineer-linked issue.
- **Evidence:** `experiments/t0_3/go_no_go.json` and a short note in the journal.
- **Done when:** the file states (a) late-found count, (b) BM25 Hit@10 and random Hit@10 with 95% bootstrap intervals, and (c) the decision by the rule in PLAN section 3: go if (a) >= 1,000 and BM25's interval is above random's and its point value is below 0.90; otherwise fall back to the measurement study and ask the owner.
- **Files it may change (scope):** `experiments/t0_3/**`

### T1.1 (RQ1): How often the past repeats

- **Goal:** rate, age and spread of true precedents at filing time.
- **Method:** from T0.2 labels: share of reports with at least one true precedent, with a look-alike only, and with neither; age of the newest true precedent; per project and by stratum (stack trace yes/no, fixed file named in the text yes/no, project language). Separate rows for link-based and signature+fix-based precedents. Closed-source trackers as a separate group if Q-016 says yes. 95% intervals by bootstrap over reports, clustered by project for the pooled numbers.
- **Evidence:** `experiments/t1_1/rq1_table.csv`, `rq1_ages.csv`, one figure (rate per project with intervals).
- **Done when:** `python experiments/t1_1/rq1.py` regenerates both tables from T0.2 output with no manual step, and the pooled numbers equal the per-project sums.
- **Files it may change (scope):** `experiments/t1_1/**`

### T2.1 (RQ2): Find it sooner than people did

- **Goal:** can a system rank the engineer's later link at filing time, and how many days earlier.
- **Method:** reports = late-found set (T0.2). Corpus = memory at filing time (T0.1). Systems: random earlier issue; most recent issues; BM25; a dense retriever (one open embedding model, fixed version); ARISE hybrid fusion; BM25 + logs-only query; an LLM re-ranker on the top 20 for a sample (model per Q-012). Metrics: Hit@1/5/10, MRR of the linked issue; lead time = link-added time minus filing time, summed over hits at k=5. Paired bootstrap + Benjamini-Hochberg between systems. Also report: share of late-found links that are Duplicate type (to separate from duplicate detection).
- **Evidence:** `experiments/t2_1/rq2_results.csv`, `lead_time.csv`, per-report rankings `rankings/*.jsonl`.
- **Done when:** all systems are scored on the same reports; `python experiments/t2_1/score.py` recomputes the table from the stored rankings; seeds fixed and recorded.
- **Files it may change (scope):** `experiments/t2_1/**`

### T3.1 (RQ3): Recognise an old bug that came back

- **Goal:** can a system flag a regression and point to the earlier issue and fix.
- **Method:** regression set = reports with a Regression-type link to an earlier resolved issue, plus reports whose bug-introducing commit (SZZ with blame on the fix's changed lines, skipping whitespace, comment and test lines) is the fix commit of an earlier issue. Non-regression controls = other reports of the same projects. Task A (flag): score per report, AUROC and precision at fixed recall. Task B (point): rank earlier issues, Hit@k of the regressed issue. Systems as in T2.1 plus a git-only baseline (earlier issues whose fix touched the report's gold files, most recent first).
- **Evidence:** `experiments/t3_1/regression_set.jsonl` (with source: link / SZZ / both), `rq3_results.csv`.
- **Done when:** a hand check of 50 SZZ regressions is recorded in `szz_check.md` with the share confirmed; `python experiments/t3_1/score.py` recomputes the results.
- **Files it may change (scope):** `experiments/t3_1/**`

### T4.1 (RQ4a): How often retrievers return look-alikes

- **Goal:** what the top of each retriever's list contains: true precedents, look-alikes or neither.
- **Method:** for all reports, the top 10 of each T2.1 system over the full memory; share of true precedents vs look-alikes at each rank; same by stratum.
- **Evidence:** `experiments/t4_1/composition.csv`, one figure.
- **Done when:** computed from stored rankings and T0.2 labels by one script; numbers per system sum to the list size.
- **Files it may change (scope):** `experiments/t4_1/**`

### T4.2 (RQ4b): Does a look-alike make the answer worse?

- **Goal:** measure help and harm of memory on a downstream answer.
- **Method:** downstream task = file localization (gold files from git). Arms on the same reports: no memory; frequency prior (most-fixed files before filing); memory = true precedent only; memory = look-alike only; memory = what the retriever returned. Consumers: the INQUEST-style voting localizer (memory votes for the files its issues fixed, fused with BM25 over code) on all reports with a true precedent or a look-alike; 2-3 open LLMs of different size on a stratified sample of at most 600 reports (Q-012; cluster jobs need the owner's approval and a GPU-hour estimate first). Metrics: Hit@1/5, MRR at file level; paired bootstrap + BH; helped / hurt counts per arm.
- **Evidence:** `experiments/t4_2/arms.csv`, `helped_hurt.csv`, LLM outputs with prompts in `llm/`.
- **Done when:** every arm is on the same reports; the look-alike arm vs no-memory difference has an interval; `score.py` recomputes everything from stored outputs.
- **Files it may change (scope):** `experiments/t4_2/**`, `cluster/t4_2/**`

### T5.1 (RQ5): The ARISE gate

- **Goal:** show a past issue only when it is likely a true precedent; otherwise say "nothing relevant".
- **Method:** gate input = the report and its retrieved top 10 (scores, score gaps, signature match, age, project base rate, link-type-free features only). Model: logistic regression and a gradient-boosted model, trained on earlier time folds and tested on later ones (rolling origin, per project). Label = top-1 is a true precedent. Baselines: always show; score threshold tuned on the training fold; frequency prior. Metrics: risk-coverage curve, area under it (AURC), precision at 50% coverage, share of look-alikes shown.
- **Evidence:** `experiments/t5_1/risk_coverage.csv`, figure, `gate_model.json` with features and thresholds.
- **Done when:** no test fold uses data from after its time; results on the same reports for all baselines; one script regenerates the figure.
- **Files it may change (scope):** `experiments/t5_1/**`, `src/arise_gate/**`

### T6.1 (RQ6): Human check

- **Goal:** do people agree with the automatic labels.
- **Method:** stratified sample of 300 report and past-issue pairs (true precedent by link, true precedent by signature+fix, look-alike, top-1 of ARISE that is neither); written rubric (true precedent / look-alike / unrelated); 2-3 raters (Q-014), blind to the label and the source; reuse `industry-c7/annotation/` tooling. Agreement: Fleiss' kappa (Cohen's for 2 raters) and agreement of the majority with each automatic label.
- **Evidence:** `experiments/t6_1/sample.json`, `rubric.md`, `labels/`, `agreement.json`.
- **Done when:** all pairs have all raters' labels; `agreement.py` recomputes kappa; raters' identities stored outside the artifact.
- **Files it may change (scope):** `experiments/t6_1/**`

### T7.1: Related systems and duplicate-detection baselines (R1.5)

- **Goal:** answer R1.5 and the "this is duplicate detection" risk.
- **Method:** comparison table of FLASH, Triangle, DeepCT, COMET, RCACopilot, OM-RAG and duplicate-detection tools (REP/BM25F per `notes/Zhang_2023_DuplicateBugHowFar.md`) by input, output, evaluation; run REP-style BM25F as an extra system in T2.1 and T3.1.
- **Evidence:** `experiments/t7_1/related_table.md`; REP rows in the T2.1 and T3.1 tables.
- **Done when:** every row cites a notes file; REP results are on the same reports.
- **Files it may change (scope):** `experiments/t7_1/**`, `experiments/t2_1/**`, `experiments/t3_1/**`

### T7.2: Reproducibility and claim checks (R1.9, R3.1, R3.2, R3.12, R3.13)

- **Goal:** every paper number traces to a stored file and can be regenerated.
- **Method:** `experiments/t7_2/verify_claims.py` with one exact check per number in the paper (as in `industry-c7/scripts/verify_claims.py`); seeds and intervals in every table; artifact layout and README; Zenodo bundle of the mined benchmark (both sources CC-BY-4.0).
- **Evidence:** `verify_claims.py` output; artifact zip with checksum manifest.
- **Done when:** all checks pass on a clean checkout; `artifact check` passes.
- **Files it may change (scope):** `experiments/t7_2/**`

### Reviewer comment to task map

| comment | task |
|---|---|
| N.1 novelty | T1.1, T2.1, T3.1, T4.2, T5.1 |
| R1.1, R2.1, R2.2 relevance rule | T0.2 (external labels), T6.1 |
| R1.2, R1.10, R2.3, R3.9 usefulness, hard negatives, judges | T6.1, T4.1 |
| R1.3, R2.8 real data | T0.1 |
| R1.5 related systems | T7.1 |
| R1.7 missing metadata | T0.1 datasheet |
| R1.9, R3.1, R3.2, R3.12, R3.13 artifact and rigor | T7.2 |
| R2.6, R2.9 confidence / gate definition | T5.1 |
| R1.4, R1.6, R1.8, R1.11, R2.4, R2.5, R2.7, R3.3-R3.8, R3.10, R3.11 | dropped claims or writing; answered in the response letter (stage 4) |

## 9. Venue and timeline

- **Target venue(s):** ASE 2027 research track (owner's choice, 2026-11-27), if the go/no-go check passes; otherwise a journal (TOSEM or EMSE). Open question Q-013; supervisor view on hold (Q-004).
- **Deadline:** expected in March 2027; not announced publicly yet.
- **Supervisor check-ins:** not set (Q-004 on hold).
