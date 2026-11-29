# Revisiting the evaluation of duplicate issue report retrieval (classical vs realistic evaluation)

Page numbers below are the journal page numbers printed in the header (1245-1268). PDF page = journal page minus 1244 (so p. 1251 is PDF page 7).

## Citation

- **APA:** Rakha, M. S., Bezemer, C.-P., & Hassan, A. E. (2018). Revisiting the performance evaluation of automated approaches for the retrieval of duplicate issue reports. *IEEE Transactions on Software Engineering*, 44(12), 1245-1268. https://doi.org/10.1109/TSE.2017.2755005
- **In-text:** (Rakha et al., 2018)
- **PDF:** `referenced-research-papers/Rakha_2017_RevisitingDuplicateRetrievalEval.pdf`
- **Version:** published journal version. Header: "IEEE TRANSACTIONS ON SOFTWARE ENGINEERING, VOL. 44, NO. 12, DECEMBER 2018", first page 1245, last page 1268 (p. 1245, p. 1268). Footnote on p. 1245: received 10 May 2016, revised 12 Sept. 2017, accepted 17 Sept. 2017, published online 20 Sept. 2017, current version 18 Dec. 2018. The file name says 2017 (online date); the issue year is 2018.
- **Cite key:** rakha2018revisiting

```bibtex
@article{rakha2018revisiting,
  author  = {Rakha, Mohamed Sami and Bezemer, Cor-Paul and Hassan, Ahmed E.},
  title   = {Revisiting the Performance Evaluation of Automated Approaches for the Retrieval of Duplicate Issue Reports},
  journal = {IEEE Transactions on Software Engineering},
  year    = {2018},
  volume  = {44},
  number  = {12},
  pages   = {1245--1268},
  doi     = {10.1109/TSE.2017.2755005}
}
```

## Why it matters for our paper (2-4 lines)

This is the best-known SE paper showing that the way the searchable set of past issues is built changes retrieval scores a lot. It gives hard numbers (median 17-42% relative overestimation, up to 85.7%) that we can cite in the intro, related work and threats sections when we argue that incident-memory evaluations must use the full history that exists at query time.

Important limit on how we cite it: the paper does NOT study "time-ordered vs not time-ordered". Both of its evaluations are already time-ordered (a duplicate can never come before its master). What it shows is that cutting the searchable history to a short window, and dropping the queries whose answer lies outside the window, inflates results. So it supports "restricted or unrealistic candidate pools inflate retrieval results". It does not directly support "leaking future tickets inflates results". We must word our claim to match.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical (evaluation-methodology study) plus a small method proposal (resolution-field filter) |
| Data source | Bugzilla issue trackers of Mozilla, Eclipse and OpenOffice, crawled as XML in December 2015 (p. 1249) |
| Scope (country, system, domain) | Open-source software, Bugzilla only (p. 1265) |
| Period | Exploratory study: Mozilla 2010, Eclipse 2008, OpenOffice 2008-2010 (Table 3, p. 1250). RQ1-RQ3: whole tracker lifetimes, OpenOffice 2001-2010, Eclipse 2002-2008, Mozilla 1998-2010 (p. 1252) |
| Sample size (N, unit) | Exploratory: 60,797 / 46,000 / 31,345 issues with 10,043 / 3,815 / 4,228 duplicates (Table 3, p. 1250). RQ1-RQ3: 100 randomly chosen one-year chunks per tracker (p. 1252) |
| Main method | Run BM25F and REP under two evaluation setups on the same test queries, compare Recall@5, Recall@10, MAP; Mann-Whitney U test, Cliff's delta |
| Evaluation (metric, baseline) | Recall-top5, Recall-top10, MAP (list capped at 1,000). Baseline = the "classical" evaluation used by prior work |
| Main finding (one line, with number) | The classical evaluation overestimates performance by a median of 17-42% (relative) over 100 one-year chunks, and by up to 85.7% in a single year (BM25F, Mozilla 2010, Recall@5 0.52 vs 0.28) (pp. 1252-1253) |

## Section-by-section notes

