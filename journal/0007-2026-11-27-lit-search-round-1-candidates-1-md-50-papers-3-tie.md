# 0007 · note · Lit search round 1: candidates-1.md (50 papers, 3 tiers)

- **type:** note
- **date:** 2026-11-27T01:28-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Question: what prior work shows about retrieving past incidents for triage/RCA, and which benchmarks and evaluation methods exist. Three librarian searches (incident-retrieval systems + extrinsic eval; public RCA benchmarks + validity studies; human relevance studies + LLM-as-judge). Sources that worked: OpenAlex, arXiv, Crossref, GitHub READMEs. Failed: Semantic Scholar (429), DBLP (blocked). Raw rows: 33 + 36 + 25, merged to 50 in literature/candidates-1.md. Main finding: with/without retrieved-incident ablation exists on private data (Zhang FSE 2024) and weakly on public text (CloudIR-Bench); RCA-benchmark validity critiques exist for fault localization. Not found: telemetry-query + ticket-memory + fault-ground-truth test on public data; when retrieved incidents hurt; Hit@k to downstream gain link; human usefulness study with agreement. Two title-only papers (ASE 2026 'When Does AI Actually Help in Incident Response?', Research Square 'Where Does the Accuracy...') must be read before choosing.

**Why:** Decides PLAN row N.1 (novelty).
