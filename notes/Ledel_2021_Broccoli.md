# Broccoli: bug localization with a text search engine, plus a "time-aware" benchmark fix

> **File name warning.** The file is named `Ledel_2021_Broccoli`, and the search metadata said "Hirsch and Hofer". That is wrong. The paper itself prints the authors as **Benjamin Ledel and Steffen Herbold, TU Clausthal** (p. 1). Cite it as Ledel & Herbold.

## Citation

- **APA:** Ledel, B., & Herbold, S. (2021). Broccoli: Bug localization with the help of text search engines. Preprint (ACM manuscript template, venue not printed).
- **In-text:** (Ledel & Herbold, 2021)
- **PDF:** `referenced-research-papers/Ledel_2021_Broccoli.pdf`
- **Version:** Preprint. The first page uses the ACM template with a placeholder DOI (`https://doi.org/10.1145/nnnnnnn.nnnnnnn`), no journal name, "Vol. 1, No. 1, Article . Publication date: October 2021", 30 pages (p. 1). No published venue is printed. Page numbers here are the preprint's and will differ from any published version.
- **Cite key:** ledel2021broccoli

```bibtex
@misc{ledel2021broccoli,
  author  = {Ledel, Benjamin and Herbold, Steffen},
  title   = {Broccoli: Bug localization with the help of text search engines},
  year    = {2021},
  note    = {Preprint. arXiv id and published venue: to verify},
  doi     = {}
}
```

## Why it matters for our paper (2–4 lines)

It is a published example where changing only the evaluation setup (which code snapshot is searched) moves the headline metric by about 16% relative, on 38 Apache projects. That supports framing (b), a benchmark-validity study. But be careful: its "time-aware" is about the **code version**, not about which past issues may be used as history. It gives no number on a history time firewall, and its time-aware rules themselves use information from after the bug report. Use in literature and in the motivation for our own stricter firewall (N.1, R3.13).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method (new tool) + empirical benchmark + benchmark-validity finding |
| Data source | Bench4BL (Lee et al., ISSTA 2018) and SmartSHARK (p. 10) |
| Scope (country, system, domain) | Open-source Java projects: Apache, Spring, JBoss, plus 5 "old subjects" (Bench4BL); Apache only (SmartSHARK) (pp. 10-12) |
| Period | Not stated |
| Sample size (N, unit) | 82 projects = 51 Bench4BL + 31 SmartSHARK without overlap (pp. 1, 16, 21). Bench4BL: 9,074 bugs, 695 versions (Table 3, p. 11). SmartSHARK: 38 projects, 5,168 bugs, 291 versions (Table 4, p. 12); 5,190 bugs and 18,690 fixed files in the time-aware experiment (Table 7, p. 17) |
| Main method | Seven component scores + search-engine scores, combined by a random forest regression with 1,000 trees (pp. 6-10, 14) |
| Evaluation (metric, baseline) | MAP and MRR per project; 7 baselines; Bayesian signed rank test via Autorank, ROPE ±0.1·d, decision at posterior ≥ 0.95 (pp. 13-15) |
| Main finding (one line, with number) | Time-aware code matching raises Broccoli's mean MAP from 0.505 to 0.587 and MRR from 0.546 to 0.634 on 38 projects, Cohen's d about 0.56 (Table 8, p. 18). Tested for Broccoli only |

## Section-by-section notes

Note on quotes: the text extraction removed many spaces between words. I put the spaces back in quotes. Wording is otherwise unchanged.

### Abstract (p. 1)

- Question: can a normal text search engine improve bug localization.
- Broccoli is compared with seven existing approaches on 82 open-source projects "in two data sets".
- Second claim: a commonly used benchmark strategy has a flaw. It only looks at the files of a single release. They fix it by "considering the state of the software repository at the time of the bug report".
- Conclusion on the flaw: using single releases "may lead to an underestimation" of performance.

### 1. Introduction (pp. 1-3)