### Abstract (p. 1245)

- Approaches for retrieving duplicate issue reports are usually evaluated "using data that spans a relatively short period of time (i.e., the classical evaluation)".
- The authors show this "tends to overestimate" performance and propose a "realistic evaluation using all the reports that are available in the ITS".
- Two methods tested: BM25F and REP. Three trackers: Mozilla, Eclipse, OpenOffice.
- Second contribution: use the resolution field of candidate reports to filter the ranked list. Relative gain: "median of 7-21.5 percent and a maximum of 19-60 percent".

### 1. Introduction (pp. 1245-1246)

- Duplicates can be 20-30% of all reported issues in Mozilla Firefox and Eclipse (cited from their ref [3]) (p. 1245).
- Two subfields: (1) classify a new issue as duplicate or not; (2) retrieve a ranked list of candidate masters. This paper is about (2) (p. 1245).
- What prior work does: evaluates on "a small subset of the reports that are available in an ITS". Example given: Sun et al. select reports from a time frame and "unlabel an issue report as duplicate, if the report that it duplicates was not reported in the same time frame" (p. 1245). This is the key detail: duplicates whose master is older than the window are turned into non-duplicates, so they are never scored.
- The hidden assumption of the classical evaluation: duplicates are reported shortly after the original. The authors say this "is incorrect in many cases" (p. 1245).
- Headline: classical evaluation "relatively overestimates the performance of BM25F and REP ... by a median of 17-42 percent" (p. 1246).
- Three research questions (p. 1246):
  - RQ1: how much do realistic and classical evaluation differ? Answer: median relative difference 17-42%.
  - RQ2: can we limit the searched issues to the last n months under the realistic evaluation? Answer: not without a statistically significant drop, but with a large enough window the drop is not noticeable in practice.
  - RQ3: does filtering by resolution field help? Answer: yes, median 7-21.5%, max 19-60%.
- They say their work is "the first to explore the design of the performance evaluation" for this task, and they ask future work to define "realistic evaluation" better (p. 1246). They admit the concept is not fully defined.

### 2. Background (pp. 1246-1249)

- 2.1: A set of duplicates has one master report. Triagers pick the most detailed one; research always takes the oldest report as master (p. 1246).
- 2.2: BM25F is a TF-IDF style ranking over structured fields (summary, description), with parameters tuned on known duplicates. REP extends it (BM25Fext) and adds five categorical features (component, priority, product, type, version), seven features in total, with weights learned by stochastic gradient descent (p. 1247). Table 1 shows an example REP result list for OpenOffice issue 90892, correct master at rank 2 (p. 1247).
- 2.3 Classical evaluation, step by step (p. 1248):
  1. Pick an evaluated time period. Split into tuning data (200 duplicates) and testing data (the rest; holds both duplicates and unique reports).
  2. Tune the approach on the 200 duplicates.
  3. Retrieve candidates for issues in the testing data.
  4. Compute metrics.
  - "During the evaluation, all issues that are reported outside the evaluated time period are ignored" (pp. 1247-1248).
  - It is "valid only when duplicate issues are reported shortly after the master report" (p. 1248).
- Table 2 lists nine prior studies that used data limited to about one year (Aggarwal, Hindle, Jalbert, Lazar, Nguyen, Sun 2010, Sun 2011, Zhou, Zou), mostly Mozilla 2010, Eclipse 2008, OpenOffice 2008-2010 (p. 1248).
- 2.4 Related work: classification approaches (Hiew, Feng, Banerjee) and retrieval approaches by information type: textual (Runeson, Wang, Sureka), textual plus categorical (REP), topic-based (Nguyen, Alipour, Lazar, Aggarwal) (pp. 1248-1249).
- They test BM25F and REP because implementations are public. No topic-based method is tested because "there exists no readily available implementation" (p. 1249).

### 3. Experimental setup (pp. 1249-1250)

