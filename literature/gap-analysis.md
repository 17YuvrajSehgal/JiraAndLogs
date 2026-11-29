# Gap analysis, round 1 (2026-11-27)

Built from the 20 notes files in `notes/` (see `notes/INDEX.md`) and `literature/lit-matrix.csv`.
All notes were written from extracted text, so figures were not seen. Many venues are unconfirmed (see the index).
Not yet read: 12 Tier 2 papers, 18 Tier 3 papers, and the 7 papers on `literature/MISSING.md`. The most important unread paper is P-001, "When Does AI Actually Help in Incident Response?" (ASE 2026). Its title is close to our candidate question.

## Theme 1: retrieved past incidents as context for an LLM

Notes: `Zhang_2024_ICLRootCausingGPT4`, `Goel_2025_eARCO`, `Guan_2026_OMRAG`, `Tran_2026_CloudIRBench`, `Roy_2024_LLMAgentsRCA`, `Zhang_2023_PACELM`.

**Known.**
- Adding retrieved past incidents to the prompt raises root-cause scores against a no-retrieval arm. This is reported on private Microsoft text incidents (`Zhang_2024_ICLRootCausingGPT4`, `Goel_2025_eARCO`) and on public GitHub issues of one project (`Guan_2026_OMRAG`).
- Relevant examples beat random examples (`Zhang_2024_ICLRootCausingGPT4`).
- A confidence score built from "is the retrieved evidence enough" can be calibrated (`Zhang_2023_PACELM`).

**Contested.**
- The size of the gain depends on the metric and on the setup. ROUGE-L nearly doubles while BERTScore moves 3.61% in the same experiment (`Zhang_2024_ICLRootCausingGPT4`). On public post-incident reports the changes are small and mixed, and three of four RCA metrics fall on one dataset (`Tran_2026_CloudIRBench`). On public GitHub issues the gain is very large, 0.238 to 0.931 (`Guan_2026_OMRAG`), but that memory is leave-one-out with no time order and duplicates stay in it.
- Whether richer incident content helps. Adding discussion comments moved metrics by about one point with mixed sign, with no statistical test (`Roy_2024_LLMAgentsRCA`).
- How correctness is measured. Text-overlap metrics rank the most hallucinating model best (`Roy_2024_LLMAgentsRCA`). LLM judges grade their own model family (`Goel_2025_eARCO`). Human checks are small and report no agreement.

**Nobody has done (in these notes).**
- A hard-negative arm: look-alike incidents with a different root cause.
- A controlled test of when retrieval makes the answer worse. Harm appears only as side results (`Tran_2026_CloudIRBench`, `Goel_2025_eARCO`, `Zhang_2023_PACELM` Table 1).
- A telemetry query. All six papers use ticket text as the query.
- Scoring against fault ground truth. All six score against text written by engineers or by an LLM extractor.
- On public data, a time-ordered memory with duplicates excluded.

## Theme 2: agent memory on public telemetry benchmarks

Notes: `Luo_2025_OpsAgent`.

**Known.** A memory of lessons that the agent wrote after its own correct diagnoses raises OpenRCA accuracy from 10.53% to 16.54% (22 against 14 of 133 cases).
**Contested.** The gain has no reported uncertainty, the split is random, and memory is not built in time order.
**Nobody has done.** A nearest-neighbour label-lookup baseline; human-style tickets as memory; an analysis of misleading retrievals.

## Theme 3: retrieving past cases from telemetry

Notes: `Pastrana_2026_READBench`.

**Known.** For telemetry-to-telemetry retrieval with "same fault type" relevance, learned embeddings do not beat classical methods (0.510 against 0.489 NDCG@10).
**Contested.** The headline metric. A label-aware reranker raises NDCG@10 but drops Hit@10 from 0.897 to 0.561.
**Nobody has done.** A link from retrieval quality to downstream diagnosis; text memory; time-ordered memory; a relevance relation finer than fault type.

## Theme 4: public RCA benchmarks with telemetry

Notes: `Pham_2025_RCAEval`, `Xu_2025_OpenRCA`, `Cai_2026_MultiDatasetFailureDiagnosis`, `Fang_2026_RethinkingRCAEvaluation`.