- Bug localization = given a bug report, rank source files by how likely they contain the bug (p. 1).
- Motivation: the replication by Lee et al. (Bench4BL) found all approaches perform about the same on a larger data set, with large variance between projects. Precision and recall of 35-50% "may not be acceptable" (p. 2).
- RQ1: how good are general search engines for bug localization. HT1: search engines improve mean performance. Accepted if Broccoli "significantly outperforms" existing approaches (p. 2).
- How the benchmark problem was found: while replicating Bench4BL, "often the bug locations could not possibly be found". The cause was using only the software state at major revisions. If a file name changed between the major revision and the bug report, the bug cannot be found (p. 2).
- RQ2: how does using major releases affect the evaluation compared with a time-aware approach. HT2: time-aware reduces impossible-to-locate bugs, which gives higher mean performance (pp. 2-3).
- Important: HT2 predicts that scores go **up**. The authors expect a more realistic setup to be an easier one. This is the opposite direction from a history time firewall, which normally makes scores go down.
- They admit some cases stay impossible: bug fixed on another branch with different names, or file renamed between report and fix (p. 3).
- Contributions: (1) the search engine is the most important component; (2) benchmarks that ignore the actual time of the bug report underestimate performance (p. 3).

### 2. Related work (pp. 4-5)

- Table 1 (p. 4) describes the prior approaches: TFIDF-DHbPd (excluded from experiments as consistently worst), BugLocator, BLUiR+, BRTracer+, AmaLgam+, BLIA, Locus, Blizzard.
- Most approaches extend earlier ones. BLUiR+ and BRTracer+ extend BugLocator. AmaLgam+ reuses BugLocator and BLUiR+ parts. BLIA uses BugLocator and BRTracer+ parts. Only Locus and Blizzard are mostly independent (p. 4).
- Six information types (pp. 4-5): similar reports, version history, structure, stack trace, reporter information, bug report comments.
- The printed definition of "similar reports" on p. 4 is odd. It says "using the similarity between the text of a bug report and code files". The real meaning (Section 3.2.5) is similarity to past fixed bug reports.
- Version history is defined as "files that contained bugs in the past often also contain bugs in the future" (p. 5).
- Table 2 (p. 5) maps approaches to components. The tick marks lost their column positions in the extraction. See "To verify".
- Kochhar et al.: biggest risk is overestimating usefulness because some reports already name the buggy file. The authors argue this should not strongly affect benchmarks, and that developers would reject a tool that misses the easy cases (p. 5).
- Mills et al.: an optimal query built from the bug report alone can find the bug, but it needs knowledge of the answer, so it is not a usable baseline (p. 5).

### 3. Broccoli (pp. 6-10)

- Broccoli is described as an extension of AmaLgam+ with a text search engine (p. 6).
- Preprocessing (p. 6): build the AST of all source files; lower case, drop non-alphanumeric characters, remove English stop words and Java keywords, Porter stemming; feed reports, source files and AST entities into search indices.
- "Overall, Broccoli has seven scoring components" (p. 6). Only six subsections follow (3.2.1 to 3.2.6).
- 3.2.1 File size: score = non-empty lines of code (p. 6). Bigger files are more likely buggy.
- 3.2.2 Structure: count how often the file name, class names and method names appear in the report. Three scores (pp. 6, 8).
- 3.2.3 Stack trace: regex for ".java" phrases checked against a file index. Files named directly get 1/rank if in the first 10 frames; imported files and same-package files get 0.1 (p. 8). The printed formula (Eq. 5) is garbled.
- 3.2.4 Version history (p. 8): based on AmaLgam+ and the FixCache idea. Uses commits whose message matches fix/bug/fail/error, or commits in the last k days "before the reporting date of the issue". AmaLgam+ uses k = 15. Broccoli grows k until there are at least 15 commits. So this component is anchored to the report date.
- 3.2.5 Bug report similarity (p. 9): "considers all fixed bug reports that have been closed before the new bug report is submitted". Uses summary, description and comments of past reports. Score for a file = sum of similarity to each past report that fixed the file, divided by the number of files that report fixed (Eq. 7). Two similarity measures: cosine on term frequencies, and reporter identity (1 if same author).
- 3.2.6 Search engine (pp. 9-10): called "the main contribution". Used in two ways. (1) On source files, with three fields (content, path, method names) and three queries. The path score is only computed if the report contains ".java" or "/". (2) On past bug reports, with fields closing date, summary, content. "The closing date field is used to define a condition that excludes all documents for bugs that were not fixed upon the time of the creation of the bug that should be localized" (p. 10).
- So the history firewall (only reports closed before the new one was created) is **built into the method** and is on in every experiment. It is never switched off, so the paper cannot say what it costs.
- 3.3 Scoring (p. 10): a random forest regression combines the scores. Training label is 1 for files changed in the linked fixing commits, 0 otherwise.
- The search engine product is never named in the method section. The introduction mentions Apache Lucene and Elasticsearch only as examples (p. 2).