- Trackers chosen for size (thousands of reports) and use in prior work (p. 1249).
- Data crawled in December 2015 for reports submitted before 2011, so duplicate labels are assumed stable (p. 1249). Ground truth = DUPLICATE in the resolution field, set by project developers.
- Table 3 (p. 1250): Mozilla 60,797 issues / 10,043 duplicates (2010); Eclipse 46,000 / 3,815 (2008); OpenOffice 31,345 / 4,228 (2008-2010). Footnote 3 says these duplicate counts are higher than in prior work because prior work dropped duplicates with out-of-window masters (p. 1249).
- Pre-processing: tokenize, stem, remove stop words. Fields used: issueID, description, summary, component, priority, type, version, report date. Bucket structure with the earliest report as master (p. 1250).
- Code: BM25F and REP implementations from Sun et al.; a replication package is offered at http://sailhome.cs.queensu.ca/replication/realistic_vs_classical/ (p. 1250).
- Metrics (p. 1250): Recall-topN = retrieved / (retrieved + missed), for N = 5 and 10. MAP here is the mean of 1/rank of the master (this is really mean reciprocal rank, since each query has one master). List capped at 1,000. Metrics are computed only for true duplicates, because non-duplicates have no correct answer. They call this "a limitation of all approaches".

### 4. Exploratory study (pp. 1250-1252)

- 4.1 Realistic evaluation (pp. 1250-1251): "an evaluation in which no data is ignored". Chosen name because it "closely resembles the way in which an ITS works in practice". "The only difference between the realistic evaluation and the classical evaluation is that the classical evaluation ignores the issue reports that are reported before the evaluated time period, while the realistic evaluation does not" (p. 1251). Steps: same tuning data; search tuning data plus all previous data; compute metrics on the testing data.
- Table 4 (p. 1251): if the master is in the "previous data" (before the window) and the duplicate is in the testing data, the pair is not counted by the classical evaluation but is counted by the realistic one. All other possible pairs are counted by both.
- 4.2, number of duplicates (p. 1251, Table 5): classical vs realistic counts are Mozilla 7,551 vs 10,043 (-23.5%), Eclipse 2,918 vs 3,815 (-23.5%), OpenOffice 3,299 vs 4,228 (-22.0%). So about one in four real duplicate queries is silently removed from the test set by the classical setup.
- 4.2, performance (pp. 1251-1252, Table 6): see the table section below. Overestimation formula: (metric_classical / metric_realistic - 1) x 100 (Eq. 3, p. 1251).
- 4.3 Tuning-data sensitivity (p. 1252, Fig. 3 p. 1253): BM25F has 10 parameters, REP has 19. Prior work always tuned on 200 duplicates. They tried different tuning sizes (the text lists "10, 50, 100, 200, 1,000, 25, 50 and 100 percent"; the list is garbled in extraction) and three compositions (200 long-term, 200 short-term, 100 of each). Short-term = within six months; long-term = at least two years apart. Five repeats per setting. Result: little effect for Eclipse and OpenOffice; larger differences for Mozilla, and some tuning sets hurt BM25F. They use the same tuning data in both evaluations, so the comparison is not affected. They take this as more evidence that a single run can mislead.

### 5. Experimental results

#### RQ1: How much do realistic and classical evaluation differ? (pp. 1252-1255)

- Approach: 100 randomly chosen one-year chunks per tracker over its lifetime. Chunks can start on any day, so they overlap. First 200 duplicates of each chunk tune the method, the rest is test data (p. 1252).
- Statistics: "paired Mann-Whitney U" test with p < 0.01, Cliff's delta with thresholds 0.147 / 0.33 / 0.474 (pp. 1252-1253).
- Result 1: the realistic evaluation gives significantly lower performance, with a large effect size for all trackers and metrics. Median relative overestimation is 17-42% (p. 1253, Fig. 6).
- Result 2: performance varies a lot from chunk to chunk under both evaluations (Figs. 4, 5; Table 7). "a single value is not sufficient to accurately report about the performance" (p. 1253). They recommend reporting ranges, "i.e., with confidence intervals".
- Result 3: the gap grows as the tracker ages. Early in a project both evaluations see about the same number of duplicates. Later the classical one ignores up to 30% (Mozilla), 26% (Eclipse), 27% (OpenOffice) of duplicates (p. 1254, Fig. 7).
- Result 4: under the realistic evaluation, retrieval gets harder as the searchable set grows. Recall-top5 for BM25F on OpenOffice "drops from 0.63 to around 0.3" over the tracker's life (p. 1255, Fig. 9). Best performance is in the earliest years. The trend is less clear for Eclipse. Same pattern for Recall-top10 and MAP (figures omitted by authors).
- Warning from the authors: "Choosing a time period at the early stages of a project may lead to an unexpected high performance in contrast to later time periods" (p. 1255).
- Observation 3: "The classical evaluation yields inaccurate results. Reporting a range of values of a performance metric as yielded by the realistic evaluation gives a more adequate representation" (p. 1255).

