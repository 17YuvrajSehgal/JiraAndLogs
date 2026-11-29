# Potential Biases in Bug Localization: Do They Matter? (Kochhar, Tian, Lo, ASE 2014)

## Citation

- **APA:** Kochhar, P. S., Tian, Y., & Lo, D. (2014). Potential biases in bug localization: Do they matter? In *ASE '14* (Vasteras, Sweden, September 15-19, 2014). ACM. https://doi.org/10.1145/2642937.2642997 (full proceedings name and page range: to verify, not printed in the text we have)
- **In-text:** (Kochhar et al., 2014)
- **PDF:** `referenced-research-papers/Kochhar_2014_BiasesBugLocalization.pdf`
- **Version:** published (ACM copyright block on p. 1: "ASE'14, September 15-19, 2014, Vasteras, Sweden", ISBN 978-1-4503-3013-8). Page numbers in these notes are pages 1-11 of the PDF, not the proceedings page numbers.
- **Cite key:** kochhar2014biases

```bibtex
@inproceedings{kochhar2014biases,
  author    = {Kochhar, Pavneet Singh and Tian, Yuan and Lo, David},
  title     = {Potential Biases in Bug Localization: Do They Matter?},
  booktitle = {ASE '14},
  year      = {2014},
  address   = {Vasteras, Sweden},
  publisher = {ACM},
  pages     = {},
  isbn      = {978-1-4503-3013-8},
  doi       = {10.1145/2642937.2642997}
}
```

Fields left empty or short on purpose: `pages` (not in the text) and the full `booktitle` (only "ASE'14" is printed on p. 1). See "To verify".

## Why it matters for our paper (2–4 lines)

This is the original paper behind our easy/hard split. It shows that bug reports whose text already names the fixed file make a localizer look much better, and that over half of the reports are like this. It is also the main prior study of the two ground-truth problems that the newer papers raise again (not-a-bug reports, non-buggy files in fix commits). We use it in related work and in the method/threats part of a benchmark-validity study (framing b).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study |
| Data source | Herzig et al.'s manually classified issue reports (JIRA projects only), plus the projects' git history (p. 2, p. 4) |
| Scope (country, system, domain) | Three open-source Java projects from Apache: HTTPClient, Jackrabbit, Lucene-Java (p. 2) |
| Period | Not stated |
| Sample size (N, unit) | 5,591 issue reports in total (746 + 2,402 + 2,443) (p. 2). 1,191 of them are true bug reports (p. 5). Bias 2 manual sample: 350 bug reports (p. 5). Bias 3 manual sample: 100 bug reports, 498 changed files (p. 7-8) |
| Main method | Run one IR localizer (VSM with tf-idf and cosine similarity) on the data with and without each bias. Compare average precision with the Mann-Whitney-Wilcoxon test at 0.05 and Cohen's d. Fisher exact test for best vs worst reports (p. 2, p. 4, p. 6) |
| Evaluation (metric, baseline) | MAP as main metric. HIT@1 and MRR as a second check (p. 4, p. 8). The "baseline" is the same tool on the uncleaned data |
| Main finding (one line, with number) | Only Bias 2 matters: 54.16% of bug reports are fully or partly localized (398 + 247 of 1,191), and MAP on fully localized reports is 0.527-0.615 against 0.187-0.250 on not localized ones, d = 1.04-1.27 (p. 6-7) |

## Section-by-section notes

### Abstract (p. 1)

- IR-based bug localization takes the bug report text and returns a ranked list of source files. It is evaluated on reports marked as bugs, with the files changed by the fix commit as ground truth.
- Three possible biases: (1) reports marked as bugs are not real bugs; (2) the report already names the buggy files; (3) files changed in the fix commit do not contain the bug.
- Result: one bias "significantly and substantially" changes the results. The other two have "negligible or minor impact" (p. 1).

### 1. Introduction (p. 1-2)