### 4. Experiments (pp. 10-18)

**4.1 Data (pp. 10-13)**

- "two data sources" prepared "into three data sets" (p. 10). The abstract says two data sets.
- Data set 1, Bench4BL: 51 open-source Java projects from Apache, Spring and JBoss. Source and test files are both included (p. 10). Table 3 total: 80,906 files (max), 695 versions, 9,074 bugs (p. 11).
- Data set 2, SmartSHARK: "a convenience sample of projects from the Apache Software Foundation". All 38 projects with manually validated issue types, so only real bugs, no feature requests (p. 10). Table 4 total: 26,948 files, 291 versions, 5,168 bugs (p. 12).
- Seven projects overlap with Bench4BL. The data for them is not identical because of different collection times and the manual validation (p. 10). So phase 2 uses 38 − 7 = 31 projects, and 51 + 31 = 82.
- For data set 2 they follow Bench4BL and use "the latest release before the bug was reported" as the search space (p. 10). This is the release approach.
- Data set 3: all 38 SmartSHARK projects, including the 7 overlapping ones, used to compare matching strategies (p. 12).
- Why release matching is a problem (p. 12): the release date usually does not match the report date; the bug may refer to an unreleased version; if new behaviour was added after the release, the description may not make sense against the latest release.
- The time-aware matching rules (p. 13):
  1. If the bug report has a "fixed versions" field, run localization on each of the fixed versions.
  2. Otherwise run it against "all prior versions that contain the modified files".
  3. Final score = mean of the per-version scores (Eq. 10).
- The paper never names the issue tracker. "Fixed versions" is a Jira-style field and all 38 projects are Apache, but the word Jira does not appear in the paper.

**4.2 Baselines (p. 13)**

- BugLocator, BLUiR(+), BRTracer+, AmaLgam(+), BLIA, Locus, Blizzard. With Broccoli that makes 8 approaches.
- Implementations come from Bench4BL where possible. Bench4BL only had BLUiR and AmaLgam, so the authors added bug report similarity themselves to make BLUiR+ and AmaLgam+. The papers do not say how to weight these scores, so "we assume equal weighting".
- Blizzard comes from its own replication kit. Original parameters are used for all.

**4.3 Metrics (pp. 13-14)**

- MAP: uses the ranks of all buggy files. MRR: uses the rank of the first buggy file. They are equal when each report has exactly one buggy file (p. 14).

**4.4 Methodology (pp. 14-15)**

- Phase 1: leave-one-project-out on Bench4BL. Train on 50 projects, test on 1.
- Phase 2: train on Bench4BL, test on the 31 non-overlapping SmartSHARK projects. Meant to mimic a vendor model deployed with no local retraining.
- Phase 3: the time-aware variant of the SmartSHARK data, compared with the release-based results.
- Statistics: Autorank package, guidelines of Benavoli et al. Bayesian signed rank test with a uniform prior. Shapiro-Wilk for normality; all results are normal (footnote 6, p. 14). ROPE = ±0.1·d with d = Cohen's d. Decision rule: accept "A larger / equal / B larger" if the posterior probability is ≥ 0.95, otherwise inconclusive (p. 15). Bonferroni correction for Shapiro-Wilk and for the confidence intervals, family-wise 95%.
- The unit of analysis is the project, not the bug report: "the sample size the number of projects" (p. 14).
- Feature importance of the random forest is compared across phases. The text promises: comparing version-matching with time-aware results "allows us to determine if certain features may only be important due to information leakage" (p. 15). This comparison is not shown in the results (see weaknesses).

**4.5.1 Phase 1 results (pp. 15-16)**: see Table 5 below. Broccoli has the best mean MAP and MRR. The difference to Locus is not significant in either metric, although the test gives about 90% probability that Broccoli is larger (p. 15). For MRR the difference to BRTracer+, BugLocator and BLIA is not significant. Effect sizes are small except against Blizzard (p. 16).

