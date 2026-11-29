# Literature candidates, round 2 (2026-11-27)

**Round question:** for a real-data study of incident memory on public issue trackers, what is already measured about (a) how often a useful earlier issue exists, (b) how much history adds to fix localization, (c) when history or retrieved context misleads, (d) abstention, (e) noise in fix-commit ground truth?

**Sources that worked:** OpenAlex, arXiv API, our own Challenge 7 survey (`industry-c7/paper/docs/REMEMBER Related Work ... .md`). **Failed again:** Semantic Scholar (429), DBLP (blocked).
**Limits:** most rows are abstract-level. Full text was read by the librarian only for RepoMem, the ABLoTS replication, RCACopilot, MemGovern and AdaRepair-Mem. Venues marked (u) are unconfirmed. Several 2026 rows are arXiv preprints.

Already in the project (not re-listed): Zhang 2024 ICL, PACE-LM, Lüders 2022, Zhang 2023 "How Far Are We", Ma 2026, COMET, DiLink, Saha 2022, Montgomery 2022, RCACopilot (`referenced-research-papers/5.pdf`, no notes file yet), BugLocator (PDF in `industry-c7/`).

## Tier 1: decides the reframing

| rank | title | authors | year | venue | cites | DOI / URL | OA | why it matters |
|---|---|---|---|---|---|---|---|---|
| 1 | Improving Code Localization with Repository Memory (RepoMem) | Wang et al. | 2025 | arXiv 2510.01003 (comment: ICLR 2026) (u) | u | arxiv.org/abs/2510.01003 | yes | Closest competitor. Commit-history memory for an LLM localizer on SWE-bench: Acc@1 64.8 to 68.6; repos with short history lose 13.1 points Acc@5. No rate of "a relevant past commit exists". |
| 2 | An Extensive Replication Study of the ABLoTS Approach for Bug Localization | Niu et al. | 2024 | EMSE 29(6) | 6 | 10.1007/s10664-024-10537-6 | yes, arXiv 2605.11790 | History feature leaked future fixes; reported MAP 0.488 vs replicated 0.055. Similar-report score alone MAP 0.115 to 0.145. |
| 3 | Automatic Root Cause Analysis via LLMs for Cloud Incidents (RCACopilot) | Chen et al. | 2024 | EuroSys | 473 | 10.1145/3627703.3629553 | have PDF | Recurrence numbers: about 75% of 653 incidents in an already-seen root-cause category; 93.80% of recurring ones return within 20 days. One private service. |
| 4 | Noisy Issues, Noisy Results: Mislabeling in IR-based Bug Localization | Asad et al. | 2026 | arXiv 2611.05314 | 0 | 10.48550/arxiv.2611.05314 | yes | 34.82% of issues in five benchmarks mislabeled; MRR drops 4.68 to 21.74% when removed. Direct threat to our ground truth. |
| 5 | A fine-grained data set and analysis of tangling in bug fixing commits | Herbold et al. | 2022 | EMSE | 100 | 10.1007/s10664-021-10083-5 | yes, arXiv 2011.06244 | Only 17 to 32% of changed lines in fix commits fix the bug. Standard citation for noisy fix-file ground truth. |
| 6 | The Power of Noise: Redefining Retrieval for RAG Systems | Cuconasu et al. | 2024 | SIGIR | 713 | 10.1145/3626772.3657834 | yes, arXiv 2401.14887 | Look-alike passages without the answer hurt; random ones do not. Template for the look-alike experiment. |
| 7 | The Distracting Effect: Understanding Irrelevant Passages in RAG | Amiraz et al. | 2025 | ACL | 89 | 10.18653/v1/2025.acl-long.892 | yes | A per-passage measure of how much a passage distracts the LLM. |
| 8 | Sufficient Context: A New Lens on Retrieval Augmented Generation Systems | Joren et al. | 2025 | ICLR | 163 | 10.48550/arxiv.2411.06037 | yes | Splits RAG errors by whether the retrieved context was enough; selective answering. Method for "no useful precedent". |
| 9 | Where Should We Fix This Bug? A Two-Phase Recommendation Model | Kim et al. | 2013 | IEEE TSE | 223 | 10.1109/tse.2013.24 | no | Abstention precedent in bug localization: predicts for about half of reports, about 70% of those right. |
| 10 | MemGovern: Enhancing Code Agents through Learning from Governed Human Experiences | Wang et al. | 2026 | arXiv 2601.06789 | u | arxiv.org/abs/2601.06789 | yes | 135K experience cards from GitHub issues; gains +2.4 to +9.4 points; plain RAG hurts one model; no date cutoff stated. |
| 11 | AdaRepair-Mem: Adaptive Experience Orchestration for Repository-Level Program Repair | Luo et al. | 2026 | arXiv 2609.20130 | u | arxiv.org/abs/2609.20130 | yes | Memory per repo very uneven (82 vs 1); more memory does not reliably help; no temporal control stated. |
| 12 | PatchRecall: Patch-Driven Retrieval for Automated Program Repair | Dihan et al. | 2026 | arXiv 2604.10481 | u | arxiv.org/abs/2604.10481 | yes | Similar past issues give previously edited files as candidates for an LLM. Same mechanism as ours on SWE-Bench. |
| 13 | Cross-Project Bug Localization: What Works, What Doesn't, and Why | Rao et al. | 2026 | arXiv 2610.17578 | 0 | 10.48550/arxiv.2610.17578 | yes | Negative transfer in 9.5% to 30.2% of project pairs. Nearest "past bugs can hurt" result (training, not retrieval). |
| 14 | Using Bug Report Similarity to Enhance Bug Localisation | Davies et al. | 2012 | WCRE | 41 | 10.1109/wcre.2012.22 | no | Early measured gain from similar reports (372 bugs). |
| 15 | Mapping Bug Reports to Relevant Files: A Ranking Model, a Fine-Grained Benchmark, and Feature Evaluation | Ye et al. | 2016 | IEEE TSE | 105 | 10.1109/tse.2015.2479232 | u | Per-feature evaluation of history and collaborative-filtering features. Numbers not read yet. |
| 16 | Temporal Validity on Real Software Histories: Eliminating Stale-Fact Errors in Code-Assistant Memory over GitHub Fixes | Yadav | 2026 | arXiv 2608.20685 | u | arxiv.org/abs/2608.20685 | yes | Stale facts served 36 to 38% of the time; single-author preprint, 130 cases. |
| 17 | Back to the Basics: Rethinking Issue-Commit Linking with LLM-Assisted Retrieval | Huang et al. | 2026 | ICSE (track u) | 14 | 10.1145/3744916.3764530 | yes, arXiv 2507.09199 | Link recovery loses over half its performance under realistic distractors. |
| 18 | When Retrieval Hurts Code Completion: A Diagnostic Study of Stale Repository Context | Weng et al. | 2026 | arXiv 2605.14478 | 5 | 10.48550/arxiv.2605.14478 | yes | Retrieval harm in SE, but only 17 samples. |
| 19 | GitBugs: Bug Reports for Duplicate Detection, Retrieval Augmented Generation, Triage, and More | Patil et al. | 2025 | arXiv 2504.09651 | 9 | 10.48550/arxiv.2504.09651 | yes | 150K reports from 9 projects. A public dataset to position against (no logs, no fix commits per the abstract). |
| 20 | Broccoli: Bug Localization with the Help of Text Search Engines | Ledel, Herbold (authors as printed in the paper; the search metadata said Hirsch, Hofer) | 2021 | arXiv 2109.11902 | u | arxiv.org/abs/2109.11902 | yes | Time-aware evaluation changes results across 82 projects. |
| 21 | Potential Biases in Bug Localization: Do They Matter? | Kochhar et al. | 2014 | ASE | 85 | 10.1145/2642937.2642997 | yes (SMU) | Already-localized reports inflate results. Our "easy" stratum is the same idea. |
| 22 | An Empirical Study on Data Leakage and Generalizability of Link Prediction Models for Issues and Commits | Izadi et al. | 2022 | arXiv 2211.00381 | 6 | 10.48550/arxiv.2211.00381 | yes | Random splits inflate issue-commit linking. |

