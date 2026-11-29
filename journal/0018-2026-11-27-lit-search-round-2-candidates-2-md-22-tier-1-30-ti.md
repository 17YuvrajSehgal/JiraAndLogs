# 0018 · note · Lit search round 2: candidates-2.md (22 Tier 1 + 30 Tier 2); 3 more round-1 notes

- **type:** note
- **date:** 2026-11-27T15:23-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Two librarian searches for the real-data reframing. Sources: OpenAlex, arXiv, our Challenge 7 survey; Semantic Scholar and DBLP blocked again. Wrote literature/candidates-2.md. Main findings: (1) closest competitor is RepoMem (commit-history memory for LLM code localization on SWE-bench; +3.8 Acc@1; repos with short history lose 13.1 points Acc@5); agent-memory papers MemGovern, AdaRepair-Mem, SWE-Exp, PatchRecall mostly state no temporal control. (2) ABLoTS replication: future-fix leakage, MAP 0.488 reported vs 0.055 replicated. (3) RCACopilot: about 75% of 653 incidents in a seen root-cause category, 93.8% of recurring ones within 20 days (one private service). (4) Look-alike context hurting LLMs and abstention are established on open-domain QA (Power of Noise, Distracting Effect, Sufficient Context), not on SE issue retrieval. (5) Fix-commit ground truth is noisy: Herbold 2022 tangling, Asad 2026 34.82% mislabeled. Not found: precedent availability rate at filing time; measured age of useful precedents; gain split by precedent exists / none / look-alike; controlled study of past issues misleading an LLM in localization; abstention on no precedent; any of this on log-bearing reports. Proceeding to fetch the 21 fetchable Tier 1 papers (owner said finish the review; chose 'all of them' in round 1). New round-1 notes: Liu_2023_iPACK, Saha_2022 (4-6% repeated incidents by text overlap, 28 of 50 matched in pilot, not time-ordered, no abstain), Ghosh_2024_DiLink (random negatives in a 4-hour window, graph partly built from labels, no downstream use).

**Evidence:** literature/candidates-2.md
