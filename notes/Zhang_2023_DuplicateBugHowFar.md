# Duplicate Bug Report Detection: How Far Are We? (Zhang et al.)

## Citation

- **APA:** Zhang, T., Han, D., Vinayakarao, V., Irsan, I. C., Xu, B., Thung, F., Lo, D., & Jiang, L. (2023). Duplicate bug report detection: How far are we? *ACM Transactions on Software Engineering and Methodology*. https://doi.org/10.1145/3576042 {venue, year and DOI come from the search hint, not from the file. Volume, issue, article number: empty, to verify.}
- **In-text:** (Zhang et al., 2023)
- **PDF:** `referenced-research-papers/Zhang_2023_DuplicateBugHowFar.pdf`
- **Version:** arXiv preprint (arXiv 2212.00548 per the search hint). The file still carries the ACM template placeholder header "J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2018" and placeholder DOI 10.1145/1122445.1122456 (p. 1). These are NOT the real venue or DOI. Page numbers below are pages 1-32 of this arXiv file and will differ from the TOSEM layout.
- **Cite key:** zhang2023duplicate

```bibtex
@article{zhang2023duplicate,
  author  = {Zhang, Ting and Han, DongGyun and Vinayakarao, Venkatesh and Irsan, Ivana Clairine and Xu, Bowen and Thung, Ferdian and Lo, David and Jiang, Lingxiao},
  title   = {Duplicate Bug Report Detection: How Far Are We?},
  journal = {ACM Transactions on Software Engineering and Methodology},
  year    = {2023},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {10.1145/3576042}
}
```

Authors are exact from p. 1. Journal, year and DOI are from the search hint only (see "To verify").

## Why it matters for our paper (2–4 lines)

This is the closest published example of framing (b): a benchmark-validity study of "retrieve an earlier issue for a new report". It shows with statistics that two benchmark choices (how old the data is, which issue tracker) change the scores, and that a 2011 BM25F-style method (REP) beats recent deep models on most projects. It includes two Apache Jira projects, uses a time-ordered split, and compares against tools used in practice. We can use it in the intro, related work, and to justify our evaluation protocol (N.1, R2.3, R3.13).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study + new benchmark |
| Data source | Bugzilla (Eclipse, Mozilla), Jira (Apache Hadoop group, Spark), GitHub (Kibana, VSCode) (p. 9) |
| Scope (country, system, domain) | Open-source issue trackers; duplicate bug report detection (DBRD) as ranking |
| Period | Recent: 1 Jan 2018 to 31 Dec 2020. Old: 1 Jan 2012 to 31 Dec 2014. Crawled June 2021 (p. 9) |
| Sample size (N, unit) | Recent benchmark: 6 projects, 9,579 to 193,587 bug reports each; duplicates 2.7% to 10.4% (Table 4, p. 12) |
| Main method | Re-run 5 research tools (REP, Siamese Pair, SABD, HINDBR, DC-CNN) and 2 industry tools (Bugzilla Full-Text Search, VSCodeBot) under one ranking protocol; Mann-Whitney U + Cliff's delta for the bias tests |
| Evaluation (metric, baseline) | Recall Rate@k (RR@k), k = 1..10; chronological split (2 years train, 1 year test); one-year candidate window (pp. 11-12, 14-15) |
| Main finding (one line, with number) | REP (2011, BM25F-based) beats the best deep model SABD by 22.3% RR@10 on average over 6 projects (p. 18); age and tracker type change results significantly, field state does not (p. 16) |

## Section-by-section notes

### Abstract (p. 1)

- Many DBRD methods exist in research; industry uses other tools; they were never compared on the same data.
- Three steps: (1) test which biases in old benchmarks matter, (2) build a new benchmark without those biases, (3) compare research tools with each other and with tools used at Mozilla and VSCode.
- Results in words: data age and tracker choice "cause a significant difference"; a simpler technique wins on most projects; a simple tool already used in practice is comparable to a recent research tool.

### 1. Introduction (pp. 1-3)

- Motivation: the latest comparison (Rodrigues et al., the SABD paper) used only old Bugzilla data, where "the latest data used belongs to the year 2008" (p. 2). Two newer tools (HINDBR, DC-CNN) were never compared with it, and none were compared with industry tools.
- Three possible biases (p. 2):
  - **Age bias.** Most work uses the Lazar et al. dataset: four Bugzilla projects (Eclipse, Mozilla, Netbeans, OpenOffice), reports from July 1998 to January 2014.
  - **State bias.** Fields such as summary, version, priority change during a report's life. Most studies use the latest field values at crawl time, not the values at submission time. This is a form of leakage from the future.
  - **ITS bias.** Tools are tested on Bugzilla only. Jira and GitHub have different fields.
