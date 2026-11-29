# Mapping bug reports to relevant files (Ye, Bunescu, Liu, TSE 2016)

## Citation

- **APA:** Ye, X., Bunescu, R., & Liu, C. (2016). Mapping bug reports to relevant files: A ranking model, a fine-grained benchmark, and feature evaluation. *IEEE Transactions on Software Engineering*, 42(4), 379-402. https://doi.org/10.1109/TSE.2015.2479232
- **In-text:** (Ye et al., 2016)
- **PDF:** `referenced-research-papers/Ye_2016_MappingBugReportsToFiles.pdf`
- **Version:** published journal version. Page numbers below are the journal pages 379-402 (PDF page 1 = p. 379, PDF page 24 = p. 402). Volume, number, month and pages were read from the running header on every page. DOI read from p. 379.
- **Cite key:** ye2016mapping

```bibtex
@article{ye2016mapping,
  author  = {Ye, Xin and Bunescu, Razvan and Liu, Chang},
  title   = {Mapping Bug Reports to Relevant Files: A Ranking Model, a Fine-Grained Benchmark, and Feature Evaluation},
  journal = {IEEE Transactions on Software Engineering},
  year    = {2016},
  volume  = {42},
  number  = {4},
  pages   = {379--402},
  doi     = {10.1109/TSE.2015.2479232}
}
```

Dates on p. 379: received 3 Jan. 2015, revised 17 Aug. 2015, accepted 5 Sept. 2015, published online 15 Sept. 2015, current version 22 Apr. 2016. It extends the authors' FSE 2014 paper (ref. [70], p. 402).

## Why it matters for our paper (2-4 lines)

