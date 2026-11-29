# 0016 · idea · Reframing proposal before G1: real-data study of incident memory using the Challenge 7 benchmark, PJD v7 and WoL v2

- **type:** idea
- **date:** 2026-11-27T12:09-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Owner asked (before approving G1) for a reframing toward RQs useful in the real world, using newer WoL data and the Public Jira Dataset as in industry-c7. Read industry-c7 README, final paper abstract, sections 03/05/06/07, benchmark-numbers.md, supervisor-comments.md, memory-effectiveness.json. Assets not used in the ICSE paper: 38,001 real log-bearing issue reports from 27 projects with fix commits (external ground truth), per-project memory pools totalling 172,331 resolved issues with creation/resolution times and duplicate clusters, a 4-rule memory firewall, PJD v7 (links, components, changelog) and WoL v2 in MongoDB. INQUEST treats memory as one BM25 voting signal for file localization; it is ablated in the retrieval layer only and the paper states the agent-level contribution is not measured. Weakness of my G1 draft: it rests on synthetic telemetry and generated tickets, so R1.3 stays open. Proposed reframing: study incident memory itself on real data: (1) how often a useful precedent exists at filing time, (2) whether it can be found from logs/narrative, (3) what it changes downstream and when it harms, (4) whether a system can abstain, (5) human check. Ground truth from git (shared fix files) and engineer-made Jira links, not our own rule. Known risks: similar-report voting is old (BugLocator SimiScore), time-aware evaluation is known in bug localization, overlap with INQUEST by the same authors, 'bug report vs incident' terminology. Needs lit round 2 and feasibility counts before PLAN is redrafted. G1 request on the old draft is still pending; do not approve until redraft.

**Why:** All reviewers: novelty incremental, usefulness unproven, relevance rule self-defined, real data text-only. Real data with external ground truth answers three of these at once.

**Evidence:** industry-c7/README.md; industry-c7/paper/final_paper/; industry-c7/data/results/memory-effectiveness.json; notes/INDEX.md