- RQ1: how much do these biases matter? RQ2: how do the research tools do on recent data from several trackers? RQ3: research tools vs tools in practice? (pp. 2-3)
- Headline answers (pp. 2-3):
  - Age and ITS bias: significant (p < 0.01 as written here) with large effect size "for all but one case". State bias: not significant (p > 0.05) in all cases.
  - REP "can outperform the recently proposed more advanced and sophisticated models based on deep learning by 22.3% on average" in RR@10.
  - Bugzilla Full-Text Search (FTS) beats the second-best technique on one project by 7.6% RR@10. The best research tool still beats FTS by 22.1% to 62.7% RR@10.
  - VSCodeBot is better than most tools; the two best research tools beat it by 7.6% and 9.8% RR@5.
- Contributions: bias study, new benchmark (three years of recent reports from six projects), comparative study. Replication package: github.com/soarsmu/TOSEM-DBRD (p. 3).

### 2. Background (pp. 4-8)

- **2.1 Trackers (pp. 4-5).** Bugzilla: form with many categorical fields; a duplicate is marked with resolution = DUPLICATE plus a `dup_id`. Jira: similar form, but no Severity and no Product field; duplicates are recorded with issue links ("duplicates", "is duplicated by") and the resolution field. GitHub: no fixed categorical fields; duplicates are marked in comments or labels. Table 1 (p. 4) shows one example per tracker, including HIVE-21207 for Jira.
- **2.2 DBRD in practice (pp. 5-6).** Two use cases. Pre-submission: suggest existing reports while the user types (Mozilla Bugzilla; Fig. 1). Speed matters. Post-submission: a bot posts candidate duplicates after the issue is created (VSCodeBot; Fig. 2 shows five suggestions on issue 75817). Accuracy matters more, and it can run in batch.
- **2.3 DBRD in research (pp. 7-8).** Five tools (Table 2, p. 7):
  - REP (2011): BM25F-ext on summary and description (unigrams and bigrams) plus 5 categorical features, combined linearly. 19 parameters tuned by gradient descent on triples (query, duplicate, non-duplicate).
  - Siamese Pair (2017): bi-LSTM for summary, CNN for description, feed-forward net for categorical fields; cosine similarity.
  - SABD (2020): two sub-networks (categorical, textual with soft-attention alignment) and a classifier on the pair.
  - HINDBR (2020): heterogeneous information network embeddings + RNN on text; the authors use the text-only variant because it scored better (p. 8).
  - DC-CNN (2020): pair as a dual-channel matrix fed to a CNN.
- Key protocol decision (p. 8): REP, SABD, Siamese Pair were built for ranking. HINDBR and DC-CNN were originally evaluated as pair classification. The authors follow Rodrigues et al., who say classification is unrealistic because a real query faces a much larger set of negatives, and so it overestimates performance. Everything here is evaluated as ranking.

### 3. Data collection methodology (pp. 8-12)

- **3.1 Projects and time ranges (p. 9).**
  - Bugzilla: Eclipse and Mozilla (the two largest in Lazar et al.).
  - Jira: Hadoop and Spark, following Xie et al. "Hadoop" here is a group of Apache Jira projects: Hadoop Common, HDFS, MapReduce, YARN, HBase, Hive, Hadoop Development Tools.
  - GitHub: from GHTorrent (update of 6 March 2021), the five repos with the most issues; VSCode and Kibana had the most duplicates in 2018-2020.
  - Old = 2012-2014, recent = 2018-2020. Both are after Bugzilla added its duplicate-suggestion feature in 2011, so the comparison is about age and not about that feature. The gap is 6 years; the authors argue a longer gap would show a stronger effect (this is an argument, not a measurement).
  - Crawled in June 2021 through the XML export API (Bugzilla, Jira) and GraphQL (GitHub).
- **3.2 Filtering (pp. 9-10).** Only closed or resolved reports are kept. The rule differs per tracker (Bugzilla: status or one of seven resolutions; Jira: status resolved or closed; GitHub: state closed).
- **3.3 Ground truth (p. 10).** Bugzilla: `dup_id`. Jira: "duplicates" / "is duplicated by" links. GitHub: a regular expression over comments ("Duplicate of #N" and variants). Manual check of 384 sampled pairs per GitHub project by two authors: 3 wrong for Kibana, 21 wrong for VSCode, so at least 94.5% correct. False negatives (unmarked duplicates) were not checked for any tracker.
- **3.4 Fields (pp. 10-11).** Table 3 lists which fields each tool uses. Jira has no product or severity; missing values are empty strings. GitHub gives text only.
- **3.5 Cleaning and protocol (pp. 11-12).** This is the part most useful for us.
  - Buckets: a bucket is a set of mutual duplicates. The first submitted report is the master. If the true master is before the start of the time range, the oldest in-range report becomes the new master. So the count of duplicates in the dataset is lower than the count of reports resolved as duplicate.
  - Text pre-processing: remove punctuation, lower-case, remove numbers, remove stop words, stem, remove single characters.
  - **Time-ordered split:** sort all reports by time; first two years for training (and validation), last year for testing.
  - **One-year search window:** for each duplicate in the test year, candidates are all reports submitted within one year. Justified by Rodrigues et al., who found similar results with a three-year window.
  - **Training negatives:** each tool keeps its original recipe. REP: 30 non-duplicate pairs per duplicate pair. Siamese Pair and SABD: 1 to 1. HINDBR and DC-CNN: 4 to 1. Positive pairs are the same for all: any two training reports in the same bucket.
  - Validation: SABD and Siamese Pair use the last 5% of training data; HINDBR 20% and DC-CNN 10% of training pairs.
