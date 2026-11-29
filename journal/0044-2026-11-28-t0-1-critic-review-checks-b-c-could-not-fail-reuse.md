# 0044 · lesson · T0.1 critic review: checks (b),(c) could not fail; reused Jira keys across trackers, NaN uncertainty and final-resolution memory fixed; full re-mine (run 3) started

- **type:** lesson
- **date:** 2026-11-28T23:40-05:00
- **by:** claude
- **stage:** 3 Execute · task T0.1
- **engine:** 0.6.1

Critic found: checks (b),(c) re-applied visible_memory's own rule; memory used final resolutiondate (reopened regressions vanish); one late fix commit hid the whole issue; memory gold had no 50-file cap; linkage >=45% rule applied only to new projects (Q-017); shared Qt history dropped qtquickcontrols2. Fixes (commit 311faa5): independent checks (report key in own pool with same created_ts; pool size equals independent PJD count; all configs present; boundary self-test in memory.py). The new cross-check immediately found that trackers reuse keys in WoL (MongoDB KAFKA-145 vs Apache KAFKA-145, Red Hat HIVE-1372 vs Apache) -> host guard on report self URL (kafka -14, hive -30). NaN pred_uncertainty was kept because 'nan > 0.05' is False (hive 469; same in the Challenge 7 miner) -> excluded. Memory: first resolution from changelog, fix files per commit attached only if before filing, same gold cap. Shared repo history dedup by SHA. Runs 1-2 superseded; run 3 is the judged version. Notes for later tasks: RQ2 queries use summary+description+log only (fields are final-state); Duplicate-type links fall inside the hidden duplicate cluster, count separately in T2.1; check Cloners links in T0.2.

**Why:** A check that cannot fail gives false confidence; the reused-key bug would have matched other companies' issues to Apache commits.

**Options rejected:** Keep the 'first doc wins' loader (rejected: arbitrary tracker); keep final resolutiondate (rejected: removes RQ3 precedents).

**Evidence:** experiments/t0_1/RUNLOG.md; scratch/t01_keycheck*.py; experiments/t0_1/mine-run3.log (running); git 311faa5