**Known.** Several third-party benchmarks exist with metrics, logs and traces and fault ground truth. Two use the same applications as our datasets (HipsterShop / Online Boutique, OpenTelemetry Demo).
**Contested.** How realistic they are. RCAEval, AIOps2025, RCA100 and the Fang et al. benchmark are fault injection. OpenRCA calls its failures real-world but never says natural or injected.
**Nobody has done.** None of the four has incident or ticket text. None evaluates incident memory. None has natural production failures that are stated as such.

**What this means for R1.3 and R2.8.** Public data cannot fully answer "your telemetry is synthetic". It can answer a narrower concern: that our results depend on our own injection setup.

## Theme 5: validity of RCA evaluation

Notes: `Fang_2026_RethinkingRCAEvaluation`, `Hu_2026_PooledLeaderboardAudit`, `Buljic_2026_GraphStructureRCAEval`, `Hussain_2026_WhereDoesRCAAccuracyComeFrom`, `Muhammad_2026_RetrievalRerankingDecomposition`.

**Known.**
- Simple rules match or beat published methods on most public RCA benchmarks (`Fang_2026_RethinkingRCAEvaluation`, `Hu_2026_PooledLeaderboardAudit`).
- Rankings reverse across subsystems, seeds and input tables (`Hu_2026_PooledLeaderboardAudit`).
- RCAEval has a prior-only shortcut: a ranker that reads no telemetry scores Avg@5 0.488 against 0.137 for random (`Buljic_2026_GraphStructureRCAEval`).
- The exact injection time leaks the answer (`Hussain_2026_WhereDoesRCAAccuracyComeFrom`).
- One false sentence in the prompt makes an LLM name a wrong service in 21% to 42% of cases (`Hussain_2026_WhereDoesRCAAccuracyComeFrom`).
- A component can look harmful under top-1 accuracy and helpful once retrieval is controlled (`Muhammad_2026_RetrievalRerankingDecomposition`).

**Contested.** Three of the five are preprints without peer review, and one is single-author.
**Nobody has done.** All five study fault localization on telemetry. None covers incident retrieval, triage, ticket corpora or relevance relations. None studies memory.

**What this means for a measurement-only paper.** The RCA side of "benchmarks are too easy and rankings are unstable" is taken by several 2026 papers. Our measurement findings would have to stand on the retrieval and ticket-corpus side only.

## Theme 6: relevance ground truth and judging

Notes: `Lueders_2022_BeyondDuplicatesLinkTypes`, `Thomas_2024_LLMSearcherPreferences`, `Ahmed_2025_LLMReplaceManualAnnotation`, `Clarke_2024_LLMRelevanceCantReplaceHuman`.

**Known.**
- Jira issue links are a human-made relation; about 90% stay inside one project (`Lueders_2022_BeyondDuplicatesLinkTypes`).
- Random negatives inflate detector scores (`Lueders_2022_BeyondDuplicatesLinkTypes`).
- Two to three raters, 200 to 1,000 items and Krippendorff's alpha are normal in SE annotation studies (`Ahmed_2025_LLMReplaceManualAnnotation`).
- An LLM judge chosen against a human gold set can reach kappa 0.64 on web search (`Thomas_2024_LLMSearcherPreferences`).

**Contested.** Whether LLM judges can replace humans. Overall rank agreement is 0.89 but only 0.51 among the top 20 systems (`Clarke_2024_LLMRelevanceCantReplaceHuman`). LLM judges agree with each other more than with humans (`Ahmed_2025_LLMReplaceManualAnnotation`).
**Nobody has done.** A human usefulness study on similar-incident or past-ticket retrieval with an agreement statistic and same-project hard negatives. A measured error or missing rate for Jira links. An LLM-judge validity check for relevance on SE artifacts.

## The gap, in one sentence

No study in these notes tests when retrieved human-style incident tickets help or hurt root-cause analysis under the controls that prior work lacks: a telemetry query, a time-ordered memory with duplicates removed, look-alike hard negatives, prior-only and label-lookup baselines, and correctness scored against fault ground truth.

## Our position, in one sentence

