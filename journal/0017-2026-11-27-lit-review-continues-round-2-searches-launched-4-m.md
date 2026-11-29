# 0017 · note · Lit review continues: round-2 searches launched; 4 more round-1 notes (Agrawal, Huang, Zhang 2023, Chakraborty)

- **type:** note
- **date:** 2026-11-27T15:18-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Owner asked to finish the literature review before any decision on the reframing. Launched two round-2 librarian searches (A: history-based bug localization, recurrence, time-aware evaluation, agents with project memory; B: when retrieval hurts RAG, abstention, RAG in SE, public triage, noise in fix-commit ground truth). New notes: Agrawal_2026_IncidentMemory (staleness only on synthetic data; no past-incident retrieval; no usefulness or harm measured), Huang_2026_OpsHarness (in-context past cases LOWER accuracy on the two strongest models and raise it on the two weakest; unverified memory ends below no memory 0.33 vs 0.43; no nearest-case baseline; one run per cell), Zhang_2023_DuplicateBugHowFar (age and tracker type change results in 5 of 6 cases each; 2011 lexical REP beats deep models; Jira duplicate rate 2.7-3.7%; no-match queries never tested), Chakraborty_2023_ESRO (private Adobe data, 182 outages, leave-one-out so memory not time-ordered, no no-memory arm, ROUGE on 50 outages). Running: Saha, iPACK, DiLink readers. Still unread from round 1: 17 papers. Spot-checks for these 4 not done yet.

**Evidence:** notes/*.md