- Motivation: past work reports that up to 80% of bug reports can be localized by looking at 5 files (p. 1, citing Saha et al. [21]). The authors ask whether the datasets behind such numbers are clean.
- Bias 1, wrongly classified reports. From Herzig et al. [12]: "About one third of all issue reports marked as bugs are not really bugs" (p. 2). The worry is that refactoring requests and similar issues touch many files, while bug fixes are more local.
- Bias 2, already localized reports. The report text already names the files with the bug. These reports "do not require bug localization approaches" and keeping them "will unfairly inflate the effectiveness results" (p. 2).
- Bias 3, incorrect ground truth files. From Kawrykow and Robillard [14]: many changes are non-essential (cosmetic). More ground-truth files means a higher chance that the tool hits one of them (p. 2).
- Research questions (p. 2): RQ1 effect of wrongly classified reports; RQ2 effect of localized reports; RQ3 effect of wrongly identified ground truth files.
- RQ1 was partly answered in their MSR 2014 short paper [15]. Here they redo it per project and add Cohen's d. RQ2 and RQ3 are new (p. 2).
- Data choice: only JIRA projects from Herzig's dataset, because Bugzilla reports are poorly linked to commits and JIRA reports are well linked (p. 2).
- Four contributions (p. 2): extended Bias 1 study; manual plus automatic labelling of localized / partially localized / non-localized reports; manual check of ground-truth files; a released clean dataset.

### 2. Bug Localization: A Primer (p. 3-4)

- 2.1 General framework. Code files are turned into bags of words from comments, identifiers and string literals. Punctuation, numbers, English stop words and language keywords are removed, then Porter stemming is applied. The bug report summary and description get the same treatment (p. 3).
- Retrieval uses the Vector Space Model with tf-idf weights and cosine similarity (Equations 1 and 2, p. 3). They pick VSM because it is the base of many newer tools and beat other models in Rao and Kak [20] (p. 3).
- 2.2 Ground truth. The issue id is searched in commit logs. Every file touched by a matching commit is a ground-truth file. The authors call this "automated yet imperfect" (p. 4).
- 2.3 Metric. Average precision per report, then MAP as the mean over reports (Equations 3 and 4, p. 4).

### 3. Bias 1: Report Misclassification (p. 4-5)

