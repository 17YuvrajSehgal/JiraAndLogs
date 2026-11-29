# 0022 · note · Round-2 reads nearly done: 56 notes; spot-check of 30 newest notes passed; time-admissibility evidence is thin

- **type:** note
- **date:** 2026-11-27T15:40-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

New notes: Ledel_2021_Broccoli (renamed from Hirsch_; authors as printed), Rao_2026, Patil_2025_GitBugs, Huang_2026_IssueCommitLinking, Weng_2026, Izadi_2022, Yadav_2026, He_2026_LLMJudgeSESurvey. Landauer still being read. Spot-check: 90 numbers across the 30 newest notes; 89 found in both source text and notes; the one exception (Asad 55,522) is the reader's own sum of the paper's Table IV (3,479+22,747+10,019+131+19,146) and is labelled as such in the notes. Corrections to my earlier summaries after full reads: (1) Asad 2026 is about not-a-bug issues, not wrong fix files; (2) ABLoTS leak is in BugCache, and the 0.488->0.055 drop is not attributable to the leak alone; (3) Broccoli 'time-aware' is about the code version searched, uses post-report information, and never measures the history firewall; (4) Izadi is training-split leakage, no inference memory, no tests; (5) Rao is training transfer, not memory; (6) Weng's harm is largely forced by the prompt and not below the no-retrieval arm. Net: the claim 'time-ordered evaluation matters for issue memory' is measured once in prior work (ABLoTS replication, similar-report MAP 0.145 vs 0.115). Deferred pending the owner's direction decision: 8 round-1 background papers (OpenRCA 2.0, Cloud-OpsBench, ITBench, LEMMA-RCA, Nezha, Eadro, Wu and Keogh, Kim et al.). Unreadable PDFs: Amiraz 2025, Faggioli 2023. Missing: P-008..P-011. To fetch: Tu et al. FSE 2018 'Be careful of when'.

**Evidence:** notes/INDEX.md; scratchpad spotcheck3.py output