- Table 4 (p. 12) gives the dataset statistics (see tables section). Order by size and by duplicate rate: Jira < GitHub < Bugzilla.

### 4. Empirical settings (pp. 12-16)

- **RQ1 design (pp. 12-13).** Three tools (REP, Siamese Pair, SABD). Age: Mozilla and Eclipse, old vs recent. State: Mozilla and Eclipse 2018-2020, initial vs latest field values, rebuilt from the change history (description cannot be changed, so it is not recovered). ITS: Bugzilla vs Jira and Bugzilla vs GitHub, 2018-2020. One variable changed at a time.
- **RQ2 design (p. 13).** Adds DC-CNN and HINDBR. For each test report, pair it with every candidate in the one-year window, use the classifier probability as the ranking score, break ties by ascending report id.
- **RQ3 design (pp. 13-14).** FTS: the authors read the Bugzilla source code. It runs SQL full-text queries on the summary only. Mozilla uses the OR variant (inferred by trying queries). VSCodeBot is closed source, so its real past recommendations are used: 11,808 of 62,092 VSCode reports got recommendations, at most five each (Table 7).
- **4.2 Metric (pp. 14-16).** RR@k = n_k / m, where m is the number of duplicate reports in the test set and n_k is how many of them have their bucket in the top k. Only duplicate reports are queries. The score of a bucket is the highest score of any report in it, so finding any earlier member of the bucket counts as a hit. MAP is not used because developers rarely look past 10 results; they cite a fault-localization survey where close to 98% would not inspect more than ten items, and VSCodeBot's cap of 5.

### 5. Empirical results and analyses (pp. 16-21)

- **RQ1 (p. 16, Table 8 on p. 18).** Mann-Whitney U per tool-project pair, Cliff's delta, Bonferroni for six tests so alpha = 0.0083. Only the test results are in the paper; the raw RR@k values for old vs recent are in the online appendix.
  - Age: p < 0.0083 with large effect in 5 of 6 cases. The exception is SABD on Mozilla (p = 0.012, |d| = 0.66).
  - State: no case significant (p from 0.063 to 0.315).
  - ITS: the text says p < 0.0083 "for all approaches". Table 8 shows REP on Jira at p = 0.056 with a medium effect (0.36). So for REP, Bugzilla vs Jira is not significant. The other five cases are p < 0.001 with large effects.
- **RQ2 (pp. 16-20).** Fig. 5 (curves, not recoverable from text) shows RR@k for all tools on six projects.
  - REP is best everywhere "except for Mozilla and VSCode" (p. 18). A few lines later the paper says REP "is the winner in 5 out of the 6 datasets" (p. 18) and loses only on VSCode (p. 19). These two statements disagree about Mozilla.
  - REP beats SABD by 22.3% RR@10 on average over the six projects (p. 18).
  - On the two largest projects SABD is comparable to REP, and on VSCode SABD wins by 9% RR@10 (p. 18).
  - Component analysis on Eclipse (Table 10, p. 19): removing text fields hurts much more than removing categorical fields. Text states "at most 4%" drop for categorical and "at most 21%" for text.
  - Implications (p. 19): at k = 5 the best tool reaches RR@5 of 0.4 to 0.6. So in 40-60% of cases the right earlier report is not in the top five. With 2.7% to 10% duplicates, such a tool "can help eliminate at most 6% duplicate BRs of all the BRs".
  - Four observations (pp. 19-20): REP transfers across trackers (similar on Kibana and Mozilla although Mozilla has 11 times more reports and nearly 4 times the duplicate rate); SABD and Siamese Pair do better on Bugzilla than on Jira or GitHub; deep models need more training data; no tool wins everywhere. All tools are relatively poor on VSCode.
  - Fig. 6: Venn diagrams of successful predictions, REP vs each other tool. Each tool finds some duplicates REP misses. Counts are not recoverable from the text.
- **RQ3 (pp. 20-21).**
  - FTS beats HINDBR and DC-CNN on all six projects, beats Siamese Pair on four of six, and is similar to SABD on three of six. It is worse than REP on all projects. REP beats FTS by 22.1% to 62.7% RR@10 (p. 20), 46.1% on average (p. 21).
  - VSCodeBot (Fig. 7, k = 1..5): REP and SABD beat it at RR@5; Siamese Pair is similar; FTS is worse. Best research tool is +9.8% RR@5 (p. 21).
  - Reading: FTS works on exact word match in titles, so many duplicates share title words. This fails on VSCode.