- Method (p. 4). Download reports from JIRA. Map issue ids to git commits. Check out the code before the fix. Two sets: "Reported" (marked as bug in the tracker) and "Actual" (true bugs by Herzig's manual labels). Actual is a subset of Reported.
- Test: Mann-Whitney U at 0.05 on average precision. Cohen's d with these bands: below 0.2 trivial, 0.2-0.5 small, 0.5-0.8 medium, 0.8-1.3 large, 1.3 and above very large (p. 4).
- Result (Table 3, p. 4). MAP changes by -2.33%, +12.25%, +6.98% when moving from Reported to Actual. d is 0.13, 0.06, 0.04. Only Jackrabbit is statistically significant, and its effect size is still trivial (p. 5).
- Misclassification types (Table 4, p. 5). They remove one type at a time (13 Herzig categories). Removing TEST-labelled-as-BUG moves overall MAP the most (0.312 to 0.334). Removing IMPROVEMENT-labelled-as-BUG is second (0.312 to 0.307).
- Boxed conclusion: Bias 1 is significant for one of three projects, but the effect is negligible, d below 0.2 (p. 5).
- How common: this paper gives no count of misclassified reports for its own three projects. It only repeats Herzig's figures: "about one third" (p. 2) and 33.8% of about 7,000 sampled reports (p. 10).

### 4. Bias 2: Localized Bug Reports (p. 5-7)

- Motivation (p. 5). For a localized report the only work left is to fix the named files. Past studies did not separate these reports.
- Definitions (Table 5, p. 5):
  - Fully localized: all files containing the bug are explicitly named in the report.
  - Partially localized: some of the buggy files are named.
  - Not localized: none of the buggy files is named.
- Step 1, manual labels (p. 5). 350 reports picked at random from the 1,191 true bug reports. The authors read summary and description and compare with the files changed by the fix. Examples: HTTPCLIENT-1078 (fully), JCR-814 (partially), LUCENE-3721 (not) in Tables 6-8 (p. 5-6).
- Step 2, automatic labels (p. 6). Tokenize summary and description. For each ground-truth file, check whether its name without the extension appears as a token. All names present means fully, some means partially, none means not. On the 350 manual labels "its accuracy is close to 100%" (p. 6). No exact figure is given.
- Step 3 (p. 6). Run the VSM tool separately on the three groups.
- Step 4 (p. 6). Mann-Whitney-Wilcoxon at 5% and Cohen's d on average precision. Second analysis: Fisher exact test on the category mix in the best and worst reports.
- How common (Table 9, p. 6). Of 1,191 bug reports: 398 fully (33.41%), 247 partially (20.74%, my sum of 28 + 132 + 87), 546 not (45.84%). The paper states "Over 50% of the bug reports are either fully or partially localized" (p. 6); the exact figure from the table is 54.16%.
- Effect on MAP (Table 10, p. 6). Fully: 0.615 / 0.560 / 0.527. Partially: 0.349 / 0.373 / 0.338. Not: 0.250 / 0.187 / 0.197 (HTTPClient / Jackrabbit / Lucene-Java).
- Tests (Table 11, p. 7). All nine pairwise comparisons have p below 0.05. Fully vs not has d = 1.27, 1.14, 1.04, all "large".
- Best vs worst (Table 12, p. 7). Top and bottom 25% of reports by average precision. 50 reports sampled from each quartile for Jackrabbit and Lucene-Java, 25 for HTTPClient because it has fewer than 100 bug reports. Fisher p = 0.0041, 2.807e-13, 8.724e-05.
- Boxed conclusion: Bias 2 "significantly and substantially impacts bug localization results" (p. 7).

### 5. Bias 3: Non-Buggy Files (p. 7-8)

- Method (p. 7). Pick 100 bug reports at random from the not localized ones. For every file changed by the fix commits, read the diff by hand and decide whether the file contains the bug. Files with only cosmetic changes, refactorings and similar are non-buggy. This gives a "dirty" ground truth (all changed files) and a "clean" one (buggy files only).
- Why no tool: the automatic method of Thung et al. [22] has precision 76.42% and recall 71.88%, which they judge too low (p. 7). Manual checking is slow, so the sample stays at 100 (p. 7).
- How common (p. 8). 498 files changed for the 100 bugs. 358 are really buggy. 140 (28.11%) are not. Reasons listed: refactoring, comment changes, changes forced by edits to the buggy files. Example: `SegmentInfo.java` in LUCENE-2616, where only an empty line and an import were removed (Figure 1 and Table 13, p. 8).
- Effect (Table 14, p. 8). MAP dirty vs clean: 0.207 vs 0.171, 0.115 vs 0.115, 0.271 vs 0.239. d = 0.08, 0.08, 0.17. Not significant.
- Boxed conclusion: Bias 3 "neither significantly nor substantially affects bug localization results" (p. 8).

### 6. Other Findings and Threats (p. 8-9)

- 6.1 Other metrics. HIT@N is the share of reports with at least one buggy file in the top N. MRR is the mean of 1/rank of the first buggy file (p. 8).
- Figures 2-4 show HIT@1 and MRR before and after removing each bias. Text summary: Bias 1 effect is "minimal"; Bias 2 effect is "substantial"; Bias 3 is minimal for Jackrabbit and "more apparent" for HTTPClient and Lucene-Java, but smaller than Bias 2 (p. 8-9). The figure values are not in the extracted text.
- Table 15 (p. 9) repeats the tests on MRR. Bias 1 and Bias 3: not significant in any project. Bias 2: localized vs not localized is significant; fully vs partially is not.
- 6.2 Threats (p. 9).
  - Internal: human labelling. Bias 1 labels come from Herzig. Bias 2 has 350 manual labels, and the automatic labeller is only checked on those: "it is not clear if performs as well on other bug reports in our dataset" (p. 9).
  - Bias 3: "two PhD students majoring in software engineering analyze the bug reports and agree on the labels" (p. 9). No agreement score.
  - External: three projects; 5,591 reports for RQ1, 1,191 for RQ2, 100 for RQ3 (p. 9).
  - Only VSM is tested. They argue that many newer tools build on VSM and are "likely to be affected by the biases in a similar way" (p. 9). This is an assumption, not a result.
  - Construct: MAP, HIT@N, MRR and the tests are standard (p. 9).

### 7. Related Work (p. 9-10)

- Bias in software engineering data: Antoniol et al. [4] (bug or enhancement), Herzig et al. [12] (33.8% of about 7,000 reports misclassified), Bird et al. [7] (linked bugs are not a fair sample), Kawrykow and Robillard [14] (non-essential changes), Thung et al. [22], Herzig and Zeller [13] (tangled changes), Nguyen et al. [19] (1,296 bug fixing commits, more than 10% of changed files non-buggy) (p. 10).
- Difference from their own MSR 2014 paper [15]: there, with all projects pooled, Bias 1 was significant. Here, per project, it is significant for one of three (p. 10).
- IR localization tools listed: Rao and Kak [20], Zhou et al. [26], Saha et al. [21], BugScout [18], Wang and Lo [23] (p. 10).

### 8. Conclusion and Future Work (p. 10)

- Summary of results (p. 10): (1) misclassified reports are not significant on two of three projects and effect size is below 0.2 on all; (2) localized reports are significant and substantial, "p-value < 0.05 and effect size > 0.8"; (3) non-buggy files are neither, effect size below 0.2.
- Recommendation: researchers "need to at least remove (already) localized bug reports from their evaluation dataset" (p. 10).
- Future work: more reports from more systems, and "additional biases" (p. 10).
- Dataset: https://github.com/smusis/buglocalizationbiases (p. 10).

### References (p. 11)

26 references. No appendices.

## Tables and figures explained

**Table 1 (p. 2), project sizes.** HTTPClient 746, Jackrabbit 2,402, Lucene-Java 2,443 issue reports. These are all issue types, not only bugs. Only 1,191 (21.3%, my calculation) are true bugs (p. 5).

**Table 3 (p. 4), Bias 1, Reported vs Actual MAP.**

| Project | Reported | Actual | Difference | d |
| --- | --- | --- | --- | --- |
| HTTPClient | 0.429 | 0.419 | -2.33% | 0.13 |
| Jackrabbit | 0.302 | 0.339 | 12.25% | 0.06 |
| Lucene-Java | 0.301 | 0.322 | 6.98% | 0.04 |

- "Difference" is the relative change from Reported (my check: 0.037 / 0.302 = 12.25%).
- Meaning: in two projects MAP goes up when non-bugs are removed. So non-bug reports are slightly harder to localize, and keeping them makes the tool look a little worse, not better. In HTTPClient the direction is the opposite.
- A 12% relative change sounds large, but d = 0.06 says the two score distributions overlap almost fully. The spread of average precision across reports is far bigger than the shift in the mean.
- The table gives no p-values and no set sizes. The text only says which project was significant (p. 5).

**Table 4 (p. 5), MAP after removing one misclassification type.** Baseline overall MAP is 0.312. Most rows stay within 0.311-0.315. Two rows stand out: TEST to BUG (0.334 overall; Jackrabbit 0.302 to 0.328) and IMPROVEMENT to BUG (0.307). Meaning: test-related issues filed as bugs are the hardest to localize, probably because the fix is in test files the report text does not describe. Improvement issues filed as bugs are slightly easier than real bugs. No tests are run on this table.

**Table 5 (p. 5), category definitions.** See Section 4 above. The whole definition depends on the ground-truth file set.

**Table 9 (p. 6), how many reports are localized.**

| Project | Fully | Partially | Not | Total (my sum) |
| --- | --- | --- | --- | --- |
| HTTPClient | 36 (3.02%) | 28 (2.35%) | 35 (2.93%) | 99 |
| Jackrabbit | 299 (25.10%) | 132 (11.08%) | 402 (33.75%) | 833 |
| Lucene-Java | 63 (5.28%) | 87 (7.30%) | 109 (9.15%) | 259 |
| All | 398 (33.41%) | 247 (20.74%) | 546 (45.84%) | 1,191 |

- The percentages are shares of all 1,191 reports, not shares inside each project. This is easy to misread.
- Shares inside each project (my calculation): HTTPClient 36.4 / 28.3 / 35.4; Jackrabbit 35.9 / 15.8 / 48.3; Lucene-Java 24.3 / 33.6 / 42.1 (fully / partially / not, in %).
- Jackrabbit is 70% of the data (833 of 1,191), so the pooled shares are mostly Jackrabbit.
- Meaning: a benchmark built in the usual way is about half "answer is in the question". Not localized reports range from 35% to 48% per project.

**Table 10 (p. 6), MAP per category.**

| Project | Fully | Partially | Not |
| --- | --- | --- | --- |
| HTTPClient | 0.615 | 0.349 | 0.250 |
| Jackrabbit | 0.560 | 0.373 | 0.187 |
| Lucene-Java | 0.527 | 0.338 | 0.197 |

- Fully localized reports score 2.5x, 3.0x and 2.7x the MAP of not localized reports (my ratios).
- The paper's "84.39%, 99.86% and 91.16%" (p. 6) is a different formula from Table 3: the gap divided by the mean of the two values (my check: 0.365 / 0.4325 = 84.39%). The paper does not say this. Do not quote these percentages without the formula.
- Even fully localized reports do not reach MAP 1.0 with plain VSM (0.53-0.62). Naming the file helps a lot but does not make the task trivial for this tool.
- The honest MAP of VSM on the reports that need localization is about 0.19-0.25, against 0.30-0.43 on the uncleaned Reported set (Table 3).

**Table 11 (p. 7), tests on average precision.**

| Project | Fully-Partially p / d | Partially-Not p / d | Fully-Not p / d |
| --- | --- | --- | --- |
| HTTPClient | 0.007 / 0.94 (large) | 0.007 / 0.53 (medium) | 3.094e-05 / 1.27 (large) |
| Jackrabbit | 4.544e-05 / 0.56 (medium) | < 2.2e-16 / 0.55 (medium) | < 2.2e-16 / 1.14 (large) |
| Lucene-Java | 0.010 / 0.53 (medium) | 1.851e-05 / 0.41 (small) | 3.183e-09 / 1.04 (large) |

- d above 1 means the mean of the fully localized group sits more than one standard deviation above the not localized group. This is the only large effect in the paper.
- There is a clear dose-response: fully > partially > not, in all three projects.

**Table 12 (p. 7), best vs worst quartile.**

| Project | Quartile | Fully | Partially | Not | p |
| --- | --- | --- | --- | --- | --- |
| HTTPClient | Upper | 16 | 5 | 4 | 0.0041 |
| | Lower | 6 | 4 | 15 | |
| Jackrabbit | Upper | 35 | 9 | 6 | 2.807e-13 |
| | Lower | 7 | 1 | 42 | |
| Lucene-Java | Upper | 22 | 18 | 10 | 8.724e-05 |
| | Lower | 5 | 18 | 27 | |

- Meaning: in Jackrabbit, 44 of the 50 sampled best-ranked reports name at least one fixed file, and 42 of the 50 worst-ranked ones name none. The tool's "wins" are mostly reports that already contain the answer.

**Table 14 (p. 8), Bias 3, dirty vs clean ground truth.**

| Project | Dirty | Clean | Difference | d |
| --- | --- | --- | --- | --- |
| HTTPClient | 0.207 | 0.171 | 0.036 | 0.08 |
| Jackrabbit | 0.115 | 0.115 | 0.000 | 0.08 |
| Lucene-Java | 0.271 | 0.239 | 0.032 | 0.17 |

- Here "Difference" is an absolute MAP gap, a third convention.
- In relative terms the dirty ground truth inflates MAP by about 21% for HTTPClient and 13% for Lucene-Java (my calculation). The paper calls this not substantial because d is below 0.2 and the test is not significant.
- The 100 reports are split over three projects, and the per-project counts are not given. With so few reports per project, "not significant" is weak evidence that there is no effect.

**Table 15 (p. 9), tests on MRR.**

| Bias | Project | Pair | p | d |
| --- | --- | --- | --- | --- |
| 1 | HTTPClient | | 0.6667 | 0.241 |
| 1 | Jackrabbit | | 0.7855 | 0.050 |
| 1 | Lucene-Java | | 0.7336 | 0.043 |
| 2 | HTTPClient | F-P | 0.5465 | 0.142 |
| 2 | HTTPClient | P-N | 0.0008925 | 0.364 |
| 2 | HTTPClient | F-N | 0.0003381 | 0.634 |
| 2 | Jackrabbit | F-P | 0.075 | 0.128 |
| 2 | Jackrabbit | P-N | < 2.2e-16 | 1.421 |
| 2 | Jackrabbit | F-N | < 2.2e-16 | 0.962 |
| 2 | Lucene-Java | F-P | 0.2024 | 0.097 |
| 2 | Lucene-Java | P-N | 8.201e-08 | 0.944 |
| 2 | Lucene-Java | F-N | 3.805e-06 | 0.775 |
| 3 | HTTPClient | | 0.6464 | 0.163 |
| 3 | Jackrabbit | | 0.9404 | 0.088 |
| 3 | Lucene-Java | | 0.7449 | 0.137 |

- Key point for us: on MRR, fully vs partially is not significant in any project (p = 0.55, 0.075, 0.20). What matters for rank-of-first-hit metrics is whether the report names any fixed file at all. A two-way split (names a file / names none) is therefore enough for Hit@k and MRR. The three-way split only matters for MAP, which rewards finding all files.
- On MRR the fully-vs-not effect is 0.634 (medium), 0.962 (large), 0.775 (medium). So the conclusion's "effect size > 0.8" (p. 10) holds for average precision only.
- Odd pattern: in Jackrabbit and Lucene-Java the partially-vs-not d is larger than the fully-vs-not d. The paper does not comment. The row alignment of this table should be checked in the PDF (see "To verify").
- Bias 1 on MRR: no project is significant, although HTTPClient has d = 0.241, which is "small" and not "trivial" on the paper's own scale. The paper does not mention this.

**Figure 1 (p. 8).** A diff of `SegmentInfo.java` for LUCENE-2616. Only an empty line and an import are deleted, and one empty line is moved. An example of a non-buggy file in the ground truth.

**Figures 2-4 (p. 8-9).** HIT@1 and MRR before and after removing Bias 1, 2, 3. Values are not recoverable from the text extraction. Only the prose summary is available.

## Key findings to cite (with page numbers)

- Data: 5,591 issue reports from HTTPClient (746), Jackrabbit (2,402) and Lucene-Java (2,443); 1,191 are true bug reports by Herzig et al.'s manual labels (p. 2, p. 5).
- 398 of 1,191 bug reports (33.41%) are fully localized, and 546 (45.84%) are not localized at all (p. 6). Fully or partially localized: "Over 50%" (p. 6); 54.16% from Table 9.
- MAP for fully localized reports is 0.615 / 0.560 / 0.527; for not localized reports 0.250 / 0.187 / 0.197 (p. 6).
- Fully vs not localized: Mann-Whitney-Wilcoxon p from 3.094e-05 down to below 2.2e-16; Cohen's d = 1.27, 1.14, 1.04, all large (p. 7).
- The best-localized quartile is mostly localized reports and the worst quartile is mostly not localized ones; Fisher exact p = 0.0041, 2.807e-13, 8.724e-05 (p. 7).
- Misclassified reports change MAP by -2.33%, 12.25% and 6.98%, with d = 0.13, 0.06, 0.04; significant only for Jackrabbit (p. 4-5).
- 140 of 498 files (28.11%) changed in the fix commits of 100 bugs do not contain the bug (p. 8).
- Cleaning the ground-truth files changes MAP by 0 to 0.036, d = 0.08 to 0.17, not significant (p. 8).
- On MRR, fully vs partially localized reports do not differ significantly (p = 0.5465, 0.075, 0.2024) (p. 9).
- The automatic localized-report detector is a file-name token match with accuracy "close to 100%" on 350 manually labelled reports (p. 6).

## Quotable sentences

Spaces are restored by me, because the extracted text runs words together. Check wording against the PDF before quoting.

> "Our results show that one of these biases significantly and substantially impacts bug localization results, while the other two biases have negligible or minor impact." (p. 1)

> "Evaluating bug localization approaches with these localized reports will unfairly inflate the effectiveness results." (p. 2)

> "Over 50% of the bug reports are either fully or partially localized." (p. 6)

> "We found that out of 498 files changed to fix the 100 bugs, only 358 files are really buggy." (p. 8)

> "Our findings suggest that future bug localization researchers need to at least remove (already) localized bug reports from their evaluation dataset since such reports have significant and substantial impact on the performance of bug localization techniques." (p. 10)

## Methodology weaknesses and things glossed over

- Only one localizer (plain VSM) — the paper never tests whether the biases change the ranking between tools. That is the question that decides whether old comparisons are still valid. The claim that VSM-based tools behave "in a similar way" (p. 9) is not tested.
- Three Java projects from one ecosystem, one of them 70% of the bug reports — the pooled shares are mostly Jackrabbit. No time period is given.
- Bias 3 is studied on 100 reports, all from the not localized group, split over three projects with unknown per-project counts (p. 7) — low power. A relative MAP inflation of 13-21% is called negligible because a test on a small sample was not significant. The 28.11% rate may also not hold for localized reports.
- The tests treat the groups as independent, but they are not — Actual is a subset of Reported (p. 4), and dirty vs clean scores come from the same 100 reports (p. 8). A paired test (Wilcoxon signed-rank) fits the Bias 3 design better. The paper does not discuss this.
- Cohen's d on average precision — AP is bounded in 0-1 and skewed. d assumes roughly normal data. A rank-based effect size (Cliff's delta) would fit the Mann-Whitney test better.
- No correction for multiple tests — small issue here, since the Bias 2 p-values are tiny.
- No inter-rater agreement — for the 350 Bias 2 labels the paper does not say who labelled or how many people. For Bias 3 two PhD students "agree on the labels" (p. 9), with no kappa and no count of disagreements.
- The detector's accuracy is "close to 100%" with no number (p. 6), and the authors admit it is unchecked on the other 841 reports (p. 9).
- The detector is a bare class-name token match (p. 6) — it cannot tell a name in prose from a name in a stack trace or pasted code. A short or common class name can match by chance. It also does not check the path, so two files with the same class name are not separated.
- The label depends on the ground truth — "fully localized" means all changed files are named. If 28% of changed files are non-buggy (Bias 3), some reports labelled "partially" are really "fully". The interaction between Bias 2 and Bias 3 is not studied.
- "Do not require bug localization" is asserted, not shown — a named file is not proof that the developer knows it is the buggy one, and partially localized reports still need the other files found. Even fully localized reports only reach MAP 0.53-0.62 with VSM.
- Three different meanings of "Difference" across Table 3, the Table 10 text and Table 14, none defined.
- Bias 1 prevalence is not measured for this dataset — sizes of Reported and Actual per project are missing, and Table 3 has no p-values.
- Conclusion overstates slightly — "effect size > 0.8" (p. 10) is true for AP (Table 11) but not for MRR in two of three projects (Table 15).
- Typo in the results text on p. 6 (the pair "fully localized and partially localized" is listed twice). The intent is clear from Table 11.