**4.5.2 Phase 2 results (pp. 16-17)**: see Table 6. Broccoli has the best mean MAP and is best on 16 of 31 projects. BRTracer+ has the best MRR and is best on 16 projects. The text says Broccoli's MAP difference to the others is significant (p. 16). The conclusion (p. 22) says the leading MAP group is Broccoli, Blizzard and BRTracer+. These two statements do not fully agree.

**4.5.3 Phase 3 results (pp. 17-18)**: see Tables 7, 8 and 13. The time-aware evaluation gives significantly higher numbers for Broccoli, effect size about 0.56 for both metrics.

**4.5.4 Feature importance (p. 18)**: Figure 5 could not be recovered. Text only: the search engine content score is the most relevant feature in both phases. Stack trace and method match are "almost equally important". "All other scores play a relatively minor role." Results are stable across the two data sets.

### 5. Discussion (pp. 18-21)

- 5.1: HT1 accepted because Broccoli was significantly better "in 3 of 4 experiments". The search engine alone, without stack trace detection and the other parts, "would be lower" than the state of the art (p. 18). No number is given for this. The improvement is only significant for MAP; MRR is comparable (p. 19).
- The different results in phase 1 and phase 2 may come from different data collection, or from how projects write bug reports, for example many stack traces or class names (p. 19).
- 5.2 (pp. 19-20): where time-aware wins, the gain is often large. Where release matching wins, the difference is small. HT2 accepted. Major-release results are "a lower bound to the performance of the bug localization approach in an application". Then, in the next sentence, the release strategy is called "a good indicator for the practical performance". Massive refactoring and package renaming "influence the benchmarking dramatically". Runtime of the time-aware strategy is 3 to 4 times higher on SmartSHARK (p. 20).
- 5.3 Recommendations for researchers (p. 20):
  - Fewer features: "the version history component is just an overfitting for a project rather than a bug localization technique that should be used in general."
  - Study which of MAP and MRR matters to developers, with a user study.
  - Extend the time-aware strategy: they could not use all revisions because of computing cost, so some files are still not found. They recommend "to use any revision prior to the bug report date as a potential bug location", and to track file renames or give files stable identifiers.
- 5.4 Recommendations for practitioners (pp. 20-21): no algorithm can be chosen without knowing the project; each depends on available history and report structure. Good bug report quality (stack traces, method names) improves results. Train the scoring part on the project's own data. Select relevant branches first.

### 6. Threats to validity (p. 21)

- Construct: implementations of other approaches; reduced by reusing Bench4BL code and the Blizzard kit. They "only refactored the source code to fit in our benchmark tool".
- Internal: power of the statistical procedure, which would affect "the ranking of the approaches" rather than the general results. Possible wrong links between commits and issues; validated manually for SmartSHARK only. Issue types not validated for Bench4BL.
- External: only open source, only Java. 82 projects is "currently the largest data set in the area of bug localization". The section ends in the middle of a sentence ("The programming language restriction").

### 7. Conclusion (pp. 21-22)

- Three contributions: Broccoli, a benchmark of eight approaches on 82 projects, and time-aware matching validated on 38 projects.
- Phase 1 summary here says Broccoli's higher MRR and MAP are "not significant" (p. 22). Section 4.5.1 says the MAP difference is significant against all approaches except Locus (p. 16). These conflict.
- Time-aware summary: about 23% of fixed files cannot be detected with the common strategy, and 11% of bug reports cannot be predicted at all. Time-aware lowers this to 14% of files and "0.3%" of bug reports. Runtime grows three to four times (p. 22).

### 8. Outlook and future work (pp. 22-23)

- A second, project-specific model on top of the general random forest. Word embeddings trained on code. Query reformulation.
- Finer granularity (code range), which needs manually validated line-level ground truth.
- Other programming languages.
- Benchmarking: "not all modified files of the bug reports are included in one of the source code versions". Future work should use the actual commit history instead of release versions, and improve the runtime. They want to run the time-aware strategy on the Bench4BL data too (p. 23). So the time-aware result exists for one data set only.
- A user study on real usefulness.

### Appendix A. Detailed results (pp. 25-30)

- Table 9 (p. 26): MAP per project, Bench4BL, 51 rows, 8 approaches.
- Table 10 (p. 27): MRR per project, Bench4BL.
- Table 11 (p. 28): MAP per project, SmartSHARK, 31 rows.
- Table 12 (p. 29): MRR per project, SmartSHARK.
- Table 13 (p. 30): Broccoli MAP and MRR per project under multi-version and time-aware matching, 38 rows.
- Tables 9-13 are rotated in the PDF. Most cells were readable, a few rows have page-footer text mixed in.