### 6. Discussion (pp. 21-27)

- **6.1 Bias in another tracker (pp. 21-22, Table 11).** Age bias could only be tested on Hadoop for Jira, because Spark started 18 Dec 2013, VSCode 14 Oct 2015 and Kibana 6 Feb 2013. On Hadoop: REP p = 0.65 (negligible effect 0.13), Siamese Pair p < 0.001 (0.98), SABD p = 0.013 (0.67). State bias on Hadoop and Spark (using the Montgomery et al. public Jira dataset, states recovered to the end of the submission day): no p-value below 0.0083; the lowest is SABD on Spark, p = 0.043. GitHub state bias not tested because history can be deleted.
- **6.2 Old data (p. 23, Fig. 8).** On Eclipse-old and Mozilla-old, REP and SABD are still the best, Siamese Pair third, FTS beats HINDBR and DC-CNN. So the ranking of tools is stable across age, even though the scores change. All tools score lower on Mozilla-old, which is the bigger dataset.
- **6.3 Failure analysis (pp. 23-24).** Reports missed in all five runs (top 10) by REP, SABD and Siamese Pair on Mozilla, Hadoop and VSCode; 50 sampled. Three causes: (1) short or incomplete description (URLs, screenshots, text split into comments); (2) tools treat the description as flat text and do not separate steps, system info, code, logs, backtraces, images; (3) different failures with the same underlying fault, e.g. HBASE-24609 and HBASE-24608. No counts per cause are given.
- **6.4 Lessons learned (pp. 24-27).**
  - Consider age and ITS bias in DBRD and in other bug-report tasks (localization, severity, triage).
  - Use FTS and REP as baselines.
  - Deep learning pays off only on very large trackers (tens of thousands of reports over a few years).
  - Training-size control (Table 12, p. 25): pairs were down-sampled so both sides of each comparison train on the same number of pairs (e.g. Eclipse old 8,668 pairs down to 3,342). The authors say the main message holds.
  - Compare with industry tools.
  - Efficiency (Table 13, p. 26): on Mozilla, REP takes 0.25 s per prediction, SABD 12.63 s, DC-CNN 16.64 s. A response above 1 second breaks the user's flow.
  - Suggested speed fix: filter candidates with a cheap method such as BM25 first, then run the expensive model (p. 26). This is the retrieve-then-rerank idea.
  - Use comments; parse the description into parts; use other resources such as the code base for same-fault-different-failure duplicates (pp. 26-27).

### 7. Threats to validity (pp. 27-28)

- Internal: used original replication packages and reproduced the original numbers on the original datasets. FTS re-implemented from Bugzilla source, without its speed optimizations. Labels trusted as developers wrote them. GitHub regex accuracy 99.2% (Kibana) and 94.5% (VSCode). Deep model results vary between runs, and hyper-parameters may not be optimal. FTS duplicate-suggestion code was last changed 11 Feb 2014 (p. 27).
- External: three trackers, two projects each. Only two non-deep methods (REP and FTS); among non-deep research methods only REP is open source.
- Construct: RR@k only.

### 8. Related work (pp. 28-29)

- Runeson et al. (vector space model), Wang et al. (adds execution information such as stack traces, but few reports have it), Sun et al. (SVM).
- Zou et al. surveyed 327 practitioners; DBRD is among the top-3 most valued automated bug-report techniques (p. 28).
- Rakha et al.: after Bugzilla's 2011 just-in-time suggestion feature, duplicates are less textually similar and take longer to identify, and earlier results change on post-2011 data (pp. 28-29).
- Tu et al.: field values change over time and some tools train on data from the future; they tested only REP on Mozilla and Eclipse (p. 29).

### 9. Conclusion and future work (p. 29)

- Recommendations: evaluate on recent data; include GitHub because existing tools do worse there than on Bugzilla and Jira; use FTS and REP as strong baselines.
- Future work: more trackers (Android Issue Tracker), use screenshots and other non-text content, real-time DBRD.

### Appendices

None in this file. The references end on p. 32.

## Tables and figures explained

- **Table 1 (p. 4).** One example report per tracker. Shows that the three trackers record duplicates differently (field, link, comment). Meaning: ground truth extraction is a different procedure per tracker, so label quality may differ per tracker.
- **Table 2 (p. 7), Table 3 (p. 11).** What each tool uses. Only REP uses "type". DC-CNN uses no priority or severity. Meaning: on Jira and GitHub, several inputs the tools were designed for are empty.
- **Table 4 (p. 12).** Recent benchmark, whole 3 years.

  | Tracker | Project | Reports | Duplicates | Masters | Avg / max bucket |
  | --- | --- | --- | --- | --- | --- |
  | Bugzilla | Eclipse | 27,583 | 1,447 (5.2%) | 959 | 2.5 / 19 |
  | Bugzilla | Mozilla | 193,587 | 20,189 (10.4%) | 10,702 | 2.9 / 151 |
  | Jira | Hadoop | 14,016 | 377 (2.7%) | 336 | 2.1 / 6 |
  | Jira | Spark | 9,579 | 354 (3.7%) | 290 | 2.2 / 14 |
  | GitHub | Kibana | 17,016 | 470 (2.8%) | 388 | 2.2 / 9 |
  | GitHub | VSCode | 62,092 | 4,386 (7%) | 2,342 | 2.9 / 51 |

  Meaning: a marked duplicate exists for only about 3% to 10% of reports. On Jira it is the rarest (2.7% and 3.7%) and buckets are small (about 2 reports). For an "incident memory" study this is the base rate of "an earlier matching issue exists" under the strictest definition (explicit duplicate link).