## Open questions the paper leaves

- Do the biases change which tool wins, not only the absolute score? — Yes, we could answer this. With 38,001 reports and several localizers we can compare rankings on easy vs hard reports.
- Does the result hold for learned and LLM-based localizers? An LLM can read a file name in prose, a stack trace or a code snippet, so the gap could be larger than for VSM. — Yes, this is a direct extension.
- Is the localized share of about 54% stable across projects, languages and years? — Our 51% easy / 49% hard on a far larger set is a first replication. It needs the same definition to be comparable.
- What kind of mention matters: stack trace, code snippet, plain class name, full path? — Not studied here. We could split "easy" by mention type.
- Do the biases interact? For example, what happens to the easy/hard shares after non-buggy files are removed from the ground truth? — Open, and it links to the tangled-commit paper.
- Does Bias 3 matter at scale? The answer here comes from 100 reports. — We could re-test it with an automatic untangling method, with the caveat that the best tool in 2014 had 76.42% precision (p. 7).
- Does Bias 1 matter when Reported and Actual are compared with enough data and a paired design? The MSR 2014 pooled result and this per-project result disagree (p. 10). — Possible if our benchmark has issue-type labels.
- Is removal the right fix, or should results be reported per group? — The paper only says remove. Reporting both groups keeps more information.