## Tables and figures explained

**Table 3 (p. 11), Bench4BL.** Total 80,906 files (max), 695 versions, 9,074 bugs. Sizes are very uneven: camel has 1,419 bugs and 14,522 files; wfarq has 1 bug, weaver 2, wfmp 3. Because every project counts as one data point in the statistics, a project with 1 bug weighs the same as camel. The extracted Table 3 shows 49 project rows while the text and Table 9 say 51 (Table 9 also has COMPRESS and DATAREST).

**Table 4 (p. 12), SmartSHARK.** 38 Apache projects, 26,948 files, 291 versions, 5,168 bugs. Bugs per project range from 6 (commons-digester) to 376 (nutch). Seven rows show "-" for file count (commons-codec, -collections, -compress, -configuration, -io, -lang, -math). These are probably the seven overlapping projects, but the italics that mark overlap were lost in extraction.

**Table 5 (p. 15), phase 1, Bench4BL, 51 projects.** Mean MAP: Broccoli 0.459, Locus 0.426, AmaLgam+ 0.424, BLUiR+ 0.417, BRTracer+ 0.412, BugLocator 0.399, BLIA 0.394, Blizzard 0.259. Mean MRR: Broccoli 0.523, BRTracer+ 0.505, BLIA 0.492, Locus 0.490, BugLocator 0.486, AmaLgam+ 0.482, BLUiR+ 0.476, Blizzard 0.256. Meaning: six of the seven baselines sit within 0.03 MAP of each other, and Broccoli is 0.03 above the best baseline. Effect sizes against Broccoli are small (d = 0.19 to 0.37 for MAP) except Blizzard (1.35). The ± values (about 0.09 to 0.11) are wider than the gaps between approaches. Broccoli is best on 23 projects for MAP and 20 for MRR.

**Table 6 (p. 16), phase 2, SmartSHARK, 31 projects.** Mean MAP: Broccoli 0.474, Blizzard 0.444, BRTracer+ 0.442, BLIA 0.418, BLUiR+ 0.402, BugLocator 0.388, Locus 0.261, AmaLgam+ 0.097. Mean MRR: BRTracer+ 0.542, Broccoli 0.517, BLIA 0.513, BugLocator 0.505, Blizzard 0.418, BLUiR+ 0.390, Locus 0.337, AmaLgam+ 0.164. Meaning: the ranking of approaches changes a lot between the two data sets. AmaLgam+ falls from 0.424 to 0.097 MAP (third to last). Locus falls from 0.426 to 0.261 (second to seventh). Blizzard rises from 0.259 to 0.444 (last to second). The authors do not explain the AmaLgam+ and Locus collapse. Both rely heavily on project history (AmaLgam+ on version history and similar reports, Locus on past change hunks).

**Table 7 (p. 17), impossible cases.** Out of 18,690 fixed files and 5,190 bug reports: release approach cannot reach 4,160 files (22.6%) and 562 bugs (10.8%). Time-aware cannot reach 2,556 files (13.7%) and 130 bugs (printed as 0.3%). Meaning: under the standard Bench4BL setup, about one bug in nine has a ceiling of zero. No method can score on it. This is a metric ceiling below 1.0 that the standard benchmark does not report. Arithmetic problems in this table are listed under weaknesses.

**Table 8 (p. 18), Broccoli only, 38 projects.** Time-aware: MAP 0.587 ± 0.067, MRR 0.634 ± 0.074. Release approach: MAP 0.505 ± 0.080, MRR 0.546 ± 0.089. Effect size d = 0.559 (MAP) and 0.569 (MRR). Meaning: +0.082 MAP and +0.088 MRR in absolute terms, about +16% relative for both. In Cohen's terms this is a medium effect. It is more than twice the 0.03 MAP gap between Broccoli and the best baseline in Table 5. So the choice of evaluation setup matters more than the choice between the top methods. "Best" counts are 33 vs 8 for MAP and 35 vs 6 for MRR; they sum to 41 because 3 projects tie.