#### RQ2: Can we limit the searched reports to the last n months? (pp. 1255-1257)

- Motivation: most duplicates are short-term (Fig. 10), so maybe old issues can be dropped from the index to save search time (p. 1256).
- Approach: same 100 realistic runs; for each new duplicate, search only issues at most n months old, n = 6 to 84 in steps of 6 (p. 1256).
- Result: n = 6 to 30 months gives a large drop. n = 48 or more is still statistically different from no limit but with a trivial effect size (p. 1257). (The text prints "n=1" for no limit; this is a garbled infinity sign.)
- Their conclusion: "it is not possible to limit the issue reports that are searched without significantly overestimating the performance" [sic; they mean without changing the measured performance], but in practice a 48-month window "would not noticeably affect the performance" (p. 1257).
- Why this matters next to RQ1: here the query set stays fixed and only the index is cut, so scores go down (masters are missing). In the classical evaluation both the index and the query set are cut, so scores go up. The inflation in RQ1 therefore comes from removing hard queries and shrinking the pool of competitors, not from cutting the index alone.

#### RQ3: Does the resolution field help? (pp. 1257-1264)

- Idea: a report FIXED years ago is unlikely to be the master of a new report; a WONTFIX report can be duplicated at any time (pp. 1257-1258).
- Method: post-filter the ranked list. Threshold in days = t_resolution / rank^(r_resolution) (Eq. 5, p. 1259; the layout is garbled but Table 8 confirms the form). A candidate is removed if the time since its resolution is larger than the threshold for its resolution value and rank. Lower-ranked candidates get stricter thresholds.
- 14 variables (a time and a rank variable for each of 7 resolution values) tuned by the NSGA-II genetic algorithm in the MOEA framework, 1,000 iterations, default settings, objectives Recall-top5, Recall-top10, MAP (pp. 1260-1261). Training data: candidate lists for duplicates reported in the n months before the testing data (2 months in the main results). Resolution value is taken as it was at the time the new issue was reported, from the history (p. 1260). This is a good leakage-safe detail.
- Tuning is redone for each of the 100 chunks, each tracker and each method (p. 1261).
- Table 8 example (OpenOffice, Recall-top5): WORKSFORME thresholds are the strictest (51.99 days at rank 1, 2.71 at rank 2, 0.48 at rank 3); WONTFIX the loosest (3108.73 / 133.63 / 21.21 days); FIXED 286.19 / 82.76 / 40.05 days (p. 1263).
- Results: median relative improvement 10-22% for recall and 7-18% for MAP; maximum up to 60% when the tracker is old (p. 1263). Observation 5 says "10-21.5 percent for recall and 7-18 percent for MAP" (p. 1264).
- They argue this is large because prior work usually improves by "a few percent" (p. 1263).
- Limits: it does not help early in a project (few resolved reports to learn from), but early on retrieval is easy anyway (p. 1264). Longer training periods (Fig. 21) do not help (p. 1264).

### 6. Threats to validity (pp. 1264-1266)

- External: three open-source projects, all Bugzilla. Findings "might not hold true" for other trackers; they name JIRA as needing study (p. 1265).
- Construct: only two methods, both TF-IDF based. They argue most later methods are small increments on REP or BM25F, so results are "highly probable to hold" (pp. 1265-1266). This is an argument, not a test.
- MAP list cut at 1,000, which they say covers more than 90% of all duplicates (p. 1266).
- Only 100 chunks per tracker because runs are costly (p. 1266).
- RQ3 looks only at the resolution field; no intuition for other fields (p. 1266).