- **Table 5 (p. 13).** Old vs recent. Mozilla old: 338,155 reports, 9.9% duplicates, 21,554 masters. Mozilla recent: 193,587, 10.4%, 10,702 masters. Eclipse old: 74,376, 7.7%, 3,254 masters. Eclipse recent: 27,583, 5.2%, 959 masters. Test-year duplicate rate for Eclipse falls from 12.1% (old) to 6.5% (recent). Meaning: old and recent differ in size and in duplicate rate, not only in date. So "age" in this paper bundles several changes together.
- **Table 6 (p. 13).** Share of 2018-2020 reports whose field changed after submission. Eclipse: summary 10.8%, product 7.8%, component 11.7%, priority 1.2%, severity 5.6%, version 8.6%. Mozilla: summary 11.8%, product 21.4%, component 24.5%, priority 24.5%, severity 5.4%, version 4.2%. Meaning: up to a quarter of reports have a changed categorical field, yet this does not change the scores significantly. This fits Table 10: categorical fields matter little.
- **Table 7 (p. 14).** VSCodeBot recommendations per issue: 5,016 issues got 1; 2,006 got 2; 1,158 got 3; 730 got 4; 2,898 got 5; total 11,808.
- **Table 8 (p. 18).** p-values and |d| per bias, tool and project.
  - Age: REP Eclipse 0.003 / 0.78; REP Mozilla 0.005 / 0.72; Siamese Eclipse < 0.001 / 1; Siamese Mozilla 0.003 / 0.76; SABD Eclipse 0.001 / 0.82; SABD Mozilla 0.012 / 0.66.
  - State: REP 0.105 / 0.44 and 0.190 / 0.36; Siamese 0.063 / 0.5 and 0.190 / 0.36; SABD 0.315 / 0.28 on both.
  - ITS: REP Jira 0.056 / 0.36; REP GitHub < 0.001 / 0.66; Siamese Jira < 0.001 / 1; Siamese GitHub < 0.001 / 0.97; SABD Jira < 0.001 / 0.97; SABD GitHub < 0.001 / 0.77.
  - Meaning: |d| = 1 means every RR@k value in one condition is above every value in the other. The simple method (REP) is the least sensitive to the tracker; the deep models are the most sensitive. State bias has medium effect sizes in several rows but is not significant, so "no impact" is too strong; "not detected" is more exact. The table does not show the direction or size of the RR difference.
