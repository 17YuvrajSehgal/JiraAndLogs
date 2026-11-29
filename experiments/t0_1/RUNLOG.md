# T0.1 run log

| date | command | code version | seed | where | result | note |
|---|---|---|---|---|---|---|
| 2026-11-28 | `python experiments/t0_1/mine.py --project kafka` | uncommitted (branch revision/have-we-seen-this-before after ad3694c) | none (deterministic) | laptop | 683 reports; pool 8,682 resolved issues (5,002 with fix commits, 4,078 with gold) | pilot; same report count as Challenge 7 kafka (683) |
| 2026-11-28 | `python experiments/t0_1/check_benchmark.py --project kafka` | same | - | laptop | 683 reports, 0 failures | checks (a)-(d) |
| 2026-11-28 | `python experiments/t0_1/mine.py --project all` | same | none | laptop | running, log `experiments/t0_1/mine-run1.log` | full run |
| 2026-11-28 | (same, finished 23:03) | uncommitted | none | laptop | 54 configs, 47,161 reports, 31 min | bug: hive and trafficserver pools read from the wrong PJD collection (238 and 0 rows) |
| 2026-11-29 | fix `find_collection` (configured tracker, verified by count); `mine.py --project hive trafficserver --force` | uncommitted | none | laptop | hive pool 18,516; trafficserver pool 4,413; reports unchanged (4,732; 431) | log `mine-run2.log`; all 49 pools pass the tracker check |
| 2026-11-29 | `python experiments/t0_1/check_benchmark.py` | uncommitted | - | laptop | running, log `check-run1.log` | full check (a)-(d) |
| 2026-11-29 | (check finished) | uncommitted | - | laptop | 54 configs, 47,161 reports, 0 failures | done-when met. 27 C7 projects: 38,091 vs 38,001; the +90 are reports with pred_uncertainty exactly 0, which the C7 code dropped (`or 1` treats 0 as missing); qt -3 from the several-repos rule |
