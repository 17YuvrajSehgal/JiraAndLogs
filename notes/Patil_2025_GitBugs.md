# GitBugs: bug reports for duplicate detection, RAG, triage (dataset paper)

## Citation

- **APA:** Patil, A., Tao, S., & Jadon, A. (2025). GitBugs: Bug Reports for Duplicate Detection, Retrieval Augmented Generation, Triage, and More. {venue not shown in the text; see "To verify"}.
- **In-text:** (Patil et al., 2025)
- **PDF:** `referenced-research-papers/Patil_2025_GitBugs.pdf`
- **Version:** Preprint, as far as the text shows. The extracted text carries no venue, DOI, arXiv stamp or date. The year 2025 comes from Table II, row "GitBugs (This Paper) 2025" (p. 3). The search hint says arXiv 2504.09651; this id is NOT printed in the text. The reference list cites arXiv items from May 2025 (ref [62], arXiv:2505.14528, p. 8), so this file is a later revision than the first April 2025 posting. Page numbers may differ in other versions.
- **Cite key:** patil2025gitbugs

```bibtex
@misc{patil2025gitbugs,
  author  = {Patil, Avinash and Tao, Siru and Jadon, Aryan},
  title   = {GitBugs: Bug Reports for Duplicate Detection, Retrieval Augmented Generation, Triage, and More},
  journal = {},
  year    = {2025},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Author affiliations (p. 1): Avinash Patil and Aryan Jadon, Hewlett Packard Enterprise, Sunnyvale, USA. Siru Tao, Heinz College of Information Systems and Public Policy, Carnegie Mellon University, Pittsburgh, USA.

## Why it matters for our paper (2-4 lines)

It is a recent public bug-report dataset that names "retrieval augmented generation" and "triage" in its title, so a reviewer may ask how our benchmark differs (N.1, R1.5). It is the closest "bug reports with duplicate labels for retrieval" dataset by name. In substance it is thin: text plus a few status fields, no fix commits, no code links, no log field, and its retrieval and RAG parts are a small demo. We use it in related work and in a dataset comparison table.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Dataset paper with a small demo case study |
| Data source | Jira (REST API), Bugzilla (HTML scraping or CSV archives), GitHub (p. 2) |
| Scope (country, system, domain) | 9 open-source projects: Cassandra, Firefox, Hadoop, HBase, Mozilla Core, VS Code, Seamonkey, Spark, Thunderbird (p. 2) |
| Period | Not stated in the text. Figure captions say 2020 to 2024 (Fig. 1 and Fig. 7, pp. 3, 5) |
| Sample size (N, unit) | "over 150,000 bug reports" (p. 1). Table I rows sum to 196,387 reports and 38,779 duplicates (my sum, p. 2) |
| Main method | Collect, filter to bug type, standardize categorical fields, publish with duplicate mappings and notebooks (pp. 1-2) |
| Evaluation (metric, baseline) | No benchmark evaluation. One demo: Sentence-BERT cosine on summaries, 300 random queries, Recall@10 (pp. 5-6). No baseline |
| Main finding (one line, with number) | Duplicate rate ranges from 2.0% (HBase) to 28.2% (VS Code) (Table I, p. 2); demo Recall@10 = 0.61 (p. 6) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: existing bug datasets are "limited in scope, outdated, or lack the structured metadata" needed for machine learning.
- GitBugs: over 150,000 bug reports from nine actively maintained projects, from GitHub, Bugzilla and Jira.
- Categorical fields are standardized for supervised learning.
- It "provides predefined train/test splits for duplicate bug detection", plus analysis notebooks and per-project statistics (duplicate rates, resolution times).
- Listed tasks: duplicate detection, retrieval-augmented generation, resolution prediction, automated triaging, temporal analysis.
- Called "openly licensed". No license name is given anywhere in the paper.
- Availability: https://github.com/av9ash/gitbugs/ (p. 1).

### I. Introduction (p. 1)

- Motivation: public bug datasets are single-project, not standardized, or old.
- Four contributions:
  - Over 150,000 bug reports from 9 projects on GitHub, Jira and Bugzilla.
  - Metadata per report: Summary, Description, Status, Priority, Resolution, and timestamp information.
  - Per-project analytics: duplicate rates, time-to-resolution distributions, metadata completeness.
  - Artifacts: duplicate mappings, EDA notebooks, model training and validation scripts.
- The authors want it to be "a benchmark" for bug report understanding and a base for training large models.
- "Metadata completeness" is promised here but no completeness numbers appear later in the paper.

### II. Related Work (pp. 1-2)

A. Existing datasets:
- Lamkanfi et al. [1]: over 200,000 reports from Eclipse and Mozilla (p. 1).
- BugRepo / Bughub from the LogPAI team for duplicate detection (p. 1). The text cites "BugRepo [2]" but reference [2] is Bughub; BugRepo is [16] in Table II. The citation is mixed up.
- AndroR2 [3]: 90 Android bugs with reproduction steps (p. 1).
- BugHunter [4]: buggy and fixed code with code metrics (p. 2).
- BuGL [5]: over 10,000 reports in C, C++, Java, Python for bug localization (p. 2).
- "Oliva et al. [6]": reports mapped to fix commits across 55 Apache projects (p. 2). Reference [6] lists Vieira, da Silva, Rocha, Gomes (p. 6), so the author name in the text is wrong.
- RegMiner [7]: regression bugs from 66 projects (p. 2).
- PROMISE [8], Defects4J [9]: said to have fewer projects and less metadata such as duplicate links (p. 2).
- Positioning: GitBugs mixes three trackers and gives datasets of different sizes per repository, small ones for LLM use under cost limits and large ones for classic ML (p. 2).

B. Applications: duplicate detection [10], [11], triaging [12], severity prediction [13] (p. 2). Reference [11] is the first author's own earlier paper on embedding models for bug report similarity (p. 7).

### III. Dataset Description (pp. 2-3)

A. Data sources (p. 2):
- Nine projects: Cassandra, Firefox, Hadoop, HBase, Mozilla Core, VS Code, Seamonkey, Spark, Thunderbird.
- Domains: distributed systems, browsers, IDEs, cloud infrastructure.

B. Collection (p. 2):
- Jira-based systems "like Apache projects": REST API.
- Bugzilla-based systems "like Firefox and Thunderbird": HTML scraping or CSV archive parsing.
- GitHub collection method is not described. VS Code is the only project that can be the GitHub one, but the paper never says so directly.
- Non-bug entries (feature requests, tasks) removed using fields such as issue type.
- No tracker-per-project table. My reading: Jira = Cassandra, Hadoop, HBase, Spark; Bugzilla = Firefox, Mozilla Core, Seamonkey, Thunderbird; GitHub = VS Code. Only Firefox and Thunderbird are named explicitly for Bugzilla; the rest is inference (see "To verify").
- No collection date, no date range, no API query, no filter for status.

C. Volume and statistics (p. 2):
- Table I gives totals and duplicate rates (see below).
- Mozilla Core has the most reports, "exceeding 85,000".
- VS Code and Thunderbird both exceed 25% duplicates. The authors read this as room to improve triage and reporting.
- Resolution time is heavy-tailed: days for some, months or years for others. No numbers.
- High-priority issues are more often resolved as Fixed or Won't Fix; low-priority ones are often closed as Duplicate or left unresolved. No numbers.
- Median description is under 600 characters; some are several thousand characters "due to verbose logs or stack traces". This is the only mention of logs in the paper. Logs are not a field and are not counted.
- Fig. 1 (p. 3): monthly report trends 2020 to 2024. Firefox has spikes in mid-2021 and 2024 (p. 2).
- Figs. 2 and 3: Spark resolves fastest, "peaking at under 10 days"; Seamonkey and Mozilla Core have long tails (pp. 2-4).

D. Comparison table (Table II, p. 3): 13 earlier datasets and GitBugs. GitBugs row: "150K+ Bug Reports with mapped duplicates". Relevant rows for us: "Public Jira Dataset [18]" (Montgomery et al., 2022) and "Apache Bug-Fix Commits Dataset [6]" (55 Apache projects, 10 years, links reports to commits).

### IV. Potential Applications (pp. 3-6)

- Table III (p. 4) is a citation list by task: duplicate detection [19]-[30], severity prediction [31]-[41], component assignment [42]-[46], triage automation [47]-[52], and LLM tasks (report rewriting, missing information, reproduction steps, conversational debugging).

A. Research opportunities (p. 4): duplicate detection, bug triaging, resolution and severity prediction, time-to-fix modeling, temporal and linguistic evolution.
- Triage is described as predicting "suitable developers, components, or priorities". Assignee and component fields are NOT in the field list on p. 1 or p. 6, so it is not clear the dataset supports developer or component prediction.

B. Industry use cases (p. 4): tool benchmarking, LLM fine-tuning, custom QA pipelines, teaching. All are suggestions, none is tested.

C. Case study on Apache Cassandra (pp. 4-6). Final six months of data held out for testing (p. 4).
- Bug volume forecasting: ARIMA MAE 10.92, Prophet MAE 20.10 (p. 4). Unit is not stated; it should be bug reports per month.
- Priority classification into High, Low, Normal, Urgent: accuracy 82%, Normal-class F1 0.90, macro F1 0.35 (p. 4). The model type and features are not named.
- Time-to-fix regression: MAE 86.06, RMSE 158.44, R2 -0.09 (p. 5). Unit not stated (probably days). Model not named.
- Keyword trends: terms such as repair, auth, timeout tracked over time (p. 5). No numbers.
- LDA topic modeling: five topics (indexing, test automation, configuration cleanup, CVE/security, flaky test failures) (p. 5).
- STL decomposition: seasonality matches quarterly releases, long-term decline in reports (p. 5).
- Duplicate detection: cosine similarity over bug summaries with Sentence-BERT embeddings; 300 randomly selected query bugs; top 10 candidates; Recall@10 = 0.61; most top-10 similarity scores are below 0.5 (pp. 5-6).
- RAG "Bug Explanation via Retrieval": one worked example about a Firefox Nightly login button, with three retrieved reports and one generated explanation (p. 6). No metric, no model name, no test set.
- "Insights" paragraph: challenges are class imbalance, high variance in fix time, and limits of text signals (p. 6).

### V. Conclusion and Future Work (p. 6)

- Only a "Summary" subsection. It repeats the fields (Summary, Description, Status, Priority, Resolution) and the task list.
- There is no future work text, even though the heading promises it.
- There is no threats-to-validity or limitations section anywhere.

### References (pp. 6-8)

- 65 references. No appendix.

## Tables and figures explained

**Table I (p. 2), summary statistics per project.** Tracker column is my inference, not in the table.

| Project | Tracker (inferred) | Total reports | Duplicates | Duplicate rate (%) |
| --- | --- | --- | --- | --- |
| Cassandra | Jira | 4,612 | 300 | 6.5 |
| Firefox | Bugzilla (stated p. 2) | 28,824 | 6,255 | 21.7 |
| Hadoop | Jira | 2,503 | 128 | 5.1 |
| HBase | Jira | 5,403 | 108 | 2.0 |
| Mozilla Core | Bugzilla | 85,673 | 17,899 | 20.9 |
| VS Code | GitHub | 32,829 | 9,272 | 28.2 |
| Seamonkey | Bugzilla | 1,076 | 120 | 11.2 |
| Spark | Jira | 20,275 | 497 | 2.5 |
| Thunderbird | Bugzilla (stated p. 2) | 15,192 | 4,200 | 27.6 |

What the numbers mean:
- I checked each rate against duplicates / total. All nine match.
- Rows sum to 196,387 reports and 38,779 duplicates, an overall rate of about 19.7% (my arithmetic). The paper only says "over 150,000". The gap of about 46,000 is not explained.
- The dataset is mostly Mozilla. Firefox + Mozilla Core + Seamonkey + Thunderbird = 130,765 reports, about 67% of the total. Mozilla Core alone is about 44%.
- The Jira part is small: Cassandra + Hadoop + HBase + Spark = 32,793 reports with only 1,033 duplicates, about 3.2% (my arithmetic). So the Jira slice, the one that overlaps our tracker, has very few positive duplicate pairs. HBase has 108 and Hadoop 128.
- Duplicate rate splits cleanly by tracker type: Jira projects 2.0-6.5%, user-facing Bugzilla/GitHub projects 11.2-28.2%. The authors read the high rates as a triage problem, but it more likely shows who files the reports (end users versus developers). The paper does not discuss this.
- Hadoop with 2,503 bug reports is very small for a project of that size, which points to a short time window or a narrow sub-project. The paper does not say which.

**Table II (p. 3), comparison of datasets.** A descriptive list with year, source, size and key features. No shared columns such as "has fix commits" or "has duplicates", so it does not show a measured advantage. GitBugs' own "key features" cell is just a task list.

**Table III (p. 4).** A list of citations per task. It is a survey, not evidence about GitBugs.

**Fig. 1 (p. 3).** Monthly bug reports 2020 to 2024 per project. The figure is not in the text extraction; only the caption is. It is the only evidence of the time span.

**Figs. 2 and 3 (pp. 3-4).** Density and box plots of resolution time. Captions only. Spark fastest, Seamonkey longest tail.

**Fig. 4 (p. 4).** ARIMA versus Prophet monthly forecast for 2024-2025. ARIMA's error is about half of Prophet's (10.92 versus 20.10). With six test months this is six data points, so the difference is weak evidence.

**Fig. 5 (p. 5).** Confusion matrix. The caption says "bug severity classification" and "class 2", while the text says priority with four named classes. The 82% accuracy is close to what a model gets by always predicting Normal; the macro F1 of 0.35 shows it barely learns the other three classes.

**Fig. 6 (p. 5).** Actual versus predicted fix time. R2 of -0.09 means the model is worse than always predicting the mean. So time-to-fix is not predictable from what they used.

**Fig. 7, Fig. 8 (p. 5).** LDA topics over 2020-2024 and STL decomposition. Captions only.

**Fig. 9 (p. 6).** Histogram of cosine similarity scores; most below 0.5, a small cluster near 1.0.

**Recall@10 = 0.61 (p. 6).** For 61% of 300 query bugs, a known duplicate is in the top 10 by embedding similarity of the summary line. Missing details make it hard to interpret: which project, how big the candidate pool, whether candidates are limited to reports filed before the query, which Sentence-BERT model, and the seed. The sentence says the method retrieves duplicates "with high precision in the candidate set", but no precision number is given.

## Key findings to cite (with page numbers)

- Over 150,000 bug reports from nine open-source projects across GitHub, Bugzilla and Jira (p. 1).
- Fields per report: Summary, Description, Status, Priority, Resolution, timestamps (p. 1); creation and resolution dates (p. 4).
- Duplicate rates range from 2.0% (HBase) to 28.2% (VS Code) (Table I, p. 2).
- Apache Jira projects have low duplicate rates: Cassandra 6.5%, Hadoop 5.1%, HBase 2.0%, Spark 2.5% (Table I, p. 2).
- Median bug description is under 600 characters (p. 2).
- Sentence-BERT on summaries gives Recall@10 of 0.61 on 300 random query bugs (p. 6).
- Priority classifier: 82% accuracy but macro F1 0.35 (p. 4).
- Time-to-fix regression: R2 of -0.09 (p. 5).
- The RAG use is shown by one example only (p. 6).

## Quotable sentences

> "existing datasets are often limited in scope, outdated, or lack the structured metadata required for modern machine learning applications" (p. 1)

> "It also provides predefined train/test splits for duplicate bug detection, along with exploratory analysis notebooks and project-level statistics such as duplicate rates and resolution times." (p. 1)

> "The median bug description is under 600 characters, though some exceed several thousand characters due to verbose logs or stack traces." (p. 2)

> "Despite this challenge, the approach achieved a Recall@10 of 0.61" (p. 6)

> "The negative R2 score indicates that the model underperforms even a naive predictor that always returns the mean." (p. 5)

(Spacing in the quotes is repaired from the text extraction; check against the PDF before pasting.)

## Methodology weaknesses and things glossed over

- Duplicates are never defined. The paper says "Duplicate Bug reports mappings" (p. 1) and "mapped duplicates" (p. 3) but not whether the label comes from a resolution value, an issue link, or a GitHub "duplicate" marker, nor whether it is a pair or a cluster. Three trackers record duplicates in three different ways, so rates may not be comparable.
- The promised train/test splits are not described. The abstract mentions them (p. 1); the body never says how they are made, their sizes, or whether they are ordered by time. A random split would leak future reports into training.
- Time span is never stated. Only figure captions say 2020 to 2024 (pp. 3, 5). No collection date.
- Size is inconsistent. "Over 150,000" in text versus 196,387 from Table I (p. 2).
- No fix commits, changed files, patches, components, assignees, comments, or non-duplicate issue links are mentioned as fields. The triage task (developers, components) is proposed (p. 4) without showing the fields exist.
- No evaluation of the headline tasks. Duplicate detection is one number with no baseline (not even BM25). RAG is one example. Triage is not evaluated at all.
- The duplicate experiment is not reproducible from the paper: model, project, pool, seed and time ordering are all missing (pp. 5-6). Only summaries are embedded, not descriptions.
- The RAG example looks illustrative. The retrieved texts read like clean one-line paraphrases, not real Bugzilla summaries, and no bug ids are given (p. 6). The explanation states a root cause with no check against the real fix.
- Case study uses one project (Cassandra, 4,612 reports), then draws conclusions about "versatility" of the whole dataset (p. 6).
- Units missing for MAE and RMSE (pp. 4-5). Model types missing for the classifier and the regressor.
- Fig. 5 caption (severity, "class 2") does not match the text (priority, four named classes) (pp. 4-5).
- "Openly licensed" with no license named (p. 1). Mozilla Bugzilla, Apache Jira and GitHub content have different terms; this is not discussed.
- No data cleaning details: no deduplication of scraped records, no handling of security-restricted bugs, no bot filtering, no language filter.
- No threats to validity, no limitations, no future work text (p. 6).
- Related work has citation errors ("BugRepo [2]", "Oliva et al. [6]") (pp. 1-2), which lowers trust in the details.
- Mozilla products are about two thirds of the data, so "cross-project" results would be dominated by one organization and one tracker.

## Open questions the paper leaves

- Does retrieving past reports help a downstream task, or does it sometimes hurt? The paper asserts RAG helps "triage, summarization, and root cause hypothesis" (p. 6) with no measurement. Our framing (a) tests exactly this.
- How does duplicate retrieval behave under a time-ordered memory (only earlier issues as candidates)? Not addressed. Our memory pool with timestamps can answer it.
- Are duplicates the right relevance label for retrieval? A past issue with the same root cause or same fixed file is useful even if it is not marked duplicate. Our fix-commit links allow a second relevance definition.
- How much of the retrieval signal sits in pasted logs and stack traces versus prose? The paper only notes logs make descriptions long (p. 2). Our log-bearing reports can measure it.
- Do results on user-facing trackers (20-28% duplicates) transfer to developer-facing Jira projects (2-6%)? Not studied.

## How we can use it

- **Related-work sentence (draft):** "GitBugs collects over 150,000 bug reports from nine projects on GitHub, Bugzilla and Jira with duplicate mappings and basic status fields, and illustrates retrieval-augmented explanation with a single example (Patil et al., 2025). It does not link reports to fix commits or changed files, does not isolate log content, and does not evaluate whether retrieved reports improve a downstream task."
- **Method to borrow:** Little. The per-project duplicate-rate table (Table I) is a good format for our dataset table. Their Recall@10 with Sentence-BERT on summaries is a simple baseline setup we already cover.
- **Compare with our results:** Do not compare numbers directly. Their Recall@10 of 0.61 (p. 6) has an unknown pool and no time ordering. We can cite Jira-project duplicate rates of 2.0-6.5% (p. 2) next to the duplicate-cluster rate in our pool as a sanity check on our own labels.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (shows the nearest public "bug reports for RAG and triage" dataset has no fix links, no logs, no downstream evaluation, so our benchmark is not a repeat). R1.5 (it is an issue-level dataset, not an incident-level system; it gives no incident-level baseline to compare with, and we should say so).

**What our data has that GitBugs lacks** (ours as described in the task: 38,001 log-bearing reports, 27 projects, fix commits, 172,331-issue memory pool):
- Links from each report to fix commits, so there is ground truth beyond the duplicate label.
- A requirement that reports contain pasted logs. GitBugs has no log field and no log count.
- An explicit memory pool of earlier resolved issues with timestamps, so retrieval can be time-ordered. GitBugs does not describe how its splits are ordered.
- Duplicate clusters. GitBugs gives "mappings" with no definition.
- More projects (27 versus 9) and more organizations on one tracker type (Apache, MongoDB, MariaDB, Qt, Red Hat, Sakai).
- A stated benchmark task. GitBugs has no evaluated benchmark.

**What GitBugs has that ours lacks:**
- Three tracker types. Ours is Jira only.
- User-facing desktop products (Firefox, Thunderbird, VS Code) with high duplicate rates of 21.7-28.2% (p. 2). This gives many more positive duplicate pairs: 38,779 in total by my sum of Table I.
- More raw bug reports in the query set (196,387 by Table I versus our 38,001), because it does not filter for logs.
- Standardized Priority, Status and Resolution labels across trackers, and ready notebooks for priority and time-to-fix prediction.
- Recent data only (2020 to 2024 by the figure captions). Newer reports are less likely to be in LLM training data than those in older datasets, but the risk is not removed.

**Overlap:** Possible overlap is only on Apache Jira: Cassandra, Hadoop, HBase, Spark (32,793 reports in GitBugs by my sum). Whether these four are among our 27 projects must be checked against our project list. No overlap with MongoDB, MariaDB, Qt, Red Hat or Sakai.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The only touch point is the remark that long descriptions contain "verbose logs or stack traces" (p. 2). The dataset has no telemetry, traces, metrics or performance labels.

## To verify

- Venue, DOI, arXiv id and exact date. None is printed in the extracted text. Search hint: arXiv 2504.09651 (unverified). References from May 2025 suggest this PDF is v2 or later; check whether it was later published at a conference and cite that version.
- Tracker per project. Only "Apache projects" for Jira and "Firefox and Thunderbird" for Bugzilla are stated (p. 2). Cassandra/Hadoop/HBase/Spark = Jira, Mozilla Core/Seamonkey = Bugzilla, VS Code = GitHub is my inference. Confirm in the GitHub repository.
- Total size: "over 150,000" (p. 1) versus 196,387 from Table I (p. 2). Check the repository for the real count.
- Exact date range and collection date. Only figure captions give 2020 to 2024.
- How duplicates are defined and stored (pairs or clusters, which field). Check the repository.
- How the train/test splits are made and whether they are time-ordered. Not in the paper; check the repository.
- License. The paper says "openly licensed" only; check the repository LICENSE file.
- Full field list in the released files (comments, components, assignee, issue links, commit ids). The paper lists only six fields; the files may contain more.
- Which project the 300-query duplicate experiment used, and the Sentence-BERT model. The case study is on Cassandra, and Cassandra has exactly 300 duplicates in Table I, but the paper says "randomly selected", so this is unclear.
- Figures 1-9 are not in the text extraction. All figure notes above come from captions and body text only.
- Table II and Table III were readable but column alignment is rough in the extraction; check the "Size / Scope" cells against the PDF before quoting.
- Whether Cassandra, Hadoop, HBase, Spark are in our own 27-project list.
