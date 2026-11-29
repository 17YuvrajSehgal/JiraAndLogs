# 0043 · note · T0.1 benchmark mined: 47,161 reports in 53 repos, 676,021 memory issues; integrity check 0 failures

- **type:** note
- **date:** 2026-11-28T23:21-05:00
- **by:** claude
- **stage:** 3 Execute · task T0.1
- **engine:** 0.6.1

experiments/t0_1 (projects.py, mine.py, memory.py, check_benchmark.py). Reports: 47,161 (19,497 with a stack trace; 17,067 hard = no gold file named in the text). Memory: 49 pools, 676,021 resolved issues, 242,616 with fix files. check_benchmark.py: 0 failures on (a) fix not in snapshot and gold present, (b) no future memory, (c) no self or duplicate, (d) funnel adds up. Bug found and fixed during the run: tracker lookup picked the wrong PJD collection for HIVE and TS. Found in the Challenge 7 code: reports with pred_uncertainty exactly 0 were dropped by '(x or 1) > 0.05' (90 reports over 27 projects, 0.2%); the new miner keeps them. qt-qtquickcontrols2 has 0 reports (repo merged into qtdeclarative, all fixes in two repos).

**Evidence:** experiments/t0_1/RUNLOG.md; experiments/t0_1/check-run1.log; experiments/t0_1/benchmark/datasheet.json