We run that controlled study with ARISE as the retriever, on our two telemetry-to-ticket datasets and on third-party telemetry benchmarks, we link retrieval quality to the downstream gain, and we check our relevance labels with human raters.

## "Is this already done in X?" check against the closest three papers

| Closest paper | What a reviewer could say | Honest answer |
|---|---|---|
| `Zhang_2024_ICLRootCausingGPT4` | "The with/without ablation and relevant-vs-random are already there." | Yes for those two arms. It has no hard negatives, no telemetry, no fault ground truth, private data, and never reports a case where retrieval is worse. Our claim must not be "retrieval helps". |
| `Guan_2026_OMRAG` | "Resolved tickets as memory on public data, with a no-retrieval arm, is done." | Yes. It is text only, one project, leave-one-out with no time order, duplicates in memory, one extractor for ground truth and memory. Our difference is the controls and the telemetry query. |
| `Luo_2025_OpsAgent` | "Memory ablation on a public telemetry benchmark is done." | Partly. Its memory is self-written lessons, the split is random, the gain is 8 cases with no uncertainty, and there is no label-lookup baseline. |

**Verdict: "maybe".** A reviewer could still call a controlled re-evaluation incremental. Four things decide it:

1. **P-001 is now read (update, same day): partial overlap, mostly in title wording.** `Ma_2026_WhenDoesAIHelpIncidentResponse` studies which machine-posted message in a live incident thread a human acts on (private data, one company, labels from observed human follow-up, kappa 0.89). It has no RCA correctness, no telemetry query, no fault ground truth, no hard negatives and no study of conditions. It does report retrieval hurting once: two TF-IDF-retrieved past incidents as in-context examples drop its message ranker from MRR .688 to .433. So the gap sentence must say "no systematic study of the conditions under which retrieved incidents hurt RCA", not "nobody has reported harm". Thirty candidate papers remain unread.
2. **The result could be null.** Our run 1 on World of Logs was null because the query contained the answer. A null under good controls is publishable only if the design has dynamic range (the oracle arm must beat the no-memory arm).
3. **Ticket memory on telemetry benchmarks is synthetic.** No public benchmark has ticket text. Tickets must be generated from fault labels, as in our own datasets. A ticket written from the label can turn retrieval into label lookup. So a label-lookup baseline and a hard-negative arm are required, and R1.3 stays partly open.
4. **Overlap with our own Challenge 7 paper (under review).** It reports that memory value grows with memory density, for fault localization. The ARISE paper must use a different downstream task (root-cause diagnosis from telemetry) and must not restate that result as new.

## Risks to the notes themselves

- All 20 notes come from extracted text. Table cells were sometimes fused and figures were not seen. Each notes file lists what to check under "To verify".
- `Pastrana_2026_READBench` is a partial read (pages 50 to 61).
- Venue, year or DOI is unconfirmed for 12 of the 20 papers.

---

# Round 2 update (2026-11-27): two framings compared

Based on 57 papers with notes (`notes/INDEX.md`, `literature/lit-matrix.csv`). All notes come from extracted text; figures were not seen. Not read: 8 round-1 background papers on telemetry benchmarks and anomaly detection (deferred), `Amiraz_2025` and `Faggioli_2023` (PDF text not extractable), and 4 papers on `literature/MISSING.md` (P-008 to P-011). Tu et al., "Be careful of when" (FSE 2018) is cited second-hand and not fetched yet.

## Corrections to round 1

- **"A telemetry query with incident memory" is not new.** `Chakraborty_2023_ESRO` uses fired alerts as the query and past outage reports as the answer. The gap is its controls (no no-memory arm, memory not time-ordered), not the combination.
- **"Time-ordered evaluation matters for issue memory" is not established by prior work.** After full reads, prior work measures the cost of a time rule on a similar-report signal once: MAP 0.145 relaxed against 0.115 strict (`Niu_2024_ABLoTSReplication`). `Rakha_2017`, `Ledel_2021_Broccoli`, `Izadi_2022` and `Rao_2026` measure other things (search window, code version, training-split leakage, training transfer).
- **Harm has been reported as a side result in more places than round 1 found:** `Ma_2026`, `Huang_2026_OpsHarness`, `Wang_2025_RepoMem`, `Wang_2026_MemGovern`, `Tran_2026`, `Goel_2025`, `Zhang_2023_PACELM`, `Chen_2024_RCACopilot` (more context lowers F1 0.766 to 0.440). None studies the conditions.

