# ABLoTS replication: a wrong cut-off date leaked fix commits into bug localization

## Citation

- **APA:** Niu, F., Zhang, E., Mayr-Dorn, C., Assunção, W. K. G., Huang, L., Ge, J., Luo, B., & Egyed, A. ({year: to verify}). An extensive replication study of the ABLoTS approach for bug localization. {venue, volume, issue, article number, DOI: to verify, see "To verify"}.
- **In-text:** (Niu et al., {year to verify; search hint says 2024})
- **PDF:** `referenced-research-papers/Niu_2024_ABLoTSReplication.pdf`
- **Version:** Preprint copy (arXiv, id 2605.11790 according to the task hint). The text itself names no journal, year, volume or DOI. Page numbers below are the pages of this 40-page copy and will differ from the journal version.
- **Cite key:** niu2024ablots

```bibtex
@article{niu2024ablots,
  author  = {Niu, Feifei and Zhang, Enshuo and Mayr-Dorn, Christoph and Assun{\c{c}}{\~a}o, Wesley K. G. and Huang, Liguo and Ge, Jidong and Luo, Bin and Egyed, Alexander},
  title   = {An Extensive Replication Study of the {ABLoTS} Approach for Bug Localization},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Authors and title are taken from p. 1. All other fields are empty on purpose (see "To verify").

## Why it matters for our paper (2–4 lines)

This is a clean, published example of a time-leak in a "history helps localization" system. A component used the bug's fixed date as cut-off, so the fix commits themselves were in the input. Once fixed, reported MAP 0.488 became 0.055 (same composer) or 0.298 (simple fixed weights). It supports framing (b) (benchmark validity) and gives us concrete rules for a time-ordered "incident memory" study on issue trackers. It also shows what was NOT measured: nobody isolated how much the similar-report component adds, when it hurts, or how old useful history is.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical replication study (external, independent) (p. 4, p. 8) |
| Data source | Original-Java: replication package of Rath et al., issues from Jira, code from GitHub (p. 7, p. 8). Extended-Java: SEOSS 33 dataset. Extended-Python: BuGL dataset (p. 8) |
| Scope (country, system, domain) | Open-source Java and Python projects; file-level bug localization from bug reports |
| Period | Not stated. One example bug is from January 2014 (p. 19) |
| Sample size (N, unit) | 11 Java projects with 8,494 bug reports (original); 16 Java projects with 25,893 bug reports (extended); 12 Python projects with 1,289 bug reports (pp. 1-2, p. 9). 39 projects in total (p. 24). Test set = last 20% of bug reports per project by resolved date (p. 10) |
| Main method | Re-implement TraceScore (similar-report component), BugCache (version history), reuse BLUiR (code structure), and 10 score composers; compare with reported numbers |
| Evaluation (metric, baseline) | MAP, MRR, Top 1/5/10. Baseline = numbers reported by Rath et al.; SimiScore as baseline for TraceScore improvement (p. 17) |
| Main finding (one line, with number) | ABLoTS reported MAP 0.488 (p. 8); with a correct BugCache cut-off the same decision-tree composer gives MAP 0.055 (p. 20) and a fixed-weight composer gives MAP 0.298 (p. 21) |

## Section-by-section notes

### Abstract (pp. 1-2)

- ABLoTS is an information-retrieval bug localization approach. Its core is TraceScore, which uses earlier issue reports (bugs and feature requests) and trace links between issues.
- Replication on the original dataset plus two extended datasets.
- TraceScore gives "comparable or even better results" on the extended datasets (p. 2).
- ABLoTS as a whole cannot be reproduced. Cause given: "an overlooked side effect of incorrectly choosing a cut-off date that led to test data leaking into training data" (p. 2).
- Composer study: Logistic Regression, fixed weight and CombSUM do best; decision tree and random forest do badly (p. 2).

### 1 Introduction (pp. 2-4)

- IRBL = rank source files by similarity to the bug report. There is a word gap between reports and code, so newer systems mix several signals: code structure, similar bug reports, version history, stack traces (pp. 2-3).
- ABLoTS (Rath et al., ref [23], MSR 2018 per reference list p. 34) reuses the structure of AmaLgam, swaps the similar-report part for TraceScore, and uses a decision tree (DT) instead of fixed weights (p. 3).
- No earlier replication of ABLoTS existed (p. 3).
- This paper extends the authors' own MSR 2023 paper (ref [30], p. 34). New here: the Python dataset and the composer comparison (pp. 3-4).
- The earlier finding is restated: ABLoTS reused a subcomponent from AmaLgam "that incorrectly sets a cut-off date, which leads to test data leaking into training data" (p. 3).
- Contributions (p. 4): TraceScore is replicable and generalizable; ABLoTS replication fails; advice on cut-off dates; "AmaLgam's implementation of BugCache may not be as useful as expected, since they adopted a wrong cut-off date"; a replication package at https://github.com/feifeiniu-se/Replication2.

### 2 Replicated Study (pp. 4-8)

**2.1 ABLoTS approach (pp. 5-6).** Four parts:

- Version History = BugCache. It finds bug-fixing commits (commit message contains "fix" or "bug") made within k days before the new bug report b*, and gives each file a score that is higher when the commit is more recent (Eq. 1). k = 15 days (p. 5).
- Similar Reports = TraceScore (below).
- Code Structure = BLUiR, similarity between report text and code elements (p. 6).
- Composer = Weka J48 decision tree trained on the three scores, with "file changed in the fix or not" as label. Per project, train on the first 80% of resolved bug reports and test on the last 20% (p. 6).

**2.2 TraceScore (p. 6).** This is the "incident memory" part, so in detail:

- Input: previously resolved issue reports, both bug reports and feature requests.
- Step 1, selection by time: keep issues fixed within "one year before b* was filed" up to "the date when b* was filed" (p. 6). Selection by size: keep bug reports that changed at most 10 Java files and feature requests that changed at most 20 Java files (p. 6).
- Steps 2-3: preprocess text, build a document-term matrix, cosine similarity between b* and each kept issue.
- Step 4: a trace graph. b* is the root. Each earlier issue is linked with weight = text similarity. If an explicit trace link exists between b* and the issue, the weight is set to 1 (p. 6).
- Step 5: each file gets a score that sums over the earlier issues whose fix touched it. Eq. 2 is garbled in the text extraction; it appears to be the squared similarity divided by the number of files in that fix. Exact form: to verify.
- Step 6: rank files by score.

**2.3 Metrics (pp. 6-7).** Top-k (at least one buggy file in the top k; k = 1, 5, 10), MAP, MRR.

**2.4 Original dataset (p. 7).** 15 open-source Java projects, 13,581 bug reports and 9,219 feature requests. Issues and trace links were collected from Jira; source code from GitHub. Issue-to-commit links were made with a heuristic from ref [42] (p. 7).

**2.5 Originally reported results (pp. 7-8, Table 1).** Averages over 15 projects. TraceScore: MAP 0.202, MRR 0.260, Top 1 0.174, Top 5 0.350, Top 10 0.436. ABLoTS: MAP 0.488, MRR 0.545, Top 1 0.487, Top 5 0.610, Top 10 0.649 (p. 8). Note: the text on p. 7 says the top-5 value is 64.9%, but Table 1 shows 0.649 under Top 10. The text looks wrong.

### 3 Replication Methodology (pp. 8-14)

**3.1 Dataset (pp. 8-9).**

- Original-Java: 4 of the 15 projects (Axis2, Hadoop, Infinispan, Pig) were dropped because many commits were no longer on GitHub and were not in the original package (p. 8). So 11 projects remain: Derby, Drools, HornetQ, IzPack, Keycloak, Log4j2, Railo, Seam2, Teiid, Weld, WildFly (Table 3, p. 15).
- Extended-Java: SEOSS 33 has 18 more projects and 36,482 bug reports; 2 projects were dropped for the same missing-commit reason (p. 8). 16 projects used. SEOSS 33 also contains the 15 original projects (p. 8). It was chosen because it links bug reports to commits and has trace links between bugs and non-bug issues (p. 8).
- Extended-Python: the Python part of BuGL, 12 projects, 1,289 bug reports (p. 9). It has no feature requests and no trace links, so TraceScore uses only similar bug reports there (p. 9).
- Table 2 (p. 9) lists per-project counts. Java examples: Hive 4,776 bugs / 4,326 non-bugs / 4,657 files; HBase 4,581 / 5,171 / 4,657; Cassandra 3,571 / 2,813 / 3,595; Lucene 3,773 / 5,324 / 5,482; Spark 328 bugs but 7,022 non-bug reports. Python projects are much smaller, e.g. Tornado 40 bugs, Keras 51, Flask 53.
- Deleted files: for each commit they compute which files existed just before it, and only those can be recommended (p. 9). This stops old issues from pointing to files that no longer exist.

**3.2 Research questions (pp. 9-10).** RQ1 TraceScore (replicable? generalizes to more Java? to Python?). RQ2 ABLoTS (same three sub-questions). RQ3 composers. The original paper's two questions on artifact selection (time window and size filter) were not replicated; the authors call them "irrelevant of our goal" (p. 10).

**3.3 Procedure for RQ1 (pp. 10-11).**

- Sort issues by resolved date, split bug reports 80:20, test on the last 20% (p. 10).
- The key ambiguity. The original paper's condition is `b.fixed_date > b*.created_date − 365 days`. The authors think a second condition is also needed: `b.fixed_date < b*.created_date`, so that only issues fixed before b* was filed are used (p. 11).
  - **Relaxed cut-off** = only the first condition. Meaning: the tool is run "shortly before fixing the bug, close to the bug report's closing date" (p. 11).
  - **Strict cut-off** = both conditions. Meaning: the recommendation is "immediately made upon bug creation" (p. 11).
- They could not find out which one the original authors used, so they ran both (p. 11).
- Preprocessing: summary plus description, NLTK stop-word removal, camel-case split, lower-casing, stemming, TF-IDF with sklearn (p. 11). Only `*.java` or `*.py` files (p. 11).

**3.4 Procedure for RQ2 (pp. 11-13).**

- No implementation of ABLoTS was available, so they rebuilt it (p. 11).
- BugCache: they reused AmaLgam's code and translated it from Java to Python (p. 12). Three changes:
  1. Translation.
  2. **The leak.** The AmaLgam paper says commits from 15 days before the new bug report is *created* are used. The code actually "utilized the bug report's resolved date as the cut-off date" (p. 12). The AmaLgam authors agreed the creation date should have been used. The replication uses the creation date in all experiments (p. 12).
  3. Commit logs are lower-cased before matching `(.*fix.*)|(.*bug.*)`, and commits whose log starts with a bug ID are also counted as bug-fixing (p. 12).
- Code structure: BLUiR implementation from Bench4BL (Lee et al.), with Indri; Python files parsed with the `ast` module (p. 12).
- Composer: sklearn decision tree plus `RandomUnderSampler`, instead of Weka J48 and Weka sub-sampling (p. 13). They also trained a DT on the pre-computed scores from the original replication package (p. 13).

**3.5 Procedure for RQ3 (pp. 13-14).** Ten composers. Unsupervised: fixed weight (a = 0.2, b = 0.3, Eq. 6-7, p. 13), CombSUM, CombMNZ, CombANZ, CorrB, Borda count. Supervised: MLP, DT, RF, LR. With a = 0.2 and b = 0.3 the effective weights are 0.56 BLUiR, 0.3 BugCache, 0.14 TraceScore (p. 19).

### 4 Results and Discussion (pp. 14-29)

**4.1 RQ1 TraceScore (pp. 14-17).**

- Original dataset, relaxed cut-off, average of 11 projects: MAP 0.145, MRR 0.242, Top 1 0.156, Top 5 0.335, Top 10 0.419 (Table 3, p. 15).
- Strict cut-off: MAP 0.115, MRR 0.202, Top 1 0.123, Top 5 0.281, Top 10 0.366 (Table 3, p. 15).
- "The performance impact of using the strict cut-off date is on average around 17% lower than using the relaxed cut-off date" (p. 14).
- Paired t-test against the reported per-project numbers for the same 11 projects (Table 4, p. 15): reported averages MAP 0.191, MRR 0.248, Top 1 0.163, Top 5 0.336, Top 10 0.419. Only MAP differs significantly (p = 0.000); the reported MAP is 32% higher than the replication (p. 14). Other p-values: 0.522, 0.407, 0.924, 0.99.
- Conclusion: relaxed cut-off matches the original, so TraceScore is "replicable" under relaxed and not replicable under strict (pp. 14-15).
- **Important choice:** "To give benefit to doubt, we adopted the relaxed cut-off date for the remainder of the replication and generalization investigations" (p. 15). So every later number (extended datasets, all combined results) uses the relaxed cut-off for TraceScore.
- Extended-Java (16 projects), relaxed: MAP 0.183, MRR 0.284, Top 1 0.196, Top 5 0.384, Top 10 0.473. Extended-Python (12 projects): MAP 0.256, MRR 0.346, Top 1 0.235, Top 5 0.484, Top 10 0.592 (Table 5, p. 16).
- Spread across projects is wide: MAP from 4.4% to 32.5% in Java and from 5.2% to 50.5% in Python (p. 16).
- K-S tests (Table 6, p. 17): Extended-Java vs original, all p > 0.05 (0.124 to 0.175). Extended-Python vs original, all p < 0.05 (0.004 to 0.039). Extended-Java averages are about 12% (Top 10) to 27% (MAP) higher than the original; Python about 41% to 77% higher (p. 17).
- TraceScore's improvement over SimiScore is larger on Extended-Java than on the original (p. 17, Fig. 4). No numbers are given in the text for this improvement.

**4.2 RQ2 ABLoTS (pp. 18-22).**

- Replicated ABLoTS (DT composer, correct BugCache) on the original dataset: MAP 0.055, MRR 0.072, Top 1 0.011, Top 5 0.091, Top 10 0.199 (Table 7, p. 20). This is worse than TraceScore alone (MAP 0.145). "MAP and MRR are below 10% for most projects" (p. 18).
- How they found the cause (p. 19): they looked at feature importance of the decision tree.
  - DT trained on the original package's scores: BLUiR 0.037, **BugCache 0.377**, TraceScore 0.018 (non-normalized). BugCache "almost exclusively determines the final classification result" (p. 19).
  - DT trained on their own correct scores: BLUiR 0.243, BugCache 0.007, TraceScore 0.037 (p. 19).
  - AmaLgam's hand-set weights for comparison: 0.56 / 0.3 / 0.14 (p. 19).
- The mechanism (p. 19): BugCache takes bug-fixing commits from the 15 days before the cut-off. With the fixed date as cut-off, the commits that fixed this very bug fall inside the window. BugCache then recommends "potentially exactly those files that were changed to fix the bug" (p. 19).
- Worked example (p. 19, Fig. 5): HORNETQ-1301, created 2014-01-09, fixed 2014-01-14. Two fix commits c6 and c7 were made on 2014-01-09. With the fixed date as cut-off, c4 to c7 are used and the BugCache score is high. In real use c6 and c7 "are unknown ... they are foreknowledge about the bug" (p. 19).
- Both author groups were contacted. AmaLgam's authors agreed they "adopted the wrong date". ABLoTS's authors said they reused AmaLgam's implementation directly (p. 19).
- With the correct date the DT does not come close to the original numbers, "even when applying hyperparameter tuning" (pp. 19-20).
- Fixed-weight composer on the original dataset: MAP 0.298, MRR 0.433, Top 1 0.320, Top 5 0.563, Top 10 0.640 (Table 8, p. 21). That is +105.8%, +78.7%, +105.2%, +68.4%, +52.9% over TraceScore alone (p. 20).
- A second problem (p. 20): the package's evaluation set had only 60 to 70 candidate files per bug, "regardless of actual number of files in the respective project". For HornetQ their own count is about 4,500 candidates. For some files the package had none of the three scores, only the label. The original paper does not explain this filtering. When they trained and tested on the package's own two files "we could replicate the results" (p. 20).
- Extended datasets with fixed weights (Table 9, p. 23): Extended-Java MAP 0.344, MRR 0.477, Top 1 0.356, Top 5 0.621, Top 10 0.714, which is +87.8%, +67.8%, +81.8%, +61.6%, +50.8% over TraceScore alone (p. 21). Extended-Python MAP 0.435, MRR 0.551, Top 1 0.439, Top 5 0.688, Top 10 0.785 (p. 21, Table 9 p. 23).
- K-S tests for fixed weight (Table 10, p. 24): Java all p > 0.05 (0.115 to 0.856), Python all p < 0.05 (0.001 to 0.031).
- They did not test DT-ABLoTS on the extended datasets because it was not replicable (p. 22).

**4.3 RQ3 Composers (pp. 22-24).**

- Table 11 (p. 25), MAP by composer. Original-Java: LR 0.302, CombSUM 0.300, fixed weight 0.298, MLP 0.298, CorrB 0.289, CombMNZ 0.277, Borda 0.219, CombANZ 0.195, RF 0.179, DT 0.056. Extended-Java: CombSUM 0.359, fixed 0.344, LR 0.342, ..., RF 0.203, DT 0.064. Extended-Python: LR 0.440, fixed 0.435, CorrB 0.430, CombSUM 0.426, ..., RF 0.233, DT 0.177.
- DT and RF are worse than TraceScore alone on the Java datasets (p. 23). The authors' reading: the component scores combine linearly, and tree splits fit that badly (p. 23).
- Best composer per project and metric (Fig. 10): LR wins 68 cases, CombSUM 64, DT never (p. 24). No composer wins everywhere (p. 24).
- Python is easier than Java for every composer; MAP up to 44% and MRR up to 56.2% (p. 24).
- Project size vs accuracy (Table 12, p. 28): Pearson correlations are all negative and weak (-0.049 to -0.364) over 39 projects. Only LR MAP is significant (r = -0.364, p = 0.023). They conclude there is not enough evidence for a size effect (p. 24).

**4.4 Discussion (pp. 24-28).**

- Summary table (Table 13, p. 28): TraceScore relaxed = replicable and generalizable; TraceScore strict = not replicable; ABLoTS = not replicable; fixed-weight composer = generalizable.
- On the two cut-offs they say that in practice the choice "is flexible, as commits available at the time when developers perform bug-fixing tasks will be considered" (p. 25).
- Performance on a new project cannot be predicted: "Additional investigations are necessary to understand when TraceScore is expected to perform well and under which conditions TraceScore will not yield a lot of benefits" (p. 25).
- Two stated reasons why ABLoTS is not reproducible (pp. 25-26): (1) the wrong BugCache date, which "results in the BugCache score greatly boosting the final result"; (2) with correct scores they "could not duplicate the DT composer because of a lack of details in the original study".
- Combining three scores improves TraceScore by 50% to 105% (p. 28).
- Why the leak stayed hidden (p. 28): "for other datasets where commits of a bug predominately happen more than 15 days before the bug's closing date, no such negative side effect would have been noticeable". And: a sanity check of the DT's feature importance would have caught it, because BugCache and not TraceScore dominated (p. 28).
- Overall: "the state of the art in bug localization is not as useful as prior results have suggested" (p. 28).

**4.5 Implications for future replication (pp. 28-29).**

- Ground truth: Rath et al. counted modified and newly added files as ground truth. The authors argue newly added files cannot be predicted, while removed files can and should be included (p. 29). It is not stated clearly which ground truth this replication used. To verify in the replication package.
- Trace graph: fixing a bug is not one moment. There can be days or months between issue creation, commits and closing. "When predicting, only information available at that time should be used" (p. 29).
- BugCache: any commit used for scoring "must have been already available by the fictive recommendation time (e.g., bug creation date) or at the latest the bug's first partial fix implementation" (p. 29).
- Composer: with only three features, DT may not fit; start with LR, CombSUM or fixed weights (p. 29).

### 5 Threats to Validity (pp. 29-30)

- Construct: no open implementation of ABLoTS, so re-implementation may differ. BLUiR reused, BugCache hand-translated. Authors of both prior papers were contacted. Python data lacks feature requests and trace links (pp. 29-30).
- Internal: errors in settings or library use; repositories may have changed on GitHub, so projects with incomplete commits were dropped (p. 30).
- External: only open-source Java and Python (p. 30).
- Conclusion: same metrics as the original; K-S test for comparison (p. 30).

### 6 Related Work (pp. 30-31)

- Short list of IRBL work. Deep-learning IRBL still mixes in similar-report and version-history components (p. 30).
- Lee et al. (Bench4BL) and Li et al. (Huawei projects) found lower averages than ABLoTS claimed: "MAP less than 0.4, and MRR less than 0.53" (p. 31). None of the earlier empirical comparisons included ABLoTS (p. 31).

### 7 Conclusion (p. 31)

- Restates the three results. Stresses "the importance of choosing the proper cut-off dates in evaluating bug localization techniques" (p. 31).
- Future work: other information sources and large language models for bug localization (p. 31).

### Back matter (pp. 31-40)

- Data availability: https://github.com/feifeiniu-se/Replication2 (p. 31).
- Funding: Natural Science Foundation of Jiangsu Province (BK20201250), Huawei-NJU lab fund, NSF grant 2034508, FWF grants P31989-N31 and P34805-N, and others (pp. 31-32).
- References [1]-[80] (pp. 32-38). Author biographies (pp. 39-40). No appendix.

## Tables and figures explained

- **Table 1 (p. 8), reported results.** ABLoTS MAP 0.488 against TraceScore MAP 0.202. A 2.4x jump from adding two more signals and a tree. This size of jump is the thing that turned out to be mostly leak.
- **Table 2 (p. 9), datasets.** Java projects have hundreds to thousands of bug reports; Python projects mostly 40 to 170. With a 20% test split, Tornado has about 8 test bugs and Flask about 11. Its Top 1 = 0.000 and Top 5 = 0.250 (Table 5, p. 16) are 0 of 8 and 2 of 8. Python per-project numbers are very noisy.
- **Table 3 (p. 15), TraceScore relaxed vs strict.** Strict means "only issues fixed before this bug was filed". Moving to strict costs 0.030 MAP (0.145 to 0.115, about 21% relative) and 0.054 Top 5 (0.335 to 0.281). The drop is uneven: Derby MAP 0.124 to 0.084, IzPack 0.170 to 0.101, Keycloak 0.125 to 0.081, but Weld 0.102 to 0.103 and Railo 0.138 to 0.131 hardly move. So in some projects a large share of the "useful history" was fixed while the query bug was still open. For an honest at-filing-time study, the strict row is the real number: an earlier issue puts a correct file in the top 5 for about 28% of bugs and in the top 1 for about 12%.
- **Table 4 (p. 15), t-test.** Relaxed replication matches the reported numbers on 4 of 5 metrics. This suggests the original TraceScore evaluation also used the relaxed rule, which is itself not time-admissible at filing time.
- **Table 5 (p. 16) and Table 6 (p. 17).** TraceScore alone (relaxed) on new data: Java MAP 0.183, Python 0.256. The K-S tests on 11 vs 16 or 12 project averages have very low power, so "same distribution" for Java is weak evidence.
- **Table 7 (p. 20), replicated ABLoTS.** MAP 0.055 and Top 1 0.011. Three projects have Top 1 = 0. The decision tree with honest inputs is close to useless and much worse than any single component they report.
- **Table 8 (p. 21), fixed weights.** MAP 0.298, Top 1 0.320, Top 10 0.640. This is the honest state of the combined system on the original data (but with relaxed TraceScore). Compared with the claimed 0.488 MAP, that is 0.19 lower, a 39% relative drop. Per project, TEIID is odd: fixed weight MAP 0.120 is below TraceScore alone 0.194 (Table 3). The combination hurts there. The authors do not comment.
- **Table 9 (p. 23).** Same on new data. Two Python projects also get worse when combined: Certbot MAP 0.124 vs TraceScore alone 0.264, spaCy 0.169 vs 0.235 (Table 5, p. 16). So adding components is not always a gain, and nobody looked at why.
- **Table 11 (p. 25).** The top five composers are within about 0.02 MAP of each other on each dataset. The real gap is linear methods vs trees (0.30 vs 0.06 on Original-Java).
- **Table 12 (p. 28).** Weak negative link between number of files and accuracy; not significant except one cell out of 15, with no correction for multiple tests.
- **Table 13 (p. 28).** One-screen summary of what replicated.
- **Fig. 1, 2 (p. 5):** architecture diagrams, not recoverable from text. **Fig. 5 (p. 21):** timeline of the HORNETQ-1301 example; the text on p. 19 describes it. **Fig. 3, 4, 6-9:** box plots, values not recoverable. **Fig. 10 (p. 27):** heatmap of best composer per project and metric; only the two counts in the text (68, 64) are recoverable.

## Key findings to cite (with page numbers)

- The BugCache implementation reused from AmaLgam used the bug report's resolved date, not its creation date, as the cut-off for the 15-day commit window, so the bug's own fix commits could be in the input (p. 12, p. 19).
- AmaLgam's authors confirmed the wrong date; ABLoTS's authors confirmed they reused that code (p. 19).
- Reported ABLoTS: MAP 0.488, MRR 0.545, Top 1 0.487 (15 projects, p. 8). Replicated with correct cut-off and DT composer: MAP 0.055, MRR 0.072, Top 1 0.011 (11 projects, p. 20). With fixed weights: MAP 0.298, MRR 0.433, Top 1 0.320 (p. 21).
- Decision-tree feature importance on the original scores: BugCache 0.377, BLUiR 0.037, TraceScore 0.018. On corrected scores: BugCache 0.007, BLUiR 0.243, TraceScore 0.037 (p. 19).
- TraceScore alone: MAP 0.145 relaxed vs 0.115 strict; Top 5 0.335 vs 0.281; strict is about 17% lower on average (pp. 14-15).
- The original evaluation package ranked only 60 to 70 candidate files per bug; the real candidate set for HornetQ was about 4,500 (p. 20).
- Combining three components beats TraceScore alone by 50% to 105% (p. 28). LR, CombSUM and fixed weights are best; DT and RF are worst and DT never wins (pp. 23-24).
- The leak depends on the data: it would not show up where fix commits mostly land more than 15 days before closing (p. 28).
- Earlier independent studies also found lower numbers than ABLoTS claimed: MAP below 0.4 and MRR below 0.53 (p. 31).

## Quotable sentences

> "we found that the implementation utilized the bug report's resolved date as the cut-off date to obtain previously committed commits within 15 days." (p. 12)

> "However, in practice, c6 and c7 are unknown for predicting bug report "HORNETQ-1301", they are foreknowledge about the bug." (p. 19)

> "When predicting, only information available at that time should be used." (p. 29)

> "any commit information taken for file candidate scoring must have been already available by the fictive recommendation time (e.g., bug creation date) or at the latest the bug's first partial fix implementation." (p. 29)

> "Additional investigations are necessary to understand when TraceScore is expected to perform well and under which conditions TraceScore will not yield a lot of benefits." (p. 25)

> "the state of the art in bug localization is not as useful as prior results have suggested" (p. 28)

(Spacing in the extracted text is damaged in places; check each quote against the PDF before use.)

## Methodology weaknesses and things glossed over

- **The drop is not split into causes.** Three things changed between 0.488 and 0.055: the leak, the composer re-implementation (sklearn vs Weka J48), and the candidate set (60-70 files vs thousands). The paper never runs fixed weights or its own DT with the leaky BugCache on the full candidate set. So we cannot say "X points of MAP were the leak". The only evidence is indirect: feature importance (0.377 vs 0.007) and the statement that results replicate when using the package's own train and test files, for which no numbers are given (p. 20).
- **The "clean" combined numbers still use the relaxed cut-off for TraceScore** (p. 15). Relaxed lets in issues fixed after the query bug was filed. That is the same kind of leak, only milder. No combined result under the strict cut-off is reported. So MAP 0.298 is an upper bound on a strictly time-admissible system.
- **The relaxed rule has no stated upper bound.** As written (`b.fixed_date > b*.created_date − 365 days`, p. 11) it would even admit issues fixed after b* was fixed. The text says it models a run "close to the bug report's closing date", but the actual upper bound in the code is not given.
- **The authors soften the strict/relaxed issue.** They call the choice "artificial" (p. 15) and "flexible" (p. 25). For triage at filing time it is not flexible; strict is the only honest setting.
- **No ablation of single components.** BLUiR alone and BugCache alone are never reported. So the marginal value of the similar-report component in the mix is unknown. The 50-105% gain is "all three vs TraceScore alone", which says little about what history adds on top of code similarity.
- **No analysis of when history helps or hurts.** No per-bug breakdown, no similarity threshold, no check whether a similar earlier issue exists at all, no age-of-history analysis. The 1-year window and the 10/20 file caps are taken from the original paper without re-testing (p. 10).
- **Cases where combining hurts are ignored.** TEIID, Certbot, spaCy (Tables 3, 5, 8, 9).
- **Explicit trace links get weight 1** (p. 6, p. 11). It is not said whether a link can be created after the query bug was filed. If links are added during or after the fix, this is another possible leak. Not discussed.
- **Split is by resolved date, query time is creation date.** A test bug can be created before some training bugs are resolved. For the supervised composers this may let training labels come from fixes made after a test bug was filed. Not discussed.
- **Table 7 vs Table 11 do not match.** DT on Original-Java is 0.055 / 0.072 / 0.011 / 0.091 / 0.199 in Table 7 (p. 20) but 0.056 / 0.077 / 0.023 / 0.090 / 0.171 in Table 11 (p. 25). No explanation (maybe different runs or sampling seeds). No seeds or repeated runs are reported for the under-sampled supervised composers.
- **Statistics are weak.** K-S tests on 11 vs 16 project means; "p > 0.05" is read as "same distribution" (p. 17) and p. 22 states the logic the wrong way round. No effect sizes, no confidence intervals, no correction for many tests.
- **Reported vs replicated use different project sets.** Table 1 is over 15 projects, the replication over 11. For TraceScore they give the 11-project reported average (Table 4), but for ABLoTS the 11-project reported average is not given.
- **Small Python samples.** Test sets of about 8 to 30 bugs for most Python projects; the claim that Python is easier rests on noisy averages, and one project (scikit-learn) dominates the bug count.
- **Number inconsistencies.** p. 8 says metrics are "Top 1, 3, and 5" but all tables use Top 1, 5, 10. p. 21 compares extended fixed weight MAP "34.4 vs 20.2", but 20.2 is the reported TraceScore MAP, not the fixed-weight original (29.8). Table 2 Python bug counts as extracted sum to 2,189, not the stated 1,289 (see "To verify").
- **Ground truth choice unclear.** They criticise counting newly added files as ground truth (p. 29) but do not state what they did or measure the effect.
- **Issue-to-commit links are heuristic** (ref [42], p. 7). Link errors are not measured.

## Open questions the paper leaves

- How much of the reported gain was the leak alone? Needs a 2x2: leaky vs correct BugCache, crossed with DT vs fixed weight, on the full candidate set. We could run this from their replication package.
- What do the combined systems score under the strict cut-off? Not reported. A time-ordered study of ours would give this directly.
- For what share of bugs does a useful earlier issue exist at filing time at all? The strict Top-k numbers are a lower-bound hint (about 12% Top 1, 28% Top 5, 37% Top 10 on Original-Java, p. 15), but that mixes "none exists" with "exists but ranked low". Our study can separate the two.
- How old is useful history? The 1-year window is never varied here. Our study can plot hit rate against age of the matched issue.
- When does history mislead? TEIID, Certbot and spaCy get worse when signals are combined. No per-bug analysis. Our "when it hurts" question is open in this line of work.
- Can a system abstain when no good earlier issue exists? Not touched. TraceScore always returns a ranking.
- Do explicit trace links exist at filing time, or are they added later? Needs link-creation timestamps from the Jira change log.
- Would the results hold with modern embedding or LLM retrievers instead of TF-IDF? Listed as future work only (p. 31).
- Do other AmaLgam-based papers carry the same leak? The paper says AmaLgam's BugCache "may not be as useful as expected" (p. 4) but does not re-run AmaLgam or AmaLgam+ numbers.

## How we can use it

- **Related-work sentence (draft):** "Evaluations of history-based localization are easy to contaminate with future information: Niu et al. showed that a version-history component which used the bug's resolution date rather than its creation date as cut-off let the fix commits into the input, and that the reported MAP of 0.488 fell to 0.298 at best once the date was corrected (Niu et al., year to verify)." A second one: "Even their corrected evaluation keeps a relaxed cut-off for similar reports; under a strict at-filing-time cut-off the similar-report component alone loses about 17% (Niu et al.)."
- **Method to borrow:**
  - Fix one "recommendation time" per query (issue creation time) and admit only artifacts that existed then: earlier issues must be resolved before it, commits must be committed before it, links must be created before it.
  - Report every result under both strict and relaxed cut-offs to show the size of the leak.
  - Leak sanity check: look at feature importance or per-component ablation; a component that suddenly explains everything is a warning sign (p. 28).
  - Only recommend files that exist at query time (p. 9).
  - Candidate set must be the full file set, and its size must be reported (p. 20).
- **Compare with our results:** Their strict TraceScore numbers (Top 1 0.123, Top 5 0.281, Top 10 0.366, MAP 0.115 on 11 Java projects, p. 15) are a simple TF-IDF baseline for "earlier issue points to the right file". Their fixed-weight numbers (Table 8, Table 9) are a baseline for "history plus code similarity", with the caveat that TraceScore is relaxed there. The SEOSS 33 dataset (Jira issues, trace links, commits) is a ready candidate corpus for our study. Several of its projects look like Apache projects by name (e.g. Cassandra, Flink, HBase, Hive, Kafka, Lucene, Maven, Spark, ZooKeeper, Derby, Log4j2); the paper itself does not say this, so overlap with our own Apache Jira data must be checked by us.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty: a measured "when does incident memory help, hurt, or not exist" study is exactly what this paper says is missing, p. 25). R3.13 (replicability: gives a concrete checklist for time-admissible evaluation and shows that a public replication package with intermediate scores is what made the leak findable). Indirectly R1.3 / R2.8 (real data: real Jira issues with fix commits).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about text-based bug localization on issue trackers; it uses no traces, logs or metrics. The only general lesson that carries over is the evaluation rule: any agent that uses past incidents or past telemetry must be scored using only what existed at the moment of the query.

## To verify

- Venue, year, volume, issue, article number and DOI are not in the extracted text. Task hint (not checked by me): Empirical Software Engineering 29(6):143, 2024, DOI 10.1007/s10664-024-10537-6; arXiv 2605.11790. Check against the publisher page before citing.
- Eq. 1 (BugCache score) and Eq. 2 (TraceScore) are garbled in the text extraction (pp. 5-6). Check the exact formulas in the PDF.
- Table 2 (p. 9): Python bug counts as extracted sum to 2,189, but the text says 1,289 (p. 2, p. 9). The scikit-learn value reads "1082"; a value of 182 would give 1,289. Check the PDF. The first Python project name reads "ERTBOT" (Certbot) and "DJANGO R. F." is likely Django REST Framework; check.
- Table 4 (p. 15): the column layout is garbled. I read it as Original / Replication / Deviation / p-value. Check.
- Table 11 (p. 25): two rows have digits run together ("0.3210.5610.650" for LR and "0.3210.5660.643" for CombSUM on Original-Java). I read LR as Top 1 0.321, Top 5 0.561, Top 10 0.650 and CombSUM as 0.321, 0.566, 0.643. Check.
- Figures 1-10 could not be read (text extraction only). Box plots (Fig. 3, 4, 6-9) and the heatmap (Fig. 10) may hold per-project detail not in the text.
- Which 2 SEOSS 33 projects were dropped is not named (p. 8).
- Whether SEOSS 33 and BuGL issues come from Jira or GitHub is not stated here; only the original 15 projects are said to come from Jira (p. 7).
- Which ground truth (added files in or out, removed files in or out) the replication used (p. 29). Check the replication package.
- Whether Table 7 is the DT trained on the package's scores or on their own scores; the text on p. 19 suggests their own, but Table 11's DT row differs.
- All quotes: word spacing is damaged in the extraction; confirm wording in the PDF.