**Table 13 (p. 30), per project.** The mean gain hides a very uneven picture (my arithmetic from the table):
- 13 of 38 projects gain more than 0.10 MAP. Largest: commons-collections 0.269 to 0.771 (+0.50), commons-vfs 0.374 to 0.651, wss4j 0.268 to 0.541, commons-jcs 0.347 to 0.616, commons-dbcp 0.399 to 0.644, commons-math 0.451 to 0.669, jspwiki 0.122 to 0.305.
- 3 projects are identical (commons-bcel, commons-beanutils, commons-digester).
- 5 projects are slightly lower under time-aware for MAP: cayenne, commons-io, commons-scxml, commons-validator, lens. The largest drop is commons-validator, 0.738 to 0.727. For MRR, 3 are lower (commons-io, commons-scxml, commons-validator).
- Meaning: the effect is driven by a group of projects where release matching badly breaks, most likely after package renames or big refactorings. For about half the projects the two setups agree within 0.02.

**Tables 9-12 (pp. 26-29).** Per-project scores for all 8 approaches. Standard deviations across projects are 0.10 to 0.20 on Bench4BL and 0.06 to 0.16 on SmartSHARK. Some single projects are extreme, for example DATAGRAPH: baselines 0.04 to 0.07 MAP, Broccoli 0.566 (Table 9).

**Figures.** Figure 1 (p. 7, design diagram), Figures 2 and 3 (pp. 16-17, violin plots), Figure 4 (p. 18, scatterplot release vs time-aware per project), Figure 5 (p. 19, feature importance in phases 1 and 2): content not recoverable from the text. Only captions were read.

## Key findings to cite (with page numbers)

- With release-based matching, 4,160 of 18,690 fixed files (22.6%) and 562 of 5,190 bugs (10.8%) cannot be located by any method, because the files did not exist in the release snapshot (p. 17, Table 7).
- Time-aware matching lowers unreachable files to 2,556 (13.7%) and fully unreachable bugs to 130 (p. 17, Table 7).
- Broccoli on 38 SmartSHARK projects: MAP 0.505 (release) vs 0.587 (time-aware); MRR 0.546 vs 0.634; Cohen's d 0.559 and 0.569; reported as significant by the Bayesian signed rank test (p. 18, Table 8).
- The release approach is described as a lower bound on performance (p. 20).
- Time-aware evaluation costs 3 to 4 times the runtime (pp. 20, 22).
- Bench4BL, 51 projects: Broccoli MAP 0.459 vs best baseline Locus 0.426; difference to Locus not significant (pp. 15-16, Table 5).
- SmartSHARK, 31 projects: Broccoli MAP 0.474, best on 16 of 31; BRTracer+ has the best MRR at 0.542 vs Broccoli 0.517 (p. 16, Table 6).
- AmaLgam+ drops from 0.424 MAP on Bench4BL to 0.097 on SmartSHARK; Locus from 0.426 to 0.261 (pp. 15-16, Tables 5 and 6).
- The search engine content score is the most important random forest feature in both phases (p. 18).
- The authors call the version history component "just an overfitting for a project" (p. 20).
- Past bug reports are only used if closed before the new report was submitted (pp. 9, 10).

## Quotable sentences

> "As part of our analysis we also exposed a flaw in a commonly used benchmark strategy, i.e., that files of a single release are considered." (p. 1)

> "Thus, the benchmark is not aware of the state of the software at the time of reporting, to which we refer in the following as time-aware approach." (p. 2)

> "The bug report similarity considers all fixed bug reports that have been closed before the new bug report is submitted." (p. 9)

> "The results indicate that the usage of major releases is a lower bound to the performance of the bug localization approach in an application." (p. 20)

> "Figure 5 shows that the version history component is just an overfitting for a project rather than a bug localization technique that should be used in general." (p. 20)

> "However, to use a more realistic approach for benchmarking, we recommend to use any revision prior to the bug report date as a potential bug location." (p. 20)

## Methodology weaknesses and things glossed over