## Theme 7: history and memory for code localization (new)

**Known.** Votes from similar past reports or commits raise average localization accuracy, in classic tools and in LLM agents (`Wang_2025_RepoMem`: Acc@1 64.8 to 68.6; `Wang_2026_MemGovern`: +2.4 to +9.4 points). Gains are larger for weaker models (`Wang_2026_MemGovern`, `Huang_2026_OpsHarness`). Restricted candidate pools and old data flatter learned methods; lexical baselines often win (`Rakha_2017`, `Zhang_2023_DuplicateBugHowFar`, `Huang_2026_IssueCommitLinking`).
**Contested.** Whether memory helps where history is thin: `Wang_2025_RepoMem` loses 13.1 points Acc@5 on low-history repositories and only guesses why. Whether the reported gains are free of leakage: `Wang_2026_MemGovern`, `Dihan_2026_PatchRecall` and `Luo_2026_AdaRepairMem` state no time rule on their memory.
**Nobody has done.** A count of how often a useful earlier issue exists at filing time. A measured age of useful precedents. A split of the gain by precedent exists / none / look-alike only. Abstention ("deciding when to use memory" is named as future work in `Wang_2025_RepoMem`). A human check of retrieved precedents. Any of this on reports with logs, or outside Python SWE-bench repositories.

## Theme 8: retrieval harm and abstention (new)

**Known.** On open-domain question answering, high-ranked passages without the answer lower accuracy on every model tested (`Cuconasu_2024_PowerOfNoise`). Models answer when the context is insufficient instead of abstaining (`Joren_2025_SufficientContext`).
**Contested.** "Random documents help" holds for one of four models (`Cuconasu_2024_PowerOfNoise`). SE evidence of harm is tiny or forced by the prompt (`Weng_2026`, n = 17; `Yadav_2026`, constructed cases).
**Nobody has done.** The no-precedent and look-alike-only cases for a software task at scale. Risk-coverage reporting for abstention in any SE retrieval paper read.

## Theme 9: ground truth and time admissibility (new)

**Known.** About a third of "bugs" in five localization benchmarks are not bugs; method rankings do not change (`Asad_2026_NoisyIssues`). In Apache Jira projects, 7% to 21% of changed production files contain no bug-fixing line (`Herbold_2022_TanglingBugFixCommits`). Key-in-message issue-commit links are standard ground truth, and their miss rate is not quantified in the papers read (`Huang_2026_IssueCommitLinking`).
**What it means for us.** Results must also be reported on a cleaned subset (not-a-bug filter; whitespace and comment-only files removed), with a hand-checked sample of links.

## Theme 10: incident systems on private data (new)

**Known.** Team assignment and diagnosis systems at Microsoft, Salesforce and Adobe use past incidents (`Yu_2025_Triangle`, `Wang_2024_COMET`, `Liu_2026_IntelligentTriage`, `Chen_2024_RCACopilot`, `Saha_2022`, `Chakraborty_2023_ESRO`).
**Nobody has done.** None isolates what past incidents contribute with a clean arm. None is reproducible. Recurrence is quantified once, on 653 incidents of one service, with undefined terms (`Chen_2024_RCACopilot`).
**Use for R1.5.** A task-and-capability table, plus their retrieval ideas re-implemented as baselines on public data. A head-to-head is not possible: they need team labels and live monitoring access.

## Framing A (the G1 draft): controlled telemetry study

"When do retrieved tickets help or hurt RCA of a failure described by telemetry, scored against the injected fault?"

- For: fault ground truth needs no judge; third-party benchmarks exist.
- Against: every public telemetry benchmark read is fault injection (`Pham_2025_RCAEval`, `Cai_2026`, `Fang_2026`, `Bi_2026`), so R1.3 stays open. None has ticket text, so tickets must be generated from labels and retrieval can become label lookup. Simple LLM setups already reach 65% to 77%, best 88.9% (`Bi_2026_SimpleLLMHarnesses`), which leaves little room. RCAEval has a prior-only shortcut (`Buljic_2026`). ESRO already combined alerts with past outage reports.

