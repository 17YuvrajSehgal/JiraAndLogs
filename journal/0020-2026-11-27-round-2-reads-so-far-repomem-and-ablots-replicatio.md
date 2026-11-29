# 0020 · note · Round-2 reads so far: RepoMem and ABLoTS replication do not close the gap; 9 more notes

- **type:** note
- **date:** 2026-11-27T15:31-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

New notes since entry 0019: Chen_2024_RCACopilot, Wang_2025_LLMJudgeSE, Baltes_2022_SamplingSEResearch, Bi_2026_SimpleLLMHarnesses, Pham_2024_CausalRCAHowFar, Zhang_2025_FailureDiagnosisSurvey, Wang_2025_RepoMem, Niu_2024_ABLoTSReplication (plus Liu_2023_iPACK, Saha_2022, Ghosh_2024_DiLink earlier). Running: Asad, Power of Noise, Sufficient Context, MemGovern, Herbold. Key facts. RepoMem (closest competitor, header says ICLR 2026): commit memory for an LLM localizer on SWE-bench, Acc@1 64.8->68.6 Verified, 59.2->60.8 Live; low-history repos lose 13.1 points Acc@5; never counts how often a relevant past commit exists, no split by it, no abstention (named future work twice), no human check; tuned on django (231 of 500 test issues). ABLoTS replication: the leak is in BugCache (resolved date used as cut-off), NOT in the similar-report score; reported MAP 0.488 vs 0.055 replicated but three things changed at once so the drop is not attributable to the leak alone; similar-report TraceScore MAP 0.145 relaxed vs 0.115 strict cut-off (about 17% lower) - this is the one published number for what time-admissibility costs a similar-report signal; no analysis of when history helps or how old useful history is ('Additional investigations are necessary'). RCACopilot recurrence numbers (93.80% within 20 days; 24.96% new category) are undefined and from one private service; its 'Unseen incident' option is never evaluated; memory only 1-2 weeks deep. Wang LLM judge: judges fail on summarization (26 vs human-human 74) and agree with each other while disagreeing with humans; no relevance task. Baltes: word claims as 'bug reports from 27 open-source Jira projects', stratified two-stage sample, publish script and sample. Bi: simple LLM setups reach 65-77% (best 88.9%) on injected-fault telemetry; all pooled public telemetry is fault injection. Pham ASE 2024: structure model for an empirical paper with no new method. INDEX.md and spot-checks for these notes are pending.

**Why:** Decides between the controlled-telemetry plan and the real-data reframing.

**Evidence:** notes/*.md; literature/candidates-2.md