## How we can use it

- **Related-work sentence (draft):** Kochhar et al. (2014) showed on 1,191 manually verified bug reports from three Apache projects that 54% of reports already name some or all of the fixed files, and that an IR localizer scores about 2.5 to 3 times higher MAP on fully localized reports than on reports that name no file (Cohen's d above 1.0); misclassified reports and non-buggy ground-truth files had only trivial effects (d below 0.2) in their data. Their study used one VSM localizer and 100 reports for the ground-truth check, so it could not say whether these biases change the ranking of modern tools.
- **Method to borrow:**
  - The three-way label and the simple token-match detector (p. 5-6), reported next to our two-way easy/hard split.
  - Mann-Whitney-Wilcoxon plus an effect size per project, never pooled only (p. 4).
  - The best-vs-worst quartile check with Fisher exact test (p. 7). It is a compact way to show where a tool's wins come from.
  - The leave-one-type-out table (Table 4, p. 5) for issue types.
  - Check every result on a second metric (MRR, HIT@1) as in Section 6.1.
- **Compare with our results:**
  - Their not localized share is 45.84% (p. 6). Our hard share is 49%. Our "easy" matches their fully + partially (54.16%), since easy means the text names at least one changed file. The shares are close, on a dataset about 32 times larger. Definitions must be aligned before we claim a replication (they match on class name without extension).
  - Table 15 supports a two-way split for Hit@k and MRR: fully vs partially does not differ on MRR (p. 9).
  - Their Bias 1 and Bias 3 results are "no substantial effect" from small samples. The two newer papers that question the ground truth should be read against this: an older null result with low power is not strong counter-evidence.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): gives a clear gap. The original study is one tool, three projects, 100 reports for ground truth, and no test of tool rankings. A large study with modern localizers is new work, not a repeat.
  - R1.1 (usefulness of what is retrieved): the same leak exists in incident retrieval. If the query ticket text already names the root-cause service or the matching past incident, a high Hit@k does not show that retrieval is useful. We should report our retrieval results separately for "answer named in the query" and "answer not named".
  - R3.13 (replicability): they release the cleaned dataset and reuse a public labelled set (p. 10). We should release our easy/hard labels and the detector script the same way.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about bug-report text and source files, with no traces, logs or metrics.