## Framing B (proposed): incident memory on real issue trackers

"For real bug reports with logs, how often does a useful earlier resolved issue exist, can it be found at filing time, what does it change for fix localization, when does it mislead, and can a system abstain?"

- Data in hand: 38,001 log-bearing reports from 27 projects with fix commits; 172,331 resolved issues with timestamps and duplicate clusters; a four-rule time firewall (`industry-c7/`).
- For: ground truth comes from git and engineer-made links, not from our own rule (R1.1, R2.1). Reports and logs are real (R1.3, with the limit that reporters curated the logs). The hard half of the task is unsolved (INQUEST hard-stratum Acc@1 52.8%, from `industry-c7/paper/final_paper/main.tex`, not re-verified here). The five questions are open in every paper read. A practitioner can act on each answer.
- Against: the voting mechanism is old (BugLocator 2012; `Dihan_2026_PatchRecall` in an LLM pipeline). `Wang_2025_RepoMem` is a close system paper at a top venue. Same data and authors as INQUEST, which is under review. "Bug report" is not "incident"; claims must be worded as "bug reports with logs from 27 open-source Jira projects" (`Baltes_2022`). Ground truth has two measured noise sources (`Asad_2026`, `Herbold_2022`).

## The gap, in one sentence (Framing B)

Past issues are now used as memory for LLM localization and diagnosis, but no study measures how often a useful precedent exists when a report is filed, how old it is, what it changes when it exists and when it does not, or whether a system can decline to use it, under a time-admissible memory and with ground truth not defined by the authors.

## Our position, in one sentence (Framing B)

On 38,001 real log-bearing reports from 27 projects, with a time-firewalled memory of 172,331 resolved issues, we measure precedent availability and age, retrievability, the downstream effect split by precedent / none / look-alike for a retriever and for LLMs of different strength, and abstention, and we check the precedent relation with human raters and a cleaned-label subset.

## "Is this already done in X?" check (Framing B)

| Closest paper | What a reviewer could say | Honest answer |
|---|---|---|
| `Wang_2025_RepoMem` | "Memory for LLM localization with a before-the-issue rule is done." | Yes for the system. It has no precedent count, no split, no abstention, no human check, one model, Python SWE-bench only, and its low-history harm is unexplained. Our claim must be the measurement, not the mechanism. |
| `Niu_2024_ABLoTSReplication` | "Time-admissible evaluation of a similar-report score is done." | Once, for one score, with a one-year window that is never varied, and no analysis of when it helps. It overlaps with our projects, so numbers will be compared. |
| `Chen_2024_RCACopilot` | "Recurrence is already quantified." | On 653 incidents of one private service, with undefined terms and a memory one to two weeks deep. |

**Verdict: "maybe", leaning to "not done".** Remaining risks: (1) the mechanism is old, so the paper stands or falls on the quality of the measurement; (2) overlap with INQUEST must be managed, and this paper must not re-report its localization numbers as new; (3) a result such as "useful precedents are rare" is still a result, but the downstream experiment needs enough precedent-present cases to have power, which the feasibility count must show before G2; (4) P-008 (Kim et al. 2013, abstention in bug localization) and Tu et al. 2018 are unread.

## Feasibility checks needed before the plan is redrafted (not run yet)

1. Share of the 38,001 reports with at least one earlier, firewall-admissible issue that shares a fix file; by project and by project age. (An early figure in `industry-c7/data/results/memory-effectiveness.json`: retrieved memory surfaced a gold file for 46.75% of a 400-report sample. This is a retrieval hit rate, not the existence rate.)
2. Share with an engineer-made Duplicate, Cause or Relate link to an earlier issue, from the Public Jira Dataset.
3. Age distribution of the nearest useful precedent.
4. Overlap between our 27 projects and the public line-level labels of `Herbold_2022`.
5. Cost of a not-a-bug label check on 38,001 reports (about 0.0003 dollars per issue in `Asad_2026`).
