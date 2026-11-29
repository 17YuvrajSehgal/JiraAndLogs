# 0031 · decision · Dataset study: file-level precedent is near-universal (92%); exact-symptom look-alikes mostly point elsewhere (21% share a file); engineer links are rare but precise (74%)

- **type:** decision
- **date:** 2026-11-28T20:11-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.6.1

Studied WoL v2 Jira (489,560; 168,494 unique log+low-uncertainty+fixed bugs; 74 projects >=500) and PJD v7 (2,686,282). On the 38,001 C7 reports: earlier fix touching a gold file exists for 92.3% (median 22, latest 14 days old); random earlier issue shares a file 2.5%. Same exception+top frame recurs for 21.9% of traced reports, same first log line 16.2%; such matches share a fixed file 20.8% / 44.9%. Jira links to earlier resolved issues: 10.6% of reports, 74.1% share a fixed file. Jira dev panel has no commit counts, fix links need git. Suggested paper: true precedent / look-alike / none split, help vs harm, ARISE gate that abstains. Full write-up docs/dataset-study-2026-11-28.md.

**Why:** Owner asked to study the datasets before choosing the paper idea. The numbers show file-level precedent cannot define usefulness, and give a measurable harm case.

**Options rejected:** File-level precedent as ground truth (rejected: equals bug-proneness); symptom match as ground truth (rejected: 79% misleading).

**Evidence:** docs/dataset-study-2026-11-28.md; scratch/ds_funnel.json; scratch/ds_precedent.json; scratch/ds_symptom.json