One indirect point: the "answer is already in the input" check applies to any LLM-agent benchmark on telemetry. If the logs or the alert text given to an RCA agent already name the faulty service, the benchmark measures reading, not diagnosis. Splitting results by this condition is cheap and should be done in trace-based RCA evaluation too.

## To verify

- Full proceedings title and page range for the citation. Only "ASE'14, September 15-19, 2014, Vasteras, Sweden" and the DOI are printed on p. 1. BibTeX `pages` is empty and `booktitle` is the short form.
- Spelling of the city (the text shows "Vasteras" without diacritics).
- Figures 2, 3 and 4 (p. 8-9): bar values for HIT@1 and MRR were lost in text extraction. Only the prose summary is noted.
- Table 15 (p. 9): row alignment of the F-P / P-N / F-N rows, especially Jackrabbit P-N d = 1.421 vs F-N d = 0.962, which looks unusual.
- Table 4 (p. 5): values read cleanly, but column alignment should be checked once against the PDF.
- Exact wording of the quotes: word spacing was restored by hand.
- Numbers marked "my calculation" or "my sum" are derived by me from the tables and are not printed in the paper: 247 partially localized (20.74%), 54.16% fully or partially, per-project totals 99 / 833 / 259, per-project shares, the MAP ratios 2.5x-3.0x, and the 13-21% relative inflation for Bias 3.
- Whether the GitHub dataset link (p. 10) still works and what it contains (not checked).