This is the standard reference for using past fixed bug reports as a signal for fix localization. Three of its 19 features are "incident memory" in our sense: similar past reports (f3), how recently a file was fixed (f5), how often it was fixed (f6). It also set the rule that each report must be scored against the code version just before its own fix, with training folds in time order. We use it in related work and method (time-safe protocol). It does NOT answer our question "when does memory help and when does it hurt": that gap is our opening (N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + benchmark + feature evaluation (empirical) |
| Data source | Bugzilla reports + Git history + API docs of six open-source Java projects (p. 386) |
| Scope (country, system, domain) | Eclipse Platform UI, JDT, Birt, SWT, Tomcat, AspectJ (p. 386) |
| Period | Reports from 2001-10-10 (Eclipse UI, JDT) to 2014-01-18 (Tomcat); per-project ranges in Table 2 (p. 387) |
| Sample size (N, unit) | "more than 22,000" bug reports (p. 386); Table 2 rows sum to 22,747 (my sum). 6,495 / 6,274 / 4,178 / 4,151 / 1,056 / 593 per project (p. 387) |
| Main method | Linear learning-to-rank (SVMrank) over 19 features of a (bug report, source file) pair (pp. 380-385, 387) |
| Evaluation (metric, baseline) | Accuracy@k, MAP, MRR (p. 387). Baselines: VSM, Usual Suspects, BugLocator, BLUiR, BugScout (p. 389) |
| Main finding (one line, with number) | On Eclipse Platform UI: Accuracy@10 = 74.6%, MAP 0.44, MRR 0.51, vs BugLocator Accuracy@10 58.2%, MAP 0.31 (pp. 390-391) |

## Section-by-section notes

### Abstract (p. 379)

- Goal: rank all source files by how likely they contain the cause of a bug report.
- The score is a weighted sum of features. The weights are learned from "previously solved bug reports" with learning-to-rank.
- Knowledge sources: method-level split of the code, API descriptions, bug-fixing history, code change history, file dependency graph.
- Six Java projects, "using the before-fix version of the project for every bug report".
- Headline: correct file in the top 10 "for over 70 percent of the bug reports in the Eclipse Platform and Tomcat projects".

### 1. Introduction (pp. 379-380)

- Motivation numbers: 3,389 bug reports for Eclipse Platform in 2013 alone (p. 379). Survey of 165 managers and 873 programmers (Bacchelli and Bird): finding defects needs familiarity with the files; 798 respondents said reviewing unfamiliar files takes time (p. 379).
- Problem framed as information retrieval: report = query, files = documents (p. 379).
- Main obstacle: the "lexical gap" between natural-language reports and code (p. 379). API docs are used to bridge it.
- Idea behind the history features (p. 380): a buggy file "may cause more than one abnormal behavior, and therefore may be responsible for similar bug reports". Report = user, file = item, so this is collaborative filtering.
- Change history is used because process metrics were found better than code metrics for defects (their ref. [59]) (p. 380).
- Why "fine-grained": "To avoid contaminating the training data with future bug-fixing information from previous reports, we created fine-grained benchmarks by checking out the before-fix version of the project for every bug report." (p. 380)
- Headline again: Eclipse Platform UI, over 6,400 solved reports, top-10 hit for over 70%, MAP over 40% (p. 380).
- Claimed contributions (p. 380): ranking model that mixes many features; training on past fixed reports; file dependency graph features as a complexity proxy; the fine-grained benchmark; comparison with state of the art; feature impact study.

### 2. Ranking model (p. 380)

- f(r, s) = w^T Phi(r, s) = sum over i of w_i * phi_i(r, s) (Eq. 1). r = report, s = source file, k = 19 features.
- At test time every file of the project is scored and sorted. Weights come from learning-to-rank on solved reports.
- Fig. 1 (architecture) is a figure and is not readable in the text extraction.

### 3. Feature representation (pp. 380-385)

Two groups (pp. 380-381): query-dependent (use the report) and query-independent (only the file). f1-f6 come from the FSE 2014 paper [70]. f7-f14 are adapted from BLUiR [62]. f15-f19 are new here (p. 381).

Text preprocessing (p. 381): tf.idf with normalised term frequency (Eq. 2), split on white space, remove punctuation, numbers and stop words, split CamelCase but keep the original token, Porter stemmer (NLTK). Similarity = cosine (Eq. 3, p. 382).

| # | Name | How it is computed | Page |
| --- | --- | --- | --- |
| f1 | Surface lexical similarity | max of cosine(report, whole file) and cosine(report, each method). Report = summary + description. Methods cut out with the Eclipse JDT AST parser. The max over methods protects small local bugs in large files. | 382 |
| f2 | API-enriched lexical similarity | For each method, take the types of declared local variables, pull their API descriptions (plus all super-classes and super-interfaces), build a document m.api. Same max rule over s.api and each m.api. | 382 |
| f3 | Collaborative filtering score | See below. | 383 |
| f4 | Class name similarity | Length of the class name if the class name appears in the report summary, else 0. Longer name = more specific. | 383 |
| f5 | Bug-fixing recency | See below. | 383 |
| f6 | Bug-fixing frequency | See below. | 383 |
| f7-f10 | Summary vs class names / method names / variable names / comments | Four cosine similarities. | 384 |
| f11-f14 | Description vs class names / method names / variable names / comments | Four cosine similarities. BLUiR sums the eight; here each gets its own learned weight. | 384 |
| f15 | In-links | Number of file dependencies of s. | 385 |
| f16 | Out-links | Number of files that depend on s. | 385 |
| f17 | PageRank | PageRank on the file dependency graph, used as a complexity proxy (Eq. 18, p. 384). Computed with JUNG. | 384-385 |
| f18, f19 | HITS scores | Hub and Authority of the file. Table 1 lists f18 = Authority and f19 = Hub (p. 381), but Eq. 22-23 give f18 = Hub and f19 = Authority (p. 385). The paper contradicts itself. | 381, 385 |

**The three history features in detail (this is what we need).**

- Shared definition: "let br(r, s) be the set of bug reports for which file s was fixed before r was reported" (p. 383). So the set is limited by time: only fixes that happened before the new report was filed.
- **f3, collaborative filtering (Sec. 3.2, p. 383).** f3(r, s) = sim(r, br(r, s)) (Eq. 6). "The feature computes the textual similarity between the text of the current bug report r and the summaries of all the bug reports in br(r, s)." So: take every earlier report whose fix touched file s, join their summaries (summaries only, not descriptions), and take the cosine with the full new report. It is one pooled document per file, not a nearest-neighbour search over single past reports.
  - Meaning: a file with many past fixes gets a long, mixed pooled document. A single very similar past report can be diluted by many unrelated ones for the same file. The paper does not discuss this.
  - Example: Eclipse bug 378535 (menu options for parts that are not closeable) and three earlier similar reports that all fixed StackRenderer.java (p. 383, Figs. 5-6; figure content not readable in the extraction).
- **f5, bug-fixing recency (Sec. 3.4.1, p. 383).** last(r, s) = the most recent previously fixed bug in br(r, s). f5(r, s) = (r.month - last(r, s).month + 1)^-1 (Eq. 8). Same month gives 1. One month earlier gives 0.5. Resolution is one month. The value when the file was never fixed (empty br) is not stated.
- **f6, bug-fixing frequency (Sec. 3.4.2, p. 383).** f6(r, s) = |br(r, s)| (Eq. 9): a plain count of earlier fixes of the file, with no time decay. It is then min-max scaled (Sec. 3.7).
- f5 and f6 do not use the report text. They depend on the report only through its timestamp, so the authors still call them query-dependent (p. 383; Table 1 marks them "Yes†", p. 381).
- What past data may be used: only reports with a fix before r was reported (f3, f5, f6). The code side of every feature uses the before-fix checkout for r (Sec. 4). Not stated: whether br is built from all earlier reports in the mapped benchmark or only from the training fold; how the fix time is taken (commit date vs Bugzilla resolution date); how file renames and moves across versions are handled when matching "file s" to old fixes.

Sec. 3.6 file dependency graph (pp. 384-385): complex code is assumed more bug-prone. Dependencies are extracted with the JDT ASTParser from six node types (ImportDeclaration, SingleVariableDeclaration, MethodInvocation, FieldDeclaration, ClassInstanceCreation, SimpleType) (p. 384). One graph is built per before-fix commit, "over 22,000 graphs" in total (p. 400).

Sec. 3.7 feature scaling (p. 385): min-max with the min and max seen in the training set (Eq. 24). Test values below the min become 0 and above the max become 1.

### 4. Fine-grained benchmark datasets (pp. 385-387)

- Problem with earlier benchmarks: one fixed code revision is used for all reports. Two harms (p. 385): (1) the revision may already contain the fix for older reports ("future bug-fixing information"); (2) a buggy file may no longer exist in that revision.
- Evidence for (1): Eclipse bug 76524 asks for a method isVarargs(). The Eclipse 3.1 snapshot used by BugLocator/BLUiR (3,075 reports) already contains that method in MethodBinding.java, so the report matches the file better than it could have at report time (pp. 385-386).
- Evidence for (2): AspectJ bug 107299, ConfigParser.java was deleted before the snapshot used in the 286-report AspectJ set (p. 386).
- Third issue: files named by package + class are ambiguous. Eclipse bug 88850, org.eclipse.core.runtime.IAdaptable matches two files (p. 386).
- The Dit et al. benchmark [20] has the same fixed-version issue and only 593 reports across six Java projects (p. 386).
- **Their fix:** "we create a fine-grained benchmark dataset for each project by checking out a before-fix version of its source code package for every bug report" and use absolute file paths (p. 386). So yes: "fine-grained" means a per-report code version.
- Which version exactly: "the version of the corresponding software package right before the fix was committed". They admit: "This may not be the exact same version based on which the bug was reported originally." (p. 386). Their argument: the fix was not in yet and the bug still existed, so it is acceptable.
- Report selection (p. 386): status resolved fixed, verified fixed or closed fixed. Linked to commits with the Dallmeier and Zimmermann heuristic [17]: search commit logs for phrases like "bug 319463" or "fix for 319463". A report is dropped if it links to several commits, or shares its commit with other reports. Reports with no fixed (Java) files are dropped.
- All six projects use Bugzilla and Git (older history migrated from CVS/SVN) (p. 386).
- Dataset is public: http://dx.doi.org/10.6084/m9.figshare.951967 (p. 387, footnote 14).
- Table 2 is explained below.

### 5. Evaluation metrics (p. 387)

- Accuracy@k: share of reports with at least one correct file in the top k.
- MAP: mean of average precision over reports (Eq. 25-26).
- MRR: mean of 1 / rank of the first relevant file (Eq. 27).

### 6. Learning to rank and hyperparameters (pp. 387-389)

- SVMrank (Joachims [28], [29]). Training triples: (relevant file p, irrelevant file n, report r), with constraint f(r, p) > f(r, n) (p. 387; Fig. 11 not readable).
- Using all irrelevant files is too costly: median project size is 1,552 to 4,439 files (p. 388). So negatives are the top-|N(r)| irrelevant files by f1 cosine similarity, i.e. hard negatives (p. 388).
- Tuning split (p. 388): Eclipse Platform UI: latest 500 reports = test, previous 250 = validation, remaining 5,745 = training pool. Tomcat: latest 100 test, previous 50 validation, remaining 906 pool.
- Training set size |R| (Fig. 12, p. 388): MAP and MRR rise strongly from 10 to 500 reports, then "mostly flat". They fix |R| = 500 for all projects. Training samples are always the newest reports of the pool.
- Negatives |N(r)| (Fig. 13, p. 388): gains from 10 to 200, none beyond. They fix 200.
- Capacity C (Sec. 6.2, Fig. 14, p. 389): tested 0.1 to 1,000. Rises up to 10, stable from 100 to 1,000, maximum at 300. They set C = 300. Note: this curve is drawn on "the same test dataset", so C was picked on test data.
- Why curves go flat: rankings from neighbouring settings are almost the same. Spearman correlations between consecutive points of Fig. 13 on Eclipse: {0.799, 0.986, 0.947, 0.980, 0.950, 0.994, 0.996, 0.998} (p. 389).
- MAP = MRR for reports with one relevant file, "which account for over 60 percent in Eclipse" (p. 389).

### 7. Experimental evaluation (pp. 389-393)

**Protocol (p. 389).** Reports are sorted by report timestamp and cut into K equal folds, fold 1 oldest. K = (number of reports) / 500 (Eq. 30). Birt 8 folds, Eclipse Platform UI 12, JDT 12, SWT 8, Tomcat 2. AspectJ: oldest 500 train, latest 93 test. "The ranking model is trained on fold k and tested on fold k+1", so training is always on the fold just before the test fold, never on the future. Results of the K-1 test folds are pooled, then metrics are computed once.

- Meaning: this is a rolling, time-ordered protocol. It is not random cross-validation. The model only sees the 500 or so reports just before the test fold, not the full past. The history features, by their definition, can still reach back over all earlier fixes.

**Baselines (p. 389).** VSM (text similarity only). Usual Suspects (recommend the top-k most frequently fixed files, [30]); this is a pure "fix frequency" baseline. BugLocator [71] (re-implemented; its alpha tuned on training data per project by grid 0.0 to 1.0 step 0.1, p. 390). BLUiR [62]. BugScout [52] (no tool or data available).

**7.1 On the fine-grained benchmark (pp. 390-391).**
- Eclipse Platform UI, LR: Accuracy@1 / @3 / @5 / @10 = 39.1% / 57.3% / 64.9% / 74.6% over 6,495 reports (p. 390). (Strictly the pooled test folds exclude fold 1, so fewer than 6,495 reports are scored; the paper words it as 6,495.)
- BugLocator: Accuracy@1 25.9%, Accuracy@10 58.2%. VSM Accuracy@10 40.9%. Usual Suspects Accuracy@10 17.2% (p. 390).
- MAP / MRR on Eclipse Platform UI: LR 0.44 / 0.51, BugLocator 0.31 / 0.37, VSM 0.21 / 0.25, Usual Suspects 0.07 / 0.10 (p. 391).
- Mann-Whitney U test: LR better than all three at p < 0.05 on all six projects and all k (p. 390).
- Tomcat is where BugLocator is closest; Tomcat reports are rich in terms shared with the files (pp. 390-391).
- Meaning: the full model lifts top-10 success by 16.4 points over BugLocator and 33.7 points over plain text matching on Eclipse. Fix frequency alone (Usual Suspects) finds a right file in the top 10 for only about 1 report in 6. So "which files are fixed often" is a weak signal by itself on this project.
- Numbers for the other five projects are only in Figs. 15 and 16, which are not readable in the extraction.

**7.2 On the old fixed-revision dataset (p. 391, Table 3).** Eclipse 3.1 (3,075 reports) cut into six folds: fold 6 = newest 575, the rest 500 each. Train on fold k, test on fold k+1; fold 1 is tested with the model trained on fold 2 (that one model is trained on later data than it is tested on). SWT (98 reports) and AspectJ (286) are too small to train, so the Eclipse fold-2 model is reused: a cross-project transfer. Authors warn these numbers "are likely to overestimate the true performance" because of the fixed revision (p. 391).

**7.3 BugScout on a replicated dataset (pp. 391-392, Table 4).** They rebuilt the set from the description: 4,136 Eclipse Platform and 271 AspectJ fixed reports going back from 2010. LR trained on reports solved before the test reports. BugScout numbers are copied from its paper.

**7.4 Fine-grained (method-level) ranking (pp. 392-393).** Simple adaptation: rank files with the 19-feature model, rank methods inside each file by cosine with the report, drop methods under a threshold t (t = 0.02 tuned on a separate development set). Tested on the 45 Eclipse 3.0 reports of Dit et al. [22], training on Eclipse reports fixed before those 45.
- File-level result on these 45 reports is much lower than in 7.1 (Table 5). The authors' reason is the only statement in the paper about when history is missing: "the 45 bug reports are from 2004 and therefore there is not much historical information that can be used for computing features that are based on collaborative filtering or the file revision history. In particular, there is less opportunity for exploiting duplicated bug reports." (p. 392)
- Compared with IRDynWM of Dit et al., which uses runtime execution traces: LR adaptation is better up to 60% of reports covered, the trace-based method is better at 80% and above (p. 393).
- All 45 reports describe reproduction steps in detail; Dit et al. use them to reproduce the bug and collect traces. The LR model needs no reproduction (p. 393).
- Suggested future work: combine both feature sets (p. 393).

### 8. Feature analysis (pp. 393-397)

Three questions (p. 393): (1) does a strict subset beat all features? (2) are there irrelevant features? (3) which features matter most?

Method: greedy backward elimination, a wrapper method (Algorithm 1, p. 394). At each step remove the feature whose removal gives the best MAP on tuning data.

- **Setting 1, Feature Selection (Sec. 8.1, p. 394).** Honest setting: select features with train = fold k, tune = fold k+1; then train on fold k+1 with the selected set and test on fold k+2. Pooled over K-2 test folds (fold 3 to fold K). Run on Eclipse Platform UI (12 folds), JDT (12), Birt (8), SWT (8). AspectJ and Tomcat are too small: they get the features that appear in at least three of the four best sets from Sec. 8.2, which is all features minus {f9, f13, f16}.
- **Setting 2, Feature Comparison (Sec. 8.2, p. 395, Algorithm 2).** Tune = test. Train on fold k, test on fold k+1 for all folds, pooled MAP, remove the feature whose removal gives the highest MAP, repeat. Output is a ranking of features by importance. The authors say this "is likely to overestimate the true performance" and is meant only "for determining the relative utility of features" (p. 394).

Results:
- 19 features vs the original six (f1-f6): the 19-feature model is always better. Relative MAP gain "for the six projects is 4.3, 9.8, 5.3, 1.8, 6.7, and 12.2 percent, respectively" (p. 394). The project order is not given in the sentence (it follows Fig. 17).
- Feature selection vs all features: no significant difference (Table 8, p. 394). Selection helps slightly on Eclipse, JDT, Birt and hurts SWT.
- No irrelevant feature: every one of the 19 is selected at least once in every project (Fig. 18, p. 395). On Eclipse Platform UI, f1 and f3 are selected in all 10 test folds; f8 only once (p. 395). f6 "is less important in one project, such as Eclipse Platform UI, [and] may be more important in another project, such as SWT" (p. 395).
- Eclipse Platform UI (Fig. 19, pp. 395-396): first feature removed is f16 (MAP 0.4380), then f9. Best MAP over all steps is 0.4413. Top four are f1, f3, f4, f7. Top six {1, 7, 4, 3, 15, 11} give MAP 0.4344 = 98.4% of 0.4413. f1 alone gives 0.3398; all features give 0.4380, a 28.9% relative gain (p. 396).
- Across projects: the six most important features give more than 90% of the MAP (p. 396).
- f1 is most important everywhere except Birt, where it is "surprisingly, the first feature to be removed". Birt also has the lowest results overall (p. 396).
- **f3 (similar past reports): "is another important feature, as it is ranked in the top five features in every project"** (p. 396).
- f4 (class name in summary) is in the top four in all projects except Tomcat (pp. 396-397).
- f2 (API) helps most on JDT, Birt, Tomcat (p. 397).
- **f6 (fix frequency) "helps especially on SWT, AspectJ, and Tomcat"** (p. 397).
- **f5 (fix recency): the text has no clear statement.** The sentence on p. 397 reads "The feature f5 that measures the lexical similarity between comments in source code and the bug report helps on all projects". That description fits f10, not f5 (see To verify).
- New features f7-f19 are mostly project dependent: f7 very useful on Eclipse Platform UI (second-last removed) but among the first removed on Tomcat and AspectJ; f15 matters more on Eclipse and Tomcat than AspectJ; f17 (PageRank) is in the best set of 3 of 6 projects; f19 (Hub) in 5 of 6 (p. 397).
- Query-dependent features beat query-independent ones (p. 397).

Sec. 8.3 summary (p. 397), eight points. The key ones: all 19 are relevant; over 90% of the performance comes from six features; f1 is the most important; "The lexical similarity between the new bug report and previous bug reports is another feature that has a significant impact on the ranking performance."

### 9. Runtime performance (pp. 397-398)

- Machine: Intel Core i7 920 2.67 GHz (8 cores), 24 G RAM, Linux 3.2 (p. 397).
- Cost is dominated by feature computation (checkout, read, parse, index). Indexing is incremental: only files changed between consecutive before-fix versions are re-indexed, using git diff (p. 397). Example: 6,188 files first, then 16 deleted, 77 modified, 14 added (p. 397).
- With only f1, f3, f4, f7 the MAP is within 3% of the best, at much lower cost (p. 398).

### 10. Related work (pp. 398-400)

- States the delta over the FSE 2014 paper [70]: dependency graph features, structural IR features, the argument for the fine-grained benchmark, tuning procedure, two more baselines, the feature analysis, and the runtime breakdown (pp. 398-399).
- 10.1 Bug localization: BLUiR [62] weights all eight similarities equally and is evaluated on a fixed version. Kim et al. [30] use past fixed files as class labels, so they cannot suggest a file never fixed before. BugLocator [71] tunes its alpha on the evaluation data, so its published numbers are "training performance". Wong et al. [69] add segmentation and stack traces. BugScout [52] uses LDA plus a defect-proneness factor. Spectrum and runtime-based fault localization [14], [16], [27], [37] need executions; this work does not (p. 399).
- 10.2 Feature location: LSI and execution-trace methods; DebugAdvisor [3] ("fat queries"); API descriptions used in Exemplar, TraceLab, SSI; PageRank/HITS used by Dit et al. on method-call graphs from traces. Gethers et al. [25] mine co-changes from a seed method. f3 is contrasted: it uses code changes "in conjunction with the issue tracking history, without the need for seed data" (p. 400).
- 10.3 Defect prediction: no bug report as input; its features could be added (p. 400).

### 11. Conclusion and future work (p. 400)

- Repeats the headline (top 10 for over 70% on Eclipse Platform and Tomcat) and that "all features are useful".
- Applicability conditions stated as limits: needs comprehensive API documentation and "an initial number of previously fixed bug reports". Performance benefits "from source code files that already have a bug-fixing history (Section 3.2)" (p. 400).
- Future work: stack traces in reports, more of the file change history, defect prediction features, nonlinear kernels, other programming languages.

There is no threats-to-validity section and no appendix. Pages 401-402 are references and author biographies.

## Tables and figures explained

- **Table 1 (p. 381).** The 19 features with formulas. Reproduced above. Note the f18/f19 naming conflict with Eq. 22-23.
- **Table 2 (p. 387).** Benchmark per project. Columns: time range, mapped reports, fixed files per report (max / median / min), Java files across versions (max / median / min), API entries.

| Project | Time range | Reports | Fixed files max / median / min | Java files max / median / min | API entries |
| --- | --- | --- | --- | --- | --- |
| Eclipse Platform UI | 2001-10-10 to 2014-01-17 | 6,495 | 587 / 2 / 1 | 6,243 / 3,454 / 382 | 1,314 |
| JDT | 2001-10-10 to 2014-01-14 | 6,274 | 118 / 2 / 1 | 10,544 / 8,184 / 2,294 | 1,329 |
| Birt | 2005-06-14 to 2013-12-19 | 4,178 | 230 / 1 / 1 | 9,697 / 6,841 / 1,700 | 957 |
| SWT | 2002-02-19 to 2014-01-17 | 4,151 | 430 / 3 / 1 | 2,795 / 2,056 / 1,037 | 161 |
| Tomcat | 2002-07-06 to 2014-01-18 | 1,056 | 94 / 1 / 1 | 2,042 / 1,552 / 924 | 389 |
| AspectJ | 2002-03-13 to 2014-01-10 | 593 | 87 / 2 / 1 | 6,879 / 4,439 / 2,076 | 54 |

  Meaning: the typical report has 1 to 3 buggy files among thousands, so this is a needle-in-haystack ranking task. The maximum of 587 fixed files for one Eclipse report shows some "fixes" are huge commits that are probably not one bug. The extraction of this table is wide but the rows read cleanly.
- **Figs. 12-14 (pp. 388-389).** Learning curves for training size, negatives, C. Values only described in text (see Sec. 6). Plots not readable.
- **Fig. 15 (p. 390).** Accuracy@k, k = 1..20, four methods, six projects. Only the Eclipse numbers are in the text. Plots not readable.
- **Fig. 16 (p. 391).** MAP and MRR for four methods on six projects. Only Eclipse numbers are in the text.
- **Table 3 (p. 391).** LR vs BLUiR vs BugLocator on the fixed-revision dataset.

| Project (reports) | Metric | LR | BLUiR | BL |
| --- | --- | --- | --- | --- |
| Eclipse 3.1 (3,075) | Acc@1 / @5 / @10 | 34% / 57% / 66% | 33% / 56% / 65% | 29% / 54% / 63% |
| | MAP / MRR | 0.34 / 0.45 | 0.33 / 0.44 | 0.30 / 0.41 |
| AspectJ (286) | Acc@1 / @5 / @10 | 32% / 56% / 68% | 34% / 52% / 62% | 31% / 51% / 59% |
| | MAP / MRR | 0.27 / 0.42 | 0.25 / 0.43 | 0.22 / 0.41 |
| SWT 3.1 (98) | Acc@1 / @5 / @10 | 62% / 84% / 89% | 56% / 77% / 88% | 40% / 67% / 82% |
| | MAP / MRR | 0.62 / 0.73 | 0.58 / 0.66 | 0.45 / 0.53 |

  Meaning: against BLUiR on the same data the gain is about 1 point on Eclipse 3.1. That is small. The large gains over BugLocator in Sec. 7.1 do not carry over to a strong structured-IR baseline. BLUiR wins Acc@1 and MRR on AspectJ. BLUiR was not run on the fine-grained benchmark at all.
- **Table 4 (p. 392).** BugScout (read off its paper as upper bounds) vs LR. Eclipse: Acc@1 <15% vs 39%, Acc@10 <35% vs 74%, Acc@20 <40% vs 82%. AspectJ: <15% vs 36%, <40% vs 64%, <60% vs 74%. Meaning: large gap, but the datasets are only "replicated", so it is not a like-for-like test.
- **Table 5 (p. 392).** File ranking for the 45 Eclipse 3.0 reports over 12,359 files: Acc@1 29%, Acc@5 33%, Acc@10 40%, MAP 0.29, MRR 0.32. Meaning: top-10 success drops from 74.6% (Sec. 7.1) to 40% when the reports come from early in the project life (2004) with little fix history. This is indirect evidence that history carries much of the result. It is confounded: different product scope (12,359 files vs up to 6,243), different year, only 45 reports.
- **Table 6 (p. 393).** Method-level: N recommendations needed out of 131,802 methods to cover a share of reports. t = 0: 29% at N = 20, 49% at 450, 60% at 1,000, 80% at 3,000, 84% at 5,000, 87% at 7,000. t = 0.02: 20, 250, 350, 1,500, 1,600, 3,700. Meaning: the threshold roughly halves the list length for the same coverage.
- **Table 7 (p. 393).** Median / mean "effectiveness" (rank of the first relevant method or file). Read from a partly merged extraction, check against the PDF:

| Reports covered | File-level LR | MR (t = 0) | MR (t = 0.02) | IRDynWM [22] |
| --- | --- | --- | --- | --- |
| 29% | 1 / 1 | 6 / 8 | 6 / 8 | 41 / 68 |
| 49% | 1 / 4 | 18 / 93 | 18 / 67 | 56 / 116 |
| 60% | 3 / 10 | 40 / 233 | 34 / 120 | 76 / 202 |
| 80% | 10 / 28 | 278 / 661 | 169 / 321 | 87 / 219 |
| 84% | 11 / 31 | 295 / 782 | 217 / 358 | 111 / 319 |
| 87% | 13 / 47 | 361 / 1060 | 244 / 502 | 152 / 425 |

  The text confirms 8 vs 68 at 29% and 502 vs 425 at 87% (p. 393). Meaning: with no traces the LR adaptation wins on the easier 60% of reports; the trace-based method wins on the hard tail.
- **Fig. 17 (p. 394).** MAP for three feature sets (six features, selected, all 19). Only the relative gains are in the text.
- **Table 8 (p. 394).** MAP with feature selection vs all features, and Mann-Whitney p value. Eclipse: 0.438 vs 0.436, p = 0.880. JDT: 0.393 vs 0.391, p = 0.821. Birt: 0.162 vs 0.158, p = 0.749. SWT: 0.386 vs 0.396, p = 0.873. Meaning: differences of 0.002 to 0.010 MAP, none significant. Automatic selection is not needed. Birt is far harder than the others (MAP about 0.16). The "# of test folds" column says 10, 10, 8, 8; for Birt and SWT with K = 8 the text formula gives K-2 = 6, so the column disagrees with the text.
- **Fig. 18 (p. 395).** Histograms and radar charts of how often each feature was selected per project. Not readable apart from the Eclipse facts in the text.
- **Figs. 19-20 (p. 396).** The elimination order of all 19 features and the MAP at each step, for Eclipse (Fig. 19) and all six projects (Fig. 20). **This is where the per-project rank of f3, f5, f6 and the MAP steps are. The figures are not in the extracted text.** Only the facts quoted in Sec. 8 above can be cited without the PDF.
- **Table 9 (p. 397).** Seconds, max / avg. Feature computation: Eclipse 4,940.25 / 58.13; JDT 6,405.41 / 279.28; Birt 5,655.69 / 55.47; SWT 2,831.07 / 54.91; Tomcat 754.95 / 18.11; AspectJ 1,650.83 / 20.41. Training: 3.68 to 5.08 s. Ranking: 0.02 to 0.05 s. Meaning: the first report costs over an hour of indexing, then about a minute per report thanks to incremental indexing (JDT about 4.7 minutes). Learning and ranking are negligible.
- **Table 10 (p. 398).** Per-feature cost on Eclipse Platform UI (time max / avg in s, memory max in MB). f1: 722.94 / 8.51, 539.81 MB. f2: 4,046.62 / 44.07, 683.34 MB. **f3: 2.74 / 0.13, 36.31 MB. f5: 0.02 / 0.02, 1.76 MB. f6: 0.02 / 0.02, 1.81 MB.** f4: 0.02 / 0.02, 0.79 MB. f7-f14: 0.04 to 0.48 s avg, about 20 to 66 MB. f15-f19: 1.57 to 7.06 s avg; f18-f19 289.45 MB. (The f15/f16 memory prints as "29,83"; probably 29.83.) Meaning: the history features are almost free compared with the text features. The second most useful feature (f3) costs 0.13 s per report.

## Key findings to cite (with page numbers)

- Benchmark: six Java projects, more than 22,000 mapped bug reports, each evaluated on the code version right before its own fix (pp. 380, 386-387).
- A single fixed revision leaks future fixes into evaluation (Eclipse bug 76524) and loses deleted buggy files (AspectJ bug 107299) (pp. 385-386).
- Eclipse Platform UI: Accuracy@1 / @5 / @10 = 39.1% / 64.9% / 74.6%, MAP 0.44, MRR 0.51; BugLocator Accuracy@10 58.2%, MAP 0.31; VSM Accuracy@10 40.9%, MAP 0.21 (pp. 390-391).
- Fix frequency alone (Usual Suspects) reaches only Accuracy@10 = 17.2%, MAP 0.07, MRR 0.10 on Eclipse Platform UI (pp. 390-391).
- Similarity to earlier fixed reports (f3) is in the top five features in every one of the six projects (p. 396) and was selected in all 10 Eclipse test folds (p. 395).
- Fix frequency (f6) helps mostly on SWT, AspectJ, Tomcat and is less important on Eclipse Platform UI (pp. 395, 397).
- Six features give more than 90% of the MAP; on Eclipse {f1, f7, f4, f3, f15, f11} give 0.4344 of a best 0.4413 (p. 396). f1 alone gives 0.3398 vs 0.4380 with all features (p. 396).
- On 45 early (2004) Eclipse reports with little history, Accuracy@10 is 40% and MAP 0.29 (p. 392).
- 500 training reports and 200 hard negatives per report are enough; more does not help (p. 388).
- History features cost almost nothing: f3 0.13 s, f5 and f6 0.02 s on average per report (p. 398).

## Quotable sentences

> "To avoid contaminating the training data with future bug-fixing information from previous reports, we created fine-grained benchmarks by checking out the before-fix version of the project for every bug report." (p. 380)

> "Thus, if previously fixed bug reports are textually similar with the current bug report, then files that have been associated with the similar reports may also be relevant for the current report." (p. 380)

> "let br(r, s) be the set of bug reports for which file s was fixed before r was reported" (p. 383)

> "Consequently, using just one revision of the source code package for evaluation may lead to performance assessments that overestimate the actual performance of the system when used in practice." (p. 385)

> "Since the folds are arranged chronologically, this means that the system is always trained on the most recent bug reports with respect to the testing fold." (p. 389)

> "The main reason for this difference is that the 45 bug reports are from 2004 and therefore there is not much historical information that can be used for computing features that are based on collaborative filtering or the file revision history. In particular, there is less opportunity for exploiting duplicated bug reports." (p. 392)

> "Feature f3, which measures the lexical similarity between a new bug report and the previously fixed bug reports, is another important feature, as it is ranked in the top five features in every project." (p. 396)

(Quotes are re-spaced from the extraction; "fi" ligatures restored. Check wording against the PDF before using in the paper.)

## Methodology weaknesses and things glossed over

- No per-feature ablation numbers in the text: the importance of f3, f5, f6 is given only as an elimination order in Figs. 19-20. There is no table "MAP with all features vs MAP without f3" per project, and no "f3 alone" result. So the size of the history effect is not stated.
- No per-report analysis: the paper never says how many reports have a similar earlier report, how many target files were fixed before (br not empty), or how results differ between those groups. All evidence is pooled MAP.
- "When does history hurt" is never tested: a file fixed often and recently is boosted for every report. No analysis of reports where f3, f5 or f6 push a wrong file up.
- Greedy backward elimination hides overlap: f3, f5 and f6 all come from the same set br(r, s). If f3 already carries the signal, f5 and f6 look unimportant even if each would help alone. The method cannot separate them.
- The only evidence about missing history is confounded: the 45-report comparison (40% vs 74.6% top 10) changes year, corpus size and sample at the same time (p. 392).
- f3 pools all past summaries per file: no control for dilution on files with many fixes, and it favours often-fixed files (longer pooled text, more term matches). It mixes "similar past incident" with "bug-prone file".
- Duplicates are not separated: the authors themselves credit "duplicated bug reports" for part of the gain (p. 392), but do not report how much comes from near-duplicates vs truly new bugs.
- Before-fix version is not the report-time version: admitted on p. 386. Commits between report and fix (including partial fixes or refactoring) are visible to the code features. The history set is cut at report time, the code is cut at fix time: two different clocks.
- Report selection bias: reports linked to several commits, or sharing a commit, are dropped (p. 386). These are probably the harder, multi-step fixes. No count of dropped reports is given.
- No check of ground-truth quality: a commit's changed files are all "buggy files", up to 587 for one report (p. 387). No handling of tangled commits or of non-bug issues filed as bugs.
- Hyperparameter leak: C = 300 was chosen from a curve drawn on the test split of Eclipse and Tomcat (p. 389), and |R|, |N(r)| were tuned on the latest reports that are later part of the test folds.
- Min-max scaling clips test values at the training max (p. 385): f6 is a count that only grows with time, so in later folds many files may saturate at 1. Not discussed.
- Each model sees only one fold (about 500 reports) just before the test fold: weights are local in time; no study of weight drift across folds.
- Unstated details: f5 for never-fixed files; whether br uses the whole benchmark history or only the training fold; fix timestamp source; file renames.
- BLUiR, the strongest baseline, is compared only on the flawed fixed-revision data, where the gain is about 1 point on Eclipse (Table 3, p. 391). BugScout is compared with copied numbers on a rebuilt dataset.
- Significance tests are Mann-Whitney U on unpaired samples although the same reports are ranked by all systems; a paired test would fit better. In Table 8 "not significant" is read off p values of 0.75 to 0.88.
- Internal inconsistencies: f18/f19 naming (p. 381 vs p. 385); Table 8 test-fold counts for Birt and SWT vs K-2 (p. 394); p. 391 says "outperforms the two baselines and BugScout" where BugLocator is meant; p. 383 swaps Fig. 5 and Fig. 6 in one sentence; "all features" MAP 0.4380 (p. 396) equals the MAP after removing f16 (p. 395).
- No threats-to-validity section. Only Java, only Bugzilla + Eclipse/Apache projects, single run (SVMrank is deterministic, so this is less of an issue than for LLM systems).

## Open questions the paper leaves

- For what share of new reports does a useful earlier resolved report exist (same file, similar text)? Not measured. Our study can measure it directly on real data.
- How much does each history signal add alone and when removed, per project, with confidence intervals? Only an elimination order is given. We can run clean ablations.
- Which reports gain from history and which lose (a similar past report that points to the wrong file)? Not studied. This is our framing (a).
- Is the gain from f3 mostly duplicates and near-duplicates? The authors hint yes (p. 392). We can split by duplicate status.
- How does the value of history change with project age and with the age of the matched past report? Only one anecdote (2004 reports).
- Does pooling all past summaries per file beat retrieving the single most similar past report? Not compared. Relevant to our retrieval design.
- Does the result hold when the code and the history are both cut at report time? Not tested.
- Does it transfer beyond Java and beyond file-level localization (e.g. service-level RCA with telemetry)? Listed as future work only for other languages.

## How we can use it

- **Related-work sentence (draft):** Ye et al. (2016) rank source files for a bug report with 19 learned features, three of which use the fix history (similarity to earlier fixed reports, fix recency and fix frequency), and show on more than 22,000 reports from six Java projects that the similarity to earlier reports is among the five most useful features in every project. They report only pooled accuracy and an elimination order, so they do not show how often a useful earlier report exists, how much it adds, or when it misleads.
- **Method to borrow:** (1) the time-safe protocol: per-report before-fix code version, history limited to fixes before the report was filed, folds in time order with train on fold k and test on fold k+1; (2) the three history signals as simple, cheap baselines for "incident memory" (pooled-summary similarity, recency = 1 / (months since last fix + 1), fix count); (3) Usual Suspects as a frequency-only baseline; (4) hard negatives = top-200 by text similarity; (5) their public dataset (figshare DOI on p. 387) as a real-data corpus.
- **Compare with our results:** file-level Accuracy@k / MAP / MRR on the same six projects if we use their benchmark; the Eclipse numbers on pp. 390-391 are the reference point. Our added value would be the per-report breakdown (has-history vs no-history, helped vs hurt).
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty: the classic paper leaves the "when does memory help or hurt" question open, so a measurement study is not incremental); R3.13 (replicability: public benchmark, fixed chronological protocol, deterministic ranker). Also a model for R2.7 (per-feature time and memory in Tables 9-10).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak but real links only:
- Sec. 7.4 compares a static, text + history approach with a method that uses runtime execution traces (Dit et al.). The trace-based method wins on the hard reports (80%+ coverage), the history-based one on the easy ones (p. 393). The authors propose combining them. That is the same pairing as "incident memory + runtime evidence" in a trace-driven RCA agent.
- Future work names stack traces in bug reports as an unused signal (p. 400).
- Otherwise no direct link: no kernel tracing, logs, metrics or LLMs.

