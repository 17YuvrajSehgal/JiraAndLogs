# 0032 · idea · Reframe RQs to the engineer's real question: find the precedent earlier than engineers did; flag regressions; stay silent on look-alikes

- **type:** idea
- **date:** 2026-11-28T20:47-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.6.1

Engineers link a report to an earlier resolved issue within 1h in 52% of cases but after >7 days in 19% (p90 36 days), on 3,751 C7 reports with a link-add time. Resolution time is similar with/without link (7.8 vs 7.2 days median), so no time-saving claim. 706 Regression links. Proposed tasks: late-precedent discovery, regression flagging, abstention. Ground truth from links needs no git, so it scales to all projects.

**Why:** Owner asked whether the RQs solve a real problem or a made-up one; file localization is a proxy.

**Evidence:** scratch/ds_linktime.py output; docs/dataset-study-2026-11-28.md