### 7. Conclusion (pp. 1266-1267)

- Restates the 17-42% median overestimation and the 10-22% / 7-18% improvement.
- Takeaways (p. 1267): (1a) report a range of values, not a single value; (1b) use the realistic evaluation instead of the classical one; (2) the resolution field significantly improves retrieval.
- Cost: the realistic evaluation "requires considerably more computational power", but clusters make it feasible, so researchers "should no longer relegate the issue" (p. 1267).

### References and author bios (pp. 1267-1268)

36 references. No appendix.

## Tables and figures explained

- **Table 2 (p. 1248).** Nine earlier duplicate-retrieval papers all used about one year of data per tracker. Meaning: the inflated setup was the standard, so the whole literature's absolute numbers are suspect.
- **Table 3 (p. 1250).** Dataset sizes for the exploratory study. Duplicate share is about 16.5% (Mozilla), 8.3% (Eclipse), 13.5% (OpenOffice) (my arithmetic from the table).
- **Table 4 (p. 1251).** Which master/duplicate placements each evaluation counts. Only one case differs: master before the window. Column alignment was lost in extraction; I rebuilt it from the text.
- **Table 5 (p. 1251).** Classical drops 23.5%, 23.5%, 22.0% of the duplicate queries. Meaning: the classical test set is a filtered, easier sample of the real workload.
- **Table 6 (p. 1252).** Single-year comparison (values are absolute scores, 0 to 1). Columns: classical, realistic, absolute overestimation, relative overestimation.

  | Tracker | Method | Recall@5 | Recall@10 | MAP |
  | --- | --- | --- | --- | --- |
  | Mozilla 2010 | BM25F | 0.52 vs 0.28 (+0.24, +85.7%) | 0.59 vs 0.34 (+0.25, +74.2%) | 0.47 vs 0.26 (+0.21, +74.5%) |
  | Mozilla 2010 | REP | 0.58 vs 0.43 (+0.15, +39.8%) | 0.66 vs 0.51 (+0.15, +32.9%) | 0.49 vs 0.38 (+0.11, +32.1%) |
  | Eclipse 2008 | BM25F | 0.60 vs 0.49 (+0.11, +22.4%) | 0.67 vs 0.55 (+0.12, +21.8%) | 0.54 vs 0.46 (+0.08, +17.4%) |
  | Eclipse 2008 | REP | 0.67 vs 0.55 (+0.12, +21.8%) | 0.73 vs 0.62 (+0.11, +18.1%) | 0.57 vs 0.48 (+0.09, +17.4%) |
  | OpenOffice 2008-2010 | BM25F | 0.53 vs 0.41 (+0.12, +29.2%) | 0.61 vs 0.48 (+0.13, +27.1%) | 0.45 vs 0.36 (+0.09, +22.2%) |
  | OpenOffice 2008-2010 | REP | 0.58 vs 0.45 (+0.13, +29.4%) | 0.66 vs 0.53 (+0.13, +26.0%) | 0.49 vs 0.38 (+0.11, +28.9%) |

  What it means: in absolute terms the classical setup adds 8 to 25 points. The worst case is the oldest and biggest tracker (Mozilla, since 1998) with the weaker method (BM25F): nearly half of the reported Recall@5 was an artifact of the setup. Some relative values do not match the rounded scores exactly (0.59/0.34 gives 73.5%, paper says 74.2%), so they were computed from unrounded scores. The inflation is not the same for both methods: REP's lead over BM25F on Mozilla Recall@5 is 0.06 under classical and 0.15 under realistic. So the evaluation setup changes the size of the gap between methods, not only the absolute level. This is the point most useful to us.