- **Table 9 (p. 18).** Train and test per project. Test sets: Eclipse 7,976 (6.5% dup), Mozilla 55,701 (11.2%), Hadoop 3,740 (2.5%), Spark 2,841 (3%), Kibana 7,167 (2.6%), VSCode 21,291 (6.8%). Training duplicate pairs: Eclipse 1,725; Mozilla 35,474; Hadoop 328; Spark 414; Kibana 376; VSCode 9,008. Meaning (our arithmetic, not in the paper): the Jira test sets have only about 94 (Hadoop) and 85 (Spark) duplicate queries. One hit is then about 1 point of RR. Small differences on Jira are noise.
- **Table 10 (p. 19).** REP on Eclipse with one field emptied. RR@10: all 0.721; no description 0.573; no summary 0.613; no product 0.698; no component 0.692; no priority 0.717. RR@1: all 0.460; no description 0.327; no summary 0.350. Meaning: text carries the signal. Dropping the description costs about 15 points of RR@10; dropping priority costs 0.4 points. For a text-only Jira corpus like ours this is good news: a text-only retriever loses little.
- **Table 11 (p. 22).** Jira checks. Age on Hadoop: REP 0.65 / 0.13; Siamese < 0.001 / 0.98; SABD 0.013 / 0.67. State on Hadoop: 0.199, 0.520, 0.796. State on Spark: 0.143, 0.058, 0.043. Meaning: on the one Jira project where age could be tested, the simple method shows no age effect at all, and only one of three tools passes the corrected threshold.
- **Table 12 (p. 25).** Same tests with equal training size. Age: Eclipse REP 0.002 / 0.78, Siamese < 0.001 / 0.9, SABD 0.040 / 0.54; Mozilla REP 0.003 / 0.76, Siamese 0.002 / 0.8, SABD 0.007 / 0.7. ITS: Jira REP 0.047 / 0.37, Siamese < 0.001 / 0.81, SABD < 0.001 / 0.79; GitHub REP 0.029 / 0.41, Siamese < 0.001 / 0.93, SABD 0.010 / 0.4775. Sampled pairs (train / validation): Eclipse 3,342 / 108; Mozilla 68,396 / 2,418; Jira 626 / 26; GitHub 724 / 28. Meaning: after controlling size, the ITS effect for REP shrinks to medium, and 4 of 12 p-values are above 0.0083. The effect is robust for the deep models, weaker for REP.
- **Table 13 (p. 26).** Seconds per prediction. Mozilla: REP 0.25, Siamese 0.89, SABD 12.63, DC-CNN 16.64, HINDBR 5.80, FTS 1.74. Hadoop: REP 0.07, Siamese 0.07, SABD 0.80, DC-CNN 1.19, HINDBR 0.30, FTS 0.10. Spark: REP 0.13, Siamese 0.05, SABD 0.69, DC-CNN 1.02, HINDBR 0.28, FTS 0.08. Meaning: on the largest project REP is 50.52 times faster than SABD and 66.56 times faster than DC-CNN (p. 26), and it is also more accurate on most projects. Hardware: Xeon Gold 5218R, 252 GB RAM, one RTX 2080 Ti (11 GB) per deep model.
- **Figures 5, 7, 8 (pp. 17, 21, 22).** RR@k curves. Content is not in the extracted text. Only the numbers quoted in the prose are available. Per-project RR values are therefore missing from these notes.
- **Figure 6 (p. 20).** Venn diagrams; counts not recoverable.
- **Figures 1-4.** Screenshots and a workflow diagram; nothing numeric lost except the Figure 3/4 worked example, which is fully described in the text (pp. 15-16).

## Key findings to cite (with page numbers)

Numbers for "benchmark choices change the scores, and which method wins":

- Age of data changes RR@k significantly with large effect in 5 of 6 tool-project cases on Bugzilla (p from < 0.001 to 0.005, |d| 0.72 to 1); the exception is SABD on Mozilla, p = 0.012 (Table 8, p. 18; p. 16).
- Tracker type changes RR@k significantly in 5 of 6 cases (all p < 0.001, |d| 0.66 to 1); the exception is REP, Bugzilla vs Jira, p = 0.056, |d| = 0.36 (Table 8, p. 18).
- Field state (initial vs latest) shows no significant effect in any of 6 Bugzilla cases (p 0.063 to 0.315) (Table 8, p. 18) and none in 6 Jira cases at alpha 0.0083 (Table 11, p. 22).
- REP (2011) is the best tool on most projects and beats SABD by 22.3% RR@10 on average over six projects (p. 18).
- The winner flips with project size: on VSCode, SABD beats REP by 9% RR@10; on the two largest projects SABD and REP are comparable (p. 18).
- Bugzilla Full-Text Search, a summary-only SQL search, beats HINDBR and DC-CNN on all six projects and Siamese Pair on four of six (p. 20).
- REP beats FTS by 22.1% to 62.7% RR@10 (p. 20), 46.1% on average (p. 21).
- REP beats VSCodeBot by 9.8% RR@5 (p. 21).
- The best tool reaches RR@5 of only 0.4 to 0.6 (p. 19).
- Duplicates are 2.7% to 10.4% of reports; lowest on Jira (2.7% Hadoop, 3.7% Spark) (Table 4, p. 12).
- Text fields carry the signal: REP RR@10 on Eclipse falls from 0.721 to 0.573 without the description, and to 0.717 without priority (Table 10, p. 19).
- Deep models were originally evaluated as pair classification, which overestimates performance because a real query faces far more negatives (p. 8).
- REP is 50.52 times faster than SABD and 66.56 times faster than DC-CNN per prediction on Mozilla (p. 26).
- The ranking of tools is stable on old data: REP and SABD best, FTS above HINDBR and DC-CNN (p. 23).
- GitHub duplicate labels from a regex were 99.2% (Kibana) and 94.5% (VSCode) correct on 384 sampled pairs each (pp. 10, 27).
- On Jira (Hadoop), age has no detectable effect on REP (p = 0.65, |d| = 0.13) (Table 11, p. 22).

## Quotable sentences

Spaces were restored by hand because the text extraction removed many of them. Check wording against the PDF before quoting.

> "Surprisingly, a simpler technique outperforms recently proposed sophisticated techniques on most projects in our benchmark." (p. 1)

> "Clearly, a DBRD technique that works well on data from 10 years ago but no longer so on recent data should not be of much use to developers today." (p. 2)

> "Rodrigues et al. [43] claim that this classification setting is quite unrealistic since the real scenario presents a much larger set of negative candidates." (p. 8)

> "No one can win every battle." (p. 19)

> "Future state-of-the-art approaches need to demonstrate superior performance over these simpler techniques." (p. 24)

