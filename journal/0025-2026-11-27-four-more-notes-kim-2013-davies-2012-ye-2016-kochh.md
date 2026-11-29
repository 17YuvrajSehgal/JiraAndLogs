# 0025 · note · Four more notes (Kim 2013, Davies 2012, Ye 2016, Kochhar 2014): a frequency prior is the key control

- **type:** note
- **date:** 2026-11-27T16:00-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.3.0

Notes written, indexed (61 notes) and added to the matrix (61 rows). Kim 2013: abstention in bug localization exists, decided from the report alone, scored on answered reports only, one operating point; 49% coverage x 70% accuracy is about 34% of all reports vs 44% for the plain model (reader's arithmetic). Davies 2012: a text-free 'method had a bug before' control matches or beats the similar-report method (75 vs 57 top-10 hits of 372); rank test not significant in any project. Ye 2016: history features all derive from one set of earlier fixed reports; no per-feature ablation numbers in the text (they are in figures not seen); frequency-only baseline is weak on Eclipse at file level (Acc@10 17.2%), so the frequency-prior question depends on granularity and project; no analysis of which reports benefit. Kochhar 2014: independent support for the easy/hard split (45.84% of reports name no fixed file; 2.5-3x accuracy gap); 28.11% of changed files lack the bug with small effect. Consequence for any redraft: the study needs a frequency-prior arm as a main comparison, plus every baseline scored on the same reports. Fixed the R2.6 line in the Kim notes after checking PLAN.md. Not spot-checked yet: these four notes.

**Evidence:** notes/INDEX.md; literature/lit-matrix.csv