- **Table 7 (p. 1256).** Kurtosis of the 100-chunk distributions. Mozilla values are below 3 for almost all cells (1.92 to 2.95; BM25F MAP classical is 3.79). Eclipse REP is high (5.35 to 8.45). Meaning in plain words: for Mozilla the yearly scores are spread out with no clear typical value; for Eclipse REP they are more peaked. Bold marks were lost in extraction.
- **Table 8 (p. 1263).** Example of learned filter thresholds; explained in RQ3 above. Formula cells are garbled; the numeric values are readable.
- **Fig. 2 (p. 1250).** Diagram of classical vs realistic evaluation. Content not recoverable from text.
- **Fig. 3 (p. 1253).** Recall-top5 under different tuning sizes. Values not recoverable.
- **Figs. 4, 5 (pp. 1254-1255).** Distributions of the three metrics over 100 chunks, classical vs realistic, for BM25F and REP. Only the captions were extracted.
- **Fig. 6 (p. 1256).** Distribution of relative overestimation. Source of the "median 17-42%" range. Per-tracker medians not recoverable.
- **Fig. 7 (p. 1257).** Number of duplicates counted by each evaluation over time. Text gives the maxima ignored: 30 / 26 / 27%.
- **Fig. 8 (p. 1258).** Hexbin plot of how many reports must be searched per new issue. Text: the Mozilla realistic panel has colour levels up to 60,000-80,000 newly reported issues per bin (p. 1254).
- **Fig. 9 (p. 1259).** Recall-top5 over time for both evaluations. Text gives one number: BM25F OpenOffice 0.63 down to about 0.3.
- **Fig. 10 (p. 1259).** Days between a duplicate and its master for hits in the top 5 (REP). Text: most duplicates are short-term. No numbers recoverable.
- **Figs. 11-13 (pp. 1260-1262).** REP performance when the index is cut to n months. Numbers only in text (see RQ2).
- **Figs. 14-17 (pp. 1262-1263).** Threshold optimization overview, vector layout, training period selection, effect of iteration count.
- **Figs. 18-20 (pp. 1264-1266).** Pre/post filtering distributions and relative improvement.
- **Fig. 21 (p. 1267).** Different training months for the filter; no significant difference.

## Key findings to cite (with page numbers)

- Classical evaluation overestimates BM25F and REP by a median of 17-42% (relative) across three trackers, 100 one-year chunks each (p. 1246, p. 1253, p. 1267).
- In the single-year setups used by prior work, relative overestimation is up to 85.7% (Recall@5), 74.2% (Recall@10) and 74.5% (MAP) for BM25F, and up to 39.8%, 32.9% and 32.1% for REP (p. 1251; Table 6, p. 1252).
- Example in absolute terms: BM25F Recall@5 on Mozilla 2010 is 0.52 under classical and 0.28 under realistic evaluation (Table 6, p. 1252).
- The classical evaluation drops up to 23.5% of the duplicate queries for the same period (Mozilla 7,551 vs 10,043; Eclipse 2,918 vs 3,815; OpenOffice 3,299 vs 4,228) (Table 5, p. 1251).
- As trackers age, the share of ignored duplicates rises to 30% (Mozilla), 26% (Eclipse), 27% (OpenOffice) (p. 1254).
- Under the realistic evaluation, Recall@5 of BM25F on OpenOffice falls from 0.63 to about 0.3 as the tracker grows (p. 1255).
- Differences between classical and realistic are significant (p < 0.01) with large effect size for all trackers and metrics (pp. 1252-1253).
- Cutting the search index to the last 6-30 months causes a large drop; 48 months or more gives a significant but trivial-size drop (p. 1257).
- At least nine prior studies used the one-year setup (Table 2, p. 1248).
- Resolution-field filtering improves recall by a median of 10-22% and MAP by 7-18%, up to 60% (p. 1263).
- Recommendations: report a range of values, not one value; use the realistic evaluation (p. 1267).

## Quotable sentences

> "In general, these approaches are evaluated using data that spans a relatively short period of time (i.e., the classical evaluation). However, in this paper, we show that the classical evaluation tends to overestimate the performance of automated approaches for retrieving duplicate issue reports." (p. 1245)