> "Therefore, future research should use a recent data benchmark for evaluation." (p. 29)

## Methodology weaknesses and things glossed over

- **Direction and size of the age and ITS effects are not in the paper.** Only p-values and |d| are printed; the RR@k values are in an online appendix (p. 16). The only direction clue is that all tools score lower on Mozilla-old (p. 23). We cannot say from this paper "tools are X points worse on recent data".
- **What the test samples are is not stated.** The Mann-Whitney test seems to compare RR@k values (k = 1..10, maybe times runs) between two conditions. RR@1..RR@10 of one tool are not independent, so the test is weak evidence and |d| = 1 is easy to reach when two curves do not cross.
- **Text and tables disagree in several places.** (a) ITS: text says significant "for all approaches" (p. 16) but REP on Jira is p = 0.056 (Table 8). (b) REP wins "except for Mozilla and VSCode" vs "5 out of the 6" (p. 18). (c) Intro uses thresholds 0.01 / 0.05 (p. 2), results use 0.0083 (p. 16). (d) Table 5 gives 60,498 training duplicate pairs for Mozilla recent; Table 9 gives 35,474 for the same cell, which is the Mozilla old value in Table 5. (e) Table 12: the sentence about its p-values is broken ("are all cases", p. 25), and 4 of its 12 p-values are above 0.0083. (f) The text lists severity in the REP ablation (p. 19), but Table 10 has no severity column and Table 3 says REP does not use severity.
- **Ablation percentages do not match Table 10.** Text says at most 21% drop for text fields and at most 4% for categorical (p. 19). From Table 10 the largest text drop is 16 points (k = 7) or 29% relative (k = 1). Also, removing component gives a higher RR@2 (0.554) than all fields (0.544), so "best when all information is present" is not exactly true.
- **"Age" is confounded.** Old and recent sets differ in size, duplicate rate and number of buckets (Table 5). Table 12 controls training-pair count only, not the candidate pool size or the duplicate rate at test time.
- **"ITS" is confounded with project.** Two projects per tracker, different domains, sizes and duplicate rates. The effect could be project, community or size and not the tracker. "Jira" means only Apache big-data projects.
- **Relative or absolute percentages?** "22.3%", "9%", "22.1% to 62.7%" are not defined as relative change or percentage points. The size of 62.7% suggests relative. Not stated.
- **Only duplicates are queries.** m counts only duplicate reports (p. 15). The tools are never tested on the 90-97% of reports that have no duplicate, so there is no measure of false alarms or of "nothing relevant exists". For a triage tool this is the common case.
- **One-year window and re-mastering can remove true answers.** It is not said what happens to a test duplicate whose earlier bucket members are all more than one year old. Re-mastering inside the 3-year range (p. 11) also drops duplicates of older reports, so the duplicate rate is a lower bound.
- **Label noise.** Unmarked duplicates count as negatives in every tracker; never measured (pp. 10, 27). GitHub labels have up to 5.5% false positives in the sample.
- **Tiny Jira test sets.** About 85 to 94 duplicate queries per Jira project (our arithmetic from Table 9). No confidence intervals anywhere.
- **Run-to-run variance not reported.** "Five runs" appears only in the failure analysis (p. 23). Deep model variance is admitted (p. 27) but no standard deviations are given.
- **Unequal tuning.** Deep models use hyper-parameters "that may not be optimal" (p. 27) and are trained on two years of data only. REP has 19 parameters fitted per project. The simple-wins result could partly come from this.
- **No pre-trained language models.** No BERT-style encoder and no LLM. The "simple beats deep" claim covers 2017-2020 task-specific networks only.
- **VSCodeBot comparison is on a selected subset.** Only reports where the bot made a recommendation and that are true duplicates in the test set (p. 20). The bot may have been tuned to answer only when confident, and its candidate pool at the time is unknown. The subset size is not given.
- **Failure analysis is thin.** 50 samples, no counts per cause, unclear if 50 in total or per dataset (p. 23).
- **FTS re-implementation.** Variant used by Mozilla was inferred by trial (p. 14).

## Open questions the paper leaves

- Do age and tracker effects hold on many Jira projects, not two? On Hadoop the simple method showed no age effect. — Yes, our 27-project Jira study can test this directly.
- Do results change with the search window (all history vs one year vs shorter)? The paper relies on Rodrigues et al. for this. — We can vary the window on time-ordered memory.
- How do tools behave when no earlier matching issue exists (the 90-97% case)? — We can add no-match queries and measure false alarms or abstention.
- Do pre-trained encoders, hybrid BM25 + dense, or LLM re-rankers change the "simple wins" result? — We already run BM25, bi-encoder and hybrid RRF; we can report this on the same protocol.
- What about weaker relations than "duplicate" (related, caused by, same root cause)? The paper names "different failures with the same underlying fault" as the hard case (p. 24). — This is exactly incident memory; Jira link types let us test it.
- Does retrieving the earlier report help the downstream task (faster fix, correct root cause)? The paper measures retrieval only. — This is our framing (a).
- Does state bias matter for text-heavy changes (edited descriptions, comments added later)? Only field values were tested; description edits were not recovered. — We can freeze issue text at creation time.
- How large is the unmarked-duplicate (false negative) rate? — Engineer-judged hard negatives (R2.3) would measure it.
- How much do scores vary across seeds and across evaluation years? — We can report multiple runs and rolling time splits.

