# 0010 · note · Read-paper round 1 batch A in progress: 7 of 13 Tier 1 notes written

- **type:** note
- **date:** 2026-11-27T01:43-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Reader agents wrote notes for Zhang_2024_ICLRootCausingGPT4, Tran_2026_CloudIRBench, Fang_2026_RethinkingRCAEvaluation, Hu_2026_PooledLeaderboardAudit, Hussain_2026_WhereDoesRCAAccuracyComeFrom (renamed from Unknown_ after authors were read from the paper), Pham_2025_RCAEval, Luo_2025_OpsAgent. Still running: Roy, Pastrana (READ-Bench), Buljic, Xu (OpenRCA), Cai. Queued: Muhammad. Readers work from pypdf text with page markers in literature/text/ (gitignored) because pdftoppm is not installed; figures are not visible and are listed under To verify in each notes file. Reader rules are in literature/reader-brief.md. Spot-checks (3 numbers per notes file) and notes/INDEX.md are NOT done yet. Findings so far: with/without retrieval ablation exists on private text (Zhang) and weakly on public text (Tran, negative on Google Cloud); RCA benchmark validity for fault localization is crowded (Fang, Hu, Hussain); none tests when incident memory helps or hurts with telemetry queries, hard negatives and fault ground truth; OpsAgent memory gain is 22 vs 14 of 133 cases, no uncertainty, memory not time-ordered; RCAEval is injected, has repeats usable as past incidents, needs controls (no exact onset, no-telemetry baseline). Extra paper to fetch: Gopal and Krishnan 2026, arXiv 2607.13548.

**Why:** Decides PLAN row N.1; contribution not chosen yet.

**Evidence:** notes/*.md, literature/candidates-1.md
