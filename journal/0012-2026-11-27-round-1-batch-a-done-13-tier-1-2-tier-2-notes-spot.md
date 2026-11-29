# 0012 · note · Round 1 batch A done: 13 Tier 1 + 2 Tier 2 notes, spot-checked, INDEX written

- **type:** note
- **date:** 2026-11-27T01:48-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

All 13 Tier 1 notes exist; plus Thomas_2024 and Ahmed_2025 (Tier 2). Lueders_2022 still being read. Spot-check: 3 numbers per notes file searched in the source text and compared with the pages the notes cite; 45 of 45 found (two needed a manual look: Roy '3000' printed without comma, Luo '71.18' glued to the next cell in extraction). notes/INDEX.md written with 15 rows and a venue-status column. READ-Bench notes are a partial read (pp. 50-61 per-dataset tables). Removed my stray copy of extracted text from .research/local/text (kept in literature/text, gitignored). Surprises: (1) Muhammad et al. 'retrieval' is candidate-component retrieval, not past incidents, so it does not overlap, but its controlled-pool protocol (insert gold so Hit@k=1) is reusable; with incident memory the decomposition needs a second term because the LLM can be right with no relevant incident. (2) Thomas et al.: the LLM judge is stricter than humans (44% vs 33% not-relevant), which matters if hard negatives are LLM-labelled. (3) No Tier 1 paper tests human-style ticket memory vs none with telemetry queries, hard negatives, time-ordered memory and fault ground truth. Not yet read: Tier 2 rest, Tier 3, 7 missing papers (P-001 is the key one).

**Evidence:** notes/INDEX.md; scratchpad spotcheck.py output