- **The time-aware comparison was run for Broccoli only.** Table 8 and Table 13 have no baseline columns. So the paper gives no per-approach difference and cannot say whether the ranking of the 8 approaches changes under time-aware evaluation. The general claim that benchmarks "underestimate the performance of bug localization approaches" (p. 3) rests on one approach.
- **The time-aware rules use information from the future.** Rule 1 searches the "fixed versions" of the report. That field is only known after the bug is fixed. Rule 2 picks prior versions "that contain the modified files", which uses the ground truth answer to choose the search space (p. 13). This does not match the abstract's wording, "the state of the software repository at the time of the bug report". So "time-aware" here is closer to an oracle choice of version than to a strict time firewall. The gain may partly be an artifact of this choice.
- **Scores are averaged over several versions** (Eq. 10, p. 13). The release approach uses one snapshot. So the two setups differ in two ways at once: which versions, and how many. The paper does not separate them.
- **No ablation of the history firewall.** Similar-report retrieval is always restricted to reports closed before the new report (pp. 9-10). The paper never shows what happens without the restriction. It has no number on how a history firewall changes results.
- **History components are not analysed under time-aware.** The promised feature-importance comparison between release and time-aware (p. 15) is missing. Figure 5 only shows phases 1 and 2 (p. 19). The overfitting claim about version history (p. 20) rests on a figure, with no number in the text.
- **Training/test overlap in phase 3.** Phase 3 uses all 38 SmartSHARK projects, including the 7 that are also in Bench4BL (p. 12). The paper does not say which model was used in phase 3. If it is the Bench4BL-trained model from phase 2, those 7 projects were seen in training. Release-approach MAP is 0.474 on 31 projects (Table 6) and 0.505 on 38 (Table 8).
- **Arithmetic errors around Table 7 (p. 17).** (a) 130 of 5,190 bugs is 2.5%, not 0.3%; the 0.3% is repeated in the conclusion (p. 22). (b) The text says "about 61% of the undetectable files can now be found", but 4,160 to 2,556 is a 38.6% reduction; 61% is the share that stays undetectable. (c) "14.830 files are detectable" plus 4,160 does not equal 18,690. (d) 4,160 of 18,690 is 22.3%, printed as 22.6%. (e) Table 4 gives 5,168 bugs, Table 7 gives 5,190.
- **Text contradicts its own table.** "there are no cases where the performance is overestimated by the release approach" (p. 17). Table 13 has 5 projects with lower time-aware MAP, and p. 19 itself discusses cases where the release approach wins.
- **Confidence intervals in Table 6 look wrong for MAP.** Broccoli MAP is 0.474 ± 0.253 with a standard deviation of 0.128 over 31 projects (Tables 6 and 11). The MRR interval in the same table is ± 0.116. An interval twice the standard deviation is not plausible.
- **Conclusion and results disagree on significance.** Phase 1: "significantly higher MAP" for all but Locus (p. 16) versus "the indicated difference is not significant" (p. 22). Phase 2: significant against all others (p. 16) versus a leading group with Blizzard and BRTracer+ (p. 22).
- **Baselines were modified.** BLUiR+ and AmaLgam+ similarity parts were added by the authors with assumed equal weights (p. 13). AmaLgam+ then scores 0.097 MAP on SmartSHARK with no explanation. This could be an implementation or data problem and it weakens the baseline comparison.
- **Unequal treatment.** Broccoli's combiner is trained on other projects' data. Baselines use fixed original parameters (p. 13). Some of Broccoli's gain may come from the learned combiner, not from the search engine. There is no ablation with the search engine removed, although p. 18 makes a claim about search engine alone versus state of the art.
- **Project-level statistics.** Each project is one sample, so a project with 1 bug equals one with 1,419 (Table 3). No bug-weighted results.
- **Search engine not specified.** Product, version and settings are not given in the paper text. Only the replication kit link (p. 10).
- **Feature importance is described three ways:** "how often each feature is used" (p. 15), "feature permutation importance" (p. 18), "feature frequency" (Figure 5 caption, p. 19). These are different measures.
- **Draft quality.** Section 6.3 ends mid-sentence (p. 21). "Seven scoring components" but six listed (p. 6). "two data sets" vs "three data sets" (pp. 1, 10). "Brocolli" spelling varies.
- **No time period, no project selection dates, no single-run variance.** Random forest seed is not mentioned.

## Open questions the paper leaves