## To verify

- Figs. 19 and 20 (p. 396): the per-project elimination order and MAP at each step, especially the positions of f3, f5, f6. Not in the extracted text. Needed before we cite any per-project rank beyond the sentences quoted above.
- p. 397 sentence "The feature f5 that measures the lexical similarity between comments ... helps on all projects": check in the PDF whether the subscript is f5 or f10. If it is f10, the paper's text says nothing specific about bug-fixing recency in the feature analysis.
- Figs. 15, 16, 17 (pp. 390, 391, 394): numbers for JDT, Birt, SWT, Tomcat, AspectJ, and the project order of the gains "4.3, 9.8, 5.3, 1.8, 6.7, and 12.2 percent".
- Table 7 (p. 393): cells were partly merged in the extraction; my reading is given above, confirm in the PDF.
- Table 8 (p. 394): "# of test folds" for Birt and SWT (8 in the table vs 6 by the text formula).
- Table 10 (p. 398): memory for f15/f16 printed as "29,83".
- f18/f19: which one is Hub and which is Authority (Table 1 p. 381 vs Eq. 22-23 p. 385).
- Exact wording of all quotes (extraction lost ligatures and spacing).
- Author name order and spelling were read from p. 379 (Xin Ye, Razvan Bunescu, Chang Liu); issue month April 2016 from the header.
