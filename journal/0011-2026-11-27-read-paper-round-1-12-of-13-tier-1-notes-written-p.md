# 0011 · note · Read-paper round 1: 12 of 13 Tier 1 notes written; public telemetry benchmarks are all injected

- **type:** note
- **date:** 2026-11-27T01:45-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

New notes: Roy_2024_LLMAgentsRCA, Buljic_2026_GraphStructureRCAEval, Pastrana_2026_READBench (pages 50-61 per-dataset tables only partly read), Xu_2025_OpenRCA, Cai_2026_MultiDatasetFailureDiagnosis. Running: Muhammad (Tier 1), Thomas, Ahmed, Lueders (Tier 2). Key facts: (1) No public benchmark read so far has natural production failures with telemetry. RCAEval, Fang et al., AIOps2025, RCA100 are stated as injected; OpenRCA calls its failures real-world but never says natural vs injected and shows signs of injection (reader inference). (2) None has ticket or incident text; none evaluates incident memory. (3) OpenRCA telemetry is CC BY-NC 4.0, RCA100 CC BY-NC-SA 4.0; RCAEval and AIOps2025 dataset licenses not stated in the papers. (4) RCAEval has a prior-only shortcut (5 injected services per system; telemetry-blind ranker Avg@5 0.488 vs 0.137 random) that would contaminate a same-benchmark memory study unless controlled. (5) Roy et al. has no without-retrieval arm; its null on discussions has no test. (6) READ-Bench is telemetry-to-telemetry, same-fault-type relevance, random Hit@10 0.699, no downstream diagnosis. Spot-checks and notes/INDEX.md still not done.

**Why:** R1.3/R2.8 cannot be fully answered with public data; must be scoped honestly.

**Evidence:** notes/*.md