- Does time-aware evaluation change the ranking of approaches, or only shift all of them up? Not tested. Our study could report per-method differences under both setups.
- How much do history components (similar reports, version history) lose or gain when history is cut strictly at the report time versus not cut at all? Not tested here. This is the core of our planned incident-memory firewall study.
- How much of the +0.082 MAP is real and how much comes from using the fixed-versions field and ground-truth files to pick versions? A strict version of the setup (commit at report time, nothing later) would answer it. The authors recommend this themselves (p. 20) but did not run it.
- Does the result hold on Bench4BL? Listed as future work (p. 23).
- Why do AmaLgam+ and Locus collapse on SmartSHARK? No analysis.
- For how many bugs is the answer unreachable even in the best setup? 130 bugs and 2,556 files remain (p. 17). Reasons (branches, renames) are named (p. 3) but not counted.
- Does a higher MAP mean anything to developers? The authors ask for a user study (pp. 20, 23).

## How we can use it

- **Related-work sentence (draft):** Evaluation setup alone can move retrieval results by more than the gap between competing methods: Ledel and Herbold (2021) report that matching bug reports to a single prior release makes 10.8% of bugs impossible to locate, and that a time-aware choice of code version raises MAP from 0.505 to 0.587 on 38 Apache projects. Their study changes only the code snapshot, for one method, and does not test how a time cut on the history of past reports affects results.
- **Method to borrow:**
  - Report the share of queries whose answer is unreachable under each setup (Table 7 style). For us: the share of new incidents with no valid earlier resolved ticket inside the firewall. This gives the metric ceiling.
  - Per-project paired comparison with an effect size and a Bayesian signed rank test with ROPE (Autorank), plus a per-project scatterplot (Figure 4 style).
  - Per-project table of both setups (Table 13 style), because the mean hides that a few projects carry the effect.
  - The closing-date filter on the retrieval index (p. 10) is the same rule as our firewall: only items closed before the new report was created.
- **Compare with our results:** Their direction is up (more realistic means easier, because more answers become reachable). A history firewall should go down (less usable memory). We should state this difference clearly so reviewers do not read the two as the same finding. Their effect size (d about 0.56, +16% relative) is a reference point for how large a setup effect can be.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (shows the gap: no one has measured the history firewall across methods, and this paper's "time-aware" still leaks future fields). R3.13 (they publish a replication kit and per-project tables; also a warning example, since the arithmetic slips show why every number must be checked against the tables).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about source-file retrieval from bug reports. Two weak links only: stack traces inside reports are one of the three most useful features (p. 18), which is in line with using runtime artifacts as retrieval evidence; and the lesson that an evaluation must use the system state at the time of the report applies to any trace or log benchmark built from history.

## To verify

- Author mismatch: the task metadata said "Hirsch and Hofer". The paper prints Benjamin Ledel and Steffen Herbold (p. 1). Check that the PDF in `referenced-research-papers/` is the intended paper, and consider renaming the file.
- arXiv id 2109.11902 comes from the search metadata only. It is not printed in the paper text. Check it.
- Published venue, volume, pages, DOI: not printed (placeholder DOI on p. 1). Check whether a journal version exists and whether its numbers differ.
- Table 2 (p. 5): tick positions were lost in extraction. Do not cite which approach uses which component from these notes; check the PDF.
- Table 3 (p. 11): only 49 project rows were extracted; text says 51. Check the two missing rows (likely COMPRESS and DATAREST) and whether the totals include them.
- Tables 3 and 4: italic marking of the 7 overlapping projects was lost. My reading that the 7 rows with "-" in Table 4 are the overlap is a guess.
- Tables 5, 6, 8: bold face (significance marker) was lost. Significance statements in these notes come from the running text only.
- Table 7: check in the PDF whether "0.3%" and "22.6%" are really printed that way (they do not match the counts).
- Figures 1-5: content not recoverable. In particular Figure 5 (feature importance) is the only evidence for the "version history is overfitting" claim, and Figure 4 for the per-project pattern.
- Equation 5 (stack trace score, p. 8) is garbled in the text.
- Tables 9-13: a few rows have footer text mixed in (for example HBASE in Table 9, archiva and commons-lang in Table 13). The values I quote from Table 13 were readable, but check commons-lang (0.702518 to 0.769651 MAP) and archiva (0.370623 to 0.413654 MAP) against the PDF before citing.
- Which trained model was used in phase 3 (and whether the 7 overlapping projects were in its training data): not stated in the paper; check the replication kit at https://github.com/benjaminLedel/broccoli_replicationkit (p. 10).
- Which search engine was used: not stated in the text read; check the replication kit.
