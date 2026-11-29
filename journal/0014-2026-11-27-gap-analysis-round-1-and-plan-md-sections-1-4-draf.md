# 0014 · decision · Gap analysis round 1 and PLAN.md sections 1-4 drafted: 'when does incident memory help or hurt RCA'

- **type:** decision
- **date:** 2026-11-27T01:54-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Wrote literature/lit-matrix.csv (20 rows), literature/gap-analysis.md (6 themes), PLAN.md sections 1-4 and 7. Gap: no study tests when retrieved human-style incident tickets help or hurt RCA with a telemetry query, time-ordered memory without duplicates, hard negatives, prior-only and label-lookup baselines, and fault ground truth. Position: run that controlled study with ARISE as retriever on our two telemetry-to-ticket datasets plus third-party benchmarks, link Hit@k to downstream gain, calibrate the gate, human-check relevance labels. Closest papers: Zhang 2024 (private text, with/without + random), Guan 2026 OM-RAG (public text, leave-one-out), Luo 2025 OpsAgent (public telemetry, self-written memory, random split). Risk of 'not novel': MAYBE. Open risks: P-001 (ASE 2026) unread; null result possible; no public benchmark has ticket text so tickets are generated and retrieval can become label lookup; overlap with our Challenge 7 density result (under review).

**Why:** All three ICSE reviewers gave Novelty=2. The with/without result is published four times; a measurement-only paper is crowded on the RCA side by Fang, Hu, Buljic, Hussain, Muhammad (2026).

**Options rejected:** Measurement paper only (kept as journal fallback); extrinsic system paper without the harm and control arms (too close to Zhang 2024 and OM-RAG).

**Evidence:** literature/gap-analysis.md, literature/lit-matrix.csv, notes/INDEX.md
