# T0.1 run log

| date | command | code version | seed | where | result | note |
|---|---|---|---|---|---|---|
| 2026-11-28 | `python experiments/t0_1/mine.py --project kafka` | uncommitted (branch revision/have-we-seen-this-before after ad3694c) | none (deterministic) | laptop | 683 reports; pool 8,682 resolved issues (5,002 with fix commits, 4,078 with gold) | pilot; same report count as Challenge 7 kafka (683) |
| 2026-11-28 | `python experiments/t0_1/check_benchmark.py --project kafka` | same | - | laptop | 683 reports, 0 failures | checks (a)-(d) |
| 2026-11-28 | `python experiments/t0_1/mine.py --project all` | same | none | laptop | running, log `experiments/t0_1/mine-run1.log` | full run |
| 2026-11-28 | (same, finished 23:03) | uncommitted | none | laptop | 54 configs, 47,161 reports, 31 min | bug: hive and trafficserver pools read from the wrong PJD collection (238 and 0 rows) |
| 2026-11-28 (23:06) | fix `find_collection` (configured tracker, verified by count); `mine.py --project hive trafficserver --force` | uncommitted | none | laptop | hive pool 18,516; trafficserver pool 4,413; reports unchanged (4,732; 431) | log `mine-run2.log`; all 49 pools pass the tracker check |
| 2026-11-28 | `python experiments/t0_1/check_benchmark.py` | uncommitted | - | laptop | finished: 0 failures, log `check-run1.log` | full check (a)-(d) |
| 2026-11-28 | (check finished) | uncommitted | - | laptop | 54 configs, 47,161 reports, 0 failures | done-when met. 27 C7 projects: 38,091 vs 38,001; the +90 are reports with pred_uncertainty exactly 0, which the C7 code dropped (`or 1` treats 0 as missing); qt -3 from the several-repos rule |
| 2026-11-29 | critic review (T0.1) | - | - | - | 2 blocking-class gaps (checks (b),(c) could not fail), memory-definition and linkage-rule issues | see journal; all runs above are SUPERSEDED by run 3 |
| 2026-11-29 | pilot `mine.py --project kafka hive --force` + check | uncommitted (pre-311faa5) | none | laptop | new cross-check found reused keys across trackers (MongoDB KAFKA-145, Red Hat HIVE-1372); after host guard: kafka 677, hive 4,377, 0 failures | NaN uncertainty excluded (hive 469 reports) |
| 2026-11-29 | `mine.py --project all` (fresh datasheet) then `check_benchmark.py` | 311faa5 | none | laptop | running, logs `mine-run3.log`, `check-run2.log` | run 3: the version T0.1 is judged on |
| 2026-11-29 | run 3 resumed by the owner in the foreground (`mine.py --project all && check_benchmark.py`), after the background run was stopped for low memory at 23:41 | 311faa5 | none | laptop | 54 configs, 49 pools, **45,955 reports, 0 failures**; memory 676,021 resolved issues (348,530 with fix commits, 242,773 with gold) | loader drops: 2,184 NaN uncertainty, 68 other-tracker keys; 131 reports have a fix commit older than the report; 817 commits trimmed by the 180-day span rule. Projects below 45% linkage (Q-017): Qt modules, qtcreator, axis2, fabric = 1,589 reports |