> "As a result, we conclude that the reported performance of approaches for retrieving duplicate issue reports is significantly overestimated in literature." (p. 1245)

> "The only difference between the realistic evaluation and the classical evaluation is that the classical evaluation ignores the issue reports that are reported before the evaluated time period, while the realistic evaluation does not." (p. 1251)

> "The classical evaluation completely ignores up to 23.5 percent of the duplicates from the performance calculation for the same evaluated time periods." (p. 1251)

> "a single value is not sufficient to accurately report about the performance of an approach for automatically retrieving duplicate issue reports." (p. 1253)

> "Choosing a time period at the early stages of a project may lead to an unexpected high performance in contrast to later time periods." (p. 1255)

> "Our study shows that we should not simply ignore data during the evaluation of approaches for retrieving duplicate issue reports while expecting that there is no impact on the evaluated performance of these approaches." (p. 1265)

> "researchers should no longer relegate the issue by estimating performance using the classical evaluation because of the high computational costs of the realistic evaluation." (p. 1267)

(Quotes were typed from extracted text with ligatures fixed, e.g. "significantly"; check against the PDF before pasting into the paper.)

## Methodology weaknesses and things glossed over

- Two causes are mixed together. The classical setup (a) removes the hard queries (long-term duplicates) from the test set and (b) shrinks the candidate pool. The paper never separates them. A simple extra run (full index, classical query set) would have shown how much each one contributes. This matters to us because our case is closer to (b) plus index contents, not (a).
- It is not a test of temporal leakage. Both setups only search issues reported before the query. So this paper cannot be cited for "random splits or future tickets in the index inflate results". We need another source, or our own experiment, for that claim.
- Only two methods, both lexical (TF-IDF family). No learned or embedding retriever. The claim that results carry over to other methods is an argument (p. 1266), not evidence. Table 6 itself shows the inflation differs by method (BM25F on Mozilla 85.7% vs REP 39.8%), so carry-over is not guaranteed.
- The 100 one-year chunks overlap heavily (a chunk can start on any day, p. 1252). They are not independent samples, so the p-values and effect sizes are stronger than the data justifies.
- The test is called a "paired Mann-Whitney U" (p. 1252). Mann-Whitney is an unpaired test; the paired version is Wilcoxon signed-rank. It is unclear which was run.
- The kurtosis reading is weak. Kurtosis describes peak and tails, not spread. No standard deviation, IQR or confidence interval is given in the text, even though the paper recommends reporting confidence intervals.
- "MAP" here is the mean of 1/rank of the single master, which is mean reciprocal rank. The denominator Q is described as the number of "accurately-found" duplicates (p. 1250), so misses beyond rank 1,000 may be left out of the mean. Not clear.
- The headline "17-42%" is a range of medians read from Fig. 6. The text never says which tracker, method and metric give 17 and which give 42.
- Abstract and body do not fully agree on the RQ3 numbers: "7-21.5" (p. 1245), "10-22" for recall (p. 1263), "10-21.5" (p. 1264). Small, but shows loose reporting.
- Ground truth is developer DUPLICATE labels. Missed duplicates (never marked) are invisible, and this affects both evaluations.
- Non-duplicate queries are never scored (p. 1250). A real system also has to handle new issues with no match. This is exactly our "novel incident" case, and the paper offers nothing for it.
- All Bugzilla, all open source (p. 1265). No Jira, no industrial data.
- RQ3 gain is measured on the same 100 chunks, with the filter tuned per chunk by a genetic algorithm on the 2 months before the test data. The setup is time-safe, but the cost of re-tuning per period is not discussed.
- The replication package URL is a university page (p. 1250). I could not check if it is still online.

## Open questions the paper leaves

