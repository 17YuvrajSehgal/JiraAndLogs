# 0015 · note · 7 missing papers received; P-001 read: partial overlap in title only; reviewer-named systems read

- **type:** note
- **date:** 2026-11-27T11:45-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Owner downloaded P-001..P-007; all valid PDFs with matching titles; recorded with lit got. New notes: Ma_2026_WhenDoesAIHelpIncidentResponse (was Unknown_, ASE 2026), Yu_2025_Triangle, Wang_2024_COMET, Zhang_2024_FLASH, Liu_2026_IntelligentTriage (was Unknown_). Rakha_2017 being read; Nezha queued. P-001 verdict: studies which machine-posted message in a live incident thread a human acts on (private, one company); no RCA correctness, telemetry query, ground truth or study of conditions. It reports retrieval hurting once (TF-IDF in-context examples, MRR .688 -> .433). PLAN.md section 1 and section 4 risk 1 and literature/gap-analysis.md updated: say 'no systematic study of the conditions', not 'nobody reported harm'. R1.5 systems: Triangle, COMET and Intelligent Triage all do TEAM ASSIGNMENT on private Microsoft data, not RCA; in Triangle and COMET past incidents enter only through neighbours' team labels and that step is never ablated; FLASH executes troubleshooting guides and stores lessons about its own failed steps, not past incidents (hindsight gain +6% and +7.5% on two scenarios, about 1-2 incidents). None reports cost or uncertainty. Intelligent Triage asserts whole-incident retrieval is noisy but gives no measurement, and its own ablation shows rules alone (0.54) about equal to COMET (0.53). Spot-check: 3 numbers per new notes file found in source text.

**Why:** P-001 was the main unread risk before G1.

**Evidence:** notes/Ma_2026_WhenDoesAIHelpIncidentResponse.md; notes/INDEX.md