## How we can use it

- **Related-work sentence (draft):** "Benchmark choices change measured retrieval quality for issue reports: Zhang et al. (2023) show that data age and issue-tracker type significantly change Recall Rate@k for duplicate detection, and that a 2011 BM25F-based method (REP) beats later deep models by 22.3% RR@10 on average across six projects. Their study covers explicit duplicates only, with two Jira projects and no queries without a match."
- **Method to borrow:**
  - Chronological split and a fixed look-back window for the candidate pool (pp. 11-12).
  - Rank against the full pool, not sampled pairs (p. 8).
  - Bucket-level scoring: a hit is any earlier member of the same group (pp. 15-16).
  - Controlled comparisons, one factor at a time, with Mann-Whitney + Cliff's delta + Bonferroni (p. 16), and the training-size control (p. 25). We should also print effect direction and confidence intervals, which they do not.
  - Initial-state reconstruction from change history to avoid future leakage (p. 13); the Montgomery et al. public Jira dataset supports this (p. 22).
  - Always include a lexical baseline (BM25F / full-text search) and a tool used in practice.
  - Report seconds per query next to accuracy (Table 13).
- **Compare with our results:** Their best RR@5 is 0.4 to 0.6 on real trackers (p. 19). Our Hit@5 on synthetic data is much higher, which supports the reviewers' doubt about synthetic telemetry. Their duplicate rate on Jira (2.7% to 3.7%) is a reference for how often explicit memory exists in real Jira data.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: supports framing (b). Their gaps (two Jira projects, duplicates only, no no-match queries, no LLM-era methods, no downstream use) define what a new measurement study adds.
  - R2.3: their negatives are "everything else in the window", with unmarked duplicates counted as negatives and never checked. This is the argument for engineer-judged hard negatives.
  - R3.13: they release data and code and reuse the original packages; they also show what goes wrong without run counts and variance. We should report both.
  - Also R1.3 / R2.4 (real vs synthetic) and R3.1 / R3.12 (multiple runs) as noted above.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak but real links only:

- The failure analysis says bug descriptions often contain logs, backtraces and code that current tools treat as flat text, and that these parts should be parsed separately (p. 23). Related work notes that execution information (stack traces) helps when it is present, but few reports contain it (p. 28).
- The hardest misses are "different failures with the same underlying fault" (p. 24). Text similarity cannot link them. This is where runtime evidence (traces, metrics) could link two incidents that read differently.
- Latency per query is treated as a first-class result (Table 13, p. 26), with the retrieve-then-rerank suggestion.

No link to kernel tracing itself.

## To verify

- Venue, year, DOI (TOSEM, 2023, 10.1145/3576042), volume, issue and article number: not printed in this arXiv file. Check on the ACM page before citing. The header "J. ACM, Vol. 37, No. 4, Article 111, August 2018" is a template placeholder.
- arXiv id 2212.00548: from the search hint, not printed in the extracted text.
- Spelling of the second author: printed as "DONGGYUN HAN" in the author line and "Dong-Gyun Han" in the address line (p. 1).
- Figures 5, 6, 7, 8: content not recoverable from text. Per-project RR@k values, the Venn counts, and which project gives FTS its +7.6% over the second-best tool are unknown here. Check the PDF or the replication package.
- Direction and size of the age effect (is recent data harder or easier?): only in the online appendix at github.com/soarsmu/TOSEM-DBRD.
- Whether 22.3%, 9%, 22.1%-62.7%, 46.1%, 7.6%, 9.8% are relative improvements or percentage points.
- Which of REP / SABD has +7.6% and which has +9.8% over VSCodeBot. Answer 3 (p. 21) gives 9.8% to REP; the 7.6% for SABD is our inference.
- Table 9 vs Table 5 mismatch for Mozilla recent training duplicate pairs (35,474 vs 60,498). Check the published version.
- Table 12 layout was garbled in extraction (validation counts run into tool names: 108, 2,418, 26, 28). Values above are our reading; confirm in the PDF. Also "0.4775 (large)" for SABD on GitHub looks odd next to "0.41 (medium)".
- The "at most 21%" and "at most 4%" ablation claims (p. 19) do not match Table 10 as we read it.
- The count of duplicate test queries per Jira project (about 94 and 85) is our arithmetic from Table 9 percentages, not a number in the paper.
- Quotes had their spaces restored by hand; confirm exact wording in the PDF.
- Pages 1-32 of 32 were read from the extracted text file; the PDF itself was not opened.