- How much of the inflation comes from dropping hard queries and how much from the smaller index? We could answer this on our data with a 2x2 design (query set: all vs short-gap only; index: full history vs window).
- Does the inflation hold for dense or LLM-based retrievers? We can test this with our retriever panel.
- Does the setup change which method wins, not only the scores? Table 6 hints that gaps between methods change. We can report rank changes across setups.
- What happens with true temporal leakage (index contains tickets created or resolved after the query)? Not studied here. This is the gap our measurement study could fill.
- Does it hold for Jira and for incident tickets instead of bug reports? The authors ask for this (p. 1265).
- How should queries with no correct past ticket be scored? Not addressed.
- What is the right definition of "realistic"? The authors ask future work to define it better (p. 1246). For incident memory we can add: only tickets resolved before the query time are visible, with their fields as they were at that time.

## How we can use it

- **Related-work sentence (draft):** "Evaluation design can change retrieval results substantially: for duplicate issue retrieval, restricting the searchable history to a one-year window, as nine earlier studies did, overestimated Recall@5, Recall@10 and MAP by a median of 17-42% and by up to 85.7% in a single year, compared with searching all issues that existed at report time (Rakha et al., 2018)." A second sentence for our gap: "That study kept time order in both setups and used lexical retrievers on Bugzilla; the effect of time order itself, and of the same design choices on incident-ticket memory, has not been measured."
- **Method to borrow:**
  - Same queries, same tuned model, only the searchable set changes. Report absolute and relative overestimation with their Eq. 3 (p. 1251).
  - Many time slices over the whole history instead of one period; report the distribution, not one number (p. 1253).
  - Plot the metric against corpus size or age to show that retrieval gets harder as memory grows (Fig. 9 idea, p. 1255).
  - Read ticket fields as they were at query time, from the history (p. 1260). We should do the same for resolution and root-cause fields.
  - Index-window ablation (n months) as a cheap memory-size experiment (RQ2).
- **Compare with our results:** if we run our retrievers with (i) full prior history, (ii) a short window, (iii) a non-time-ordered index, we can put our inflation next to their 17-42% median and 85.7% maximum. Their numbers are for (ii) vs (i) only.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): supports framing (b), a benchmark-validity study. A TSE paper built on one evaluation flaw with two old methods was accepted; a similar study for incident memory with time order and modern retrievers is a clear extension.
  - R3.13 (replicability): gives a template (multiple time slices, ranges, replication package) and a cited reason to report distributions.
  - R1.1 (usefulness of retrieved incidents): indirect. It shows reported retrieval quality can be far above what a triager would get in practice, which is a reason to check usefulness under a realistic setup.
  - R2.3 (hard negatives): indirect. Their result that a larger index lowers Recall@5 (0.63 to about 0.3) shows that more competing candidates make retrieval harder. It says nothing about engineer-judged negatives.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about text retrieval over bug reports and has no telemetry, tracing or LLM content. The only indirect link is the evaluation lesson: any agent that looks up past incidents for a trace or log window should be scored against the full history available at that time.

## To verify

- Figures 2-21 are not in the extracted text. Any value that exists only in a figure (per-tracker medians behind "17-42%", Fig. 9 curves, Fig. 10 day distribution, Figs. 11-13) could not be read. Check the PDF before citing anything beyond the numbers given in the body text.
- Table 4 column positions were lost; my reading (master in previous data = not counted by classical) follows the text on p. 1251. Check against the PDF.
- Table 7: bold marks lost and some cells were run together ("3.792.03", "2.473.42", "7.20 8.452.87"). My split: BM25F MAP = 3.79, 2.03, 2.47, 3.42, 3.18, 4.36; REP Recall@5 = 2.45, 2.01, 7.20, 8.45, 2.87, 2.84. Check.
- Eq. 5 and the formula cells of Table 8 are garbled. The form threshold = t / rank^r is my reconstruction, checked against Table 8 values (3108.73 / 2^4.54 = 133.6).
- Section 4.3 list of tuning sizes is garbled ("10, 50, 100, 200, 1,000, 25, 50 and 100 percent"). Check the exact sizes.
- "n=1" on p. 1257 is almost certainly "n = infinity". Check.
- Quotes were retyped from extraction with ligatures repaired. Check wording against the PDF.
- Whether the replication package URL still works was not checked.
- Year for citing: issue date is December 2018, online 20 Sept. 2017. I used 2018; the file name and search hint use 2017. Pick one style and keep it.
