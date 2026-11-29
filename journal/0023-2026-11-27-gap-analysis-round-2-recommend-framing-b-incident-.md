# 0023 · decision · Gap analysis round 2: recommend Framing B (incident memory on real issue trackers); owner decision pending

- **type:** decision
- **date:** 2026-11-27T15:43-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Appended a round-2 section to literature/gap-analysis.md and 37 rows to literature/lit-matrix.csv (57 papers, 10 themes). notes/INDEX.md lists 57 notes. Framing A (G1 draft, controlled telemetry): every public telemetry benchmark is fault injection, no ticket text, simple LLM setups already 65-77%, ESRO already combined alerts with past outage reports. Framing B (real issue trackers, Challenge 7 data): five questions open in all 57 papers - precedent availability at filing time, age of useful precedents, effect split by precedent/none/look-alike, abstention, human check. Closest papers: RepoMem (system, no measurement), ABLoTS replication (one time-rule number), RCACopilot (recurrence on one private service, undefined). Risk of 'not novel': maybe, leaning to not done; mechanism is old (BugLocator, PatchRecall), INQUEST overlap, wording must be 'bug reports with logs from 27 open-source Jira projects'. Five feasibility counts listed and NOT run. PLAN.md not changed: owner asked to finish the review before deciding. G1 request on the old draft is still pending and should not be approved as is.

**Why:** Owner asked for RQs useful in the real world and to use the newer data; the review shows Framing A cannot answer R1.3 and has little headroom.

**Options rejected:** Framing A alone; Framing B with A as a small controlled complement; measurement paper for a journal.

**Evidence:** literature/gap-analysis.md; literature/lit-matrix.csv; notes/INDEX.md
