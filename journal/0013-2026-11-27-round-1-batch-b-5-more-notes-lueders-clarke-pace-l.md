# 0013 · note · Round 1 batch B: 5 more notes (Lueders, Clarke, PACE-LM, OM-RAG, eARCO); OM-RAG is the closest prior design

- **type:** note
- **date:** 2026-11-27T01:52-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Notes written and indexed: Lueders_2022, Clarke_2024, Zhang_2023_PACELM, Guan_2026_OMRAG, Goel_2025_eARCO. notes/INDEX.md has 20 rows. Surprise: OM-RAG (Guan et al.) already uses resolved public GitHub issues as symptom/cause/fix memory with a no-retrieval arm (diagnosis 0.238 -> 0.931 by LLM judge, n=1,172, one system, text only). So 'resolved tickets as memory improve LLM diagnosis on public data' cannot be claimed as new. Its controls are weak: leave-one-out memory with no time order, duplicates and linked issues stay in memory, ground truth and memory written by the same extractor, single run, manual check without agreement. Our own WoL extrinsic run with a time firewall and duplicate-cluster exclusion was null (45.4% vs 47.8% rated >=4; icse-review-results/08). The two setups differ in more than the firewall (our query contained its own answer), so this contrast is a hypothesis to test, not a finding. eARCO: no-retrieval arm on 180K private incidents (1.97 -> 2.51 judge score), no random or hard-negative arm, no inference cost. PACE-LM: confidence = evidence sufficiency + answer support, fitted on validation; template for R2.6. Lueders: Jira links as human-made relevance, ~90% within project, random negatives inflate scores. Clarke: LLM judge vs humans tau 0.89 overall, 0.51 in top 20.

**Why:** Sharpens N.1: novelty must be the conditions (time order, duplicates, hard negatives, telemetry query, ground truth), not the with/without result itself.

**Evidence:** notes/Guan_2026_OMRAG.md, notes/Goel_2025_eARCO.md, icse-review-results/08-extrinsic-rca-eval.md