## Tier 2: related work, cite or skim

| title | authors | year | venue | DOI / URL | note |
|---|---|---|---|---|---|
| Version History, Similar Report, and Structure (AmaLgam) | Wang, Lo | 2014 | ICPC | 10.1145/2597008.2597148 | +12.5% MAP from history (per our survey) |
| AmaLgam+ | Wang, Lo | 2016 | JSEP | 10.1002/smr.1801 | five sources |
| Bench4BL | Lee et al. | 2018 | ISSTA | 10.1145/3213846.3213856 | in our survey |
| The ABLoTS Approach ... Is It Replicable and Generalizable? | Niu et al. | 2023 | MSR | 10.1109/msr59073.2023.00083 | short version of Tier 1 rank 2 |
| On the Influence of Biases in Bug Localization | Widyasari et al. | 2022 | SANER | 10.1109/saner53432.2022.00027 | replication of Kochhar |
| Predicting Faults from Cached History | Kim et al. | 2007 | ICSE | 10.1109/icse.2007.66 | bug locality lineage |
| BugCache for Inspections: Hit or Miss? | Rahman et al. | 2011 | ESEC/FSE | 10.1145/2025113.2025157 | tests cache assumptions |
| Recurring Bug Fixes in Object-Oriented Programs | Nguyen et al. | 2010 | ICSE | 10.1145/1806799.1806847 | recurrence in code peers |
| A Characterization Study of Repeated Bug Fixes | Yue et al. | 2017 | ICSME | 10.1109/icsme.2017.16 | title-level |
| An Empirical Study on Recommendations of Similar Bugs | Rocha et al. | 2016 | SANER | 10.1109/saner.2016.87 | 59% of developers would use similar-bug suggestions |
| SWE-Exp | Chen et al. | 2025 | arXiv 2507.23361 | | experience bank for issue resolution |
| ExpeRepair | Mu et al. | 2025 | arXiv 2506.10484 | | dual memory for repair |
| HAFix | Shi et al. | 2026 | EMSE | 10.1007/s10664-026-10833-3 | history in prompts, small data |
| Shortcutting the Fix | Ludwig et al. | 2026 | arXiv 2609.06780 | | agents exploit git history |
| Continuously Learning Bug Locations | Mindom et al. | 2026 | TOSEM | 10.1145/3771929 | drift over time |
| Making Retrieval-Augmented LMs Robust to Irrelevant Context | Yoran et al. | 2024 | ICLR | 10.48550/arxiv.2310.01558 | standard citation |
| Benchmarking LLMs in RAG | Chen et al. | 2024 | AAAI | 10.1609/aaai.v38i16.29728 | negative rejection test |
| Toward Robust RALMs | Park et al. | 2024 | TACL | 10.1162/tacl_a_00724 | taxonomy of bad retrieval |
| NoMIRACL | Thakur et al. | 2023 | Findings of EMNLP 2024 (u) | arxiv.org/abs/2312.11361 | answer vs refuse, both error directions |
| Do Retrieval Augmented LMs Know When They Don't Know? | Zhou et al. | 2026 | AAAI | 10.1609/aaai.v40i41.40822 | over-refusal |
| Know Your Limits: A Survey of Abstention in LLMs | Wen et al. | 2025 | TACL | 10.1162/tacl_a_00754 | metrics for abstention |
| Self-RAG; Adaptive-RAG; Corrective RAG | Asai; Jeong; Yan | 2024 | ICLR; NAACL; (u) | | adaptive retrieval baselines |
| Evaluating Retrieval Quality in RAG | Salemi et al. | 2024 | SIGIR | 10.1145/3626772.3657957 | per-document downstream scoring |
| CodeRAG-Bench | Wang et al. | 2025 | Findings of NAACL | 10.18653/v1/2025.findings-naacl.176 | retrieval quality vs gain in code |
| An Empirical Study of Retrieval-Augmented Code Generation | Yang et al. | 2025 | TOSEM (u) | arxiv.org/abs/2501.13742 | TOSEM precedent |
| Not All RAGs Are Created Equal | Ke et al. | 2026 | arXiv 2605.14503 | | component study of RAG in SE |
| Repoformer | Wu et al. | 2024 | ICML | 10.48550/arxiv.2403.10059 | decide when to retrieve, in SE |
| A Knowledge Enhanced LLM for Bug Localization | Li et al. | 2025 | Proc. ACM Softw. Eng. | 10.1145/3729356 | check what "knowledge" is |
| TriagerX | Mamun et al. | 2025 | TSE (u) | arxiv.org/abs/2508.16860 | public triage baseline |
| Triage in Software Engineering: A Systematic Review | Zhao et al. | 2025 | arXiv 2511.08607 | | 234 papers |
| LinkAnchor | Akhavan et al. | 2026 | Proc. ACM Softw. Eng. | 10.1145/3808191 | quotes 42.2% correctly linked issues (trace the source) |
| LLM-Based Detection of Tangled Code Changes | Opu et al. | 2026 | MSR | 10.1145/3793302.3793351 | possible cleaning filter |
| How to Fight Production Incidents? | Ghosh et al. | 2022 | SoCC | 10.1145/3542929.3563482 | have PDF (2.pdf); recurrence not in abstract |

## What this round found

Already measured by others:
- Average gain from similar-report or commit history in localization, classic and LLM (Davies 2012, AmaLgam, RepoMem, MemGovern).
- Future-history leakage can create a method's whole advantage (ABLoTS replication).
- Look-alike context hurts LLM answers more than random context, on open-domain QA (Power of Noise, Distracting Effect).
- Abstention methods and the two error directions, on QA (Sufficient Context, NoMIRACL, Zhou 2026).
- Fix-commit ground truth is noisy (Herbold 2022, Asad 2026).
- Recurrence at category level for one private service (RCACopilot).

Not found in this search (limits of the search, not proof of absence):
- The share of new bug reports that have, at filing time, an earlier resolved report whose fix touched the same files or that engineers linked.
- How old the useful precedent is, measured (not assumed) on real trackers.
- A split of the history gain by "precedent exists / does not exist / only look-alikes exist".
- Retrieved past issues misleading an LLM in fault localization or diagnosis, as a controlled study.
- Abstention on "no useful precedent" for issue retrieval.
- Any of the above on log-bearing reports.
