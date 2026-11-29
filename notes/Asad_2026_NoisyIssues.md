# Noisy Issues, Noisy Results: mislabeled issues in IR-based bug localization benchmarks

## Citation

- **APA:** Asad, M., Yasir, R. M., He, Y., He, Z., & Malek, S. (2026). Noisy issues, noisy results: Mislabeling in information retrieval-based bug localization. {venue / arXiv id: to verify, not printed in the extracted text}
- **In-text:** (Asad et al., 2026)
- **PDF:** `referenced-research-papers/Asad_2026_NoisyIssues.pdf`
- **Version:** Preprint (the text shows no venue, no DOI, no arXiv stamp; layout looks like an IEEE journal template). Page numbers 1-14 are the preprint's own and may differ in a published version.
- **Cite key:** asad2026noisyissues

```bibtex
@misc{asad2026noisyissues,
  author  = {Asad, Moumita and Yasir, Rafed Muhammad and He, Yirui and He, Ziyao and Malek, Sam},
  title   = {Noisy Issues, Noisy Results: Mislabeling in Information Retrieval-based Bug Localization},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Notes on the citation block:
- Authors, title and affiliation (University of California, Irvine) are taken from p. 1.
- Year 2026 is not printed on the paper. It is supported only indirectly: the reference list has 2026 papers and a web access date of 2026-06-24 (p. 13, ref [39]). To verify.
- The search hint "arXiv 2611.05314, November 2026" does not appear anywhere in the text. To verify before citing.

## Why it matters for our paper (2-4 lines)

Our 38,001-instance benchmark uses exactly the rule this paper attacks: "issuetype = Bug and resolved Fixed" is taken as "this is a real bug". The paper says about one third of such issues in five bug-localization benchmarks are not bugs, and that they are easier to localize, so scores are too high. It does NOT say the fix files are wrong. It is a threat to the "is this instance a bug" part of our ground truth, not to the "which files" part. It also gives a cheap, released recipe (LLM classifier + validation + statistics) that we can run on our data. Use in: related work, threats to validity, and as a method template for a benchmark-validity study (framing b).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study, with a small supporting tool (GenTag) |
| Data source | Five IRBL benchmarks: Zhou et al. 2012, Ye et al. 2015, Bench4BL 2018, GHRB 2024, BeetleBox 2025 (p. 4). Classifier validated on Herzig et al.'s 5,591 hand-labeled issues (p. 3) |
| Scope (country, system, domain) | Open-source projects, mostly Java. File-level bug localization from bug report text |
| Period | Benchmarks from 2012 to 2025 (p. 4, p. 11) |
| Sample size (N, unit) | RQ1: 55,522 issue reports (sum of Table IV, p. 4; the paper says "over 55,000"). RQ2: Ye et al. only, 22,747 issues, 60/40 time split (p. 5). Manual check: 382 issues (p. 4) |
| Main method | LLM classifier (GPT-4o mini, 13-category prompt, 3 runs, majority vote) labels each issue BUG / NOT BUG. Then six IRBL techniques are scored on original, test-cleaned and fully-cleaned versions of Ye et al. |
| Evaluation (metric, baseline) | Classifier: precision / recall / F1 against human labels, baseline "GPT-like model" [34]. Localization: Accuracy@1/5/10 and MRR; partially-overlapping-samples test, Wilcoxon, Holm correction |
| Main finding (one line, with number) | 29.01%-44.01% of "bug" issues are non-bugs (mean 34.82%); removing them from the test set lowers MRR by 4.68%-21.74% for all six techniques, but the order of the techniques does not change (p. 1, p. 4, p. 8) |

## Section-by-section notes

### Abstract (p. 1)

- IRBL = use the bug report text as a query and rank source files.
- Claim 1: across five benchmarks with "over 55,000 issue reports", "on average, 34.82% of issues are mislabeled" (p. 1).
- Claim 2: six techniques (traditional, deep learning, LLM) on the Ye et al. benchmark all lose measured performance when mislabeled issues are removed. MRR falls by 4.68%-21.74% (p. 1).
- Claim 3: the ranking of techniques does not change, but the size of the gaps between them does (p. 1).

### I. Introduction (pp. 1-2)

- Definition of mislabeled, taken from Herzig et al.: bug reports that "are misclassified (i.e., these issues do not actually describe bugs)" (p. 1). Herzig et al. found about 33.8% (p. 1).
- So "mislabeled" here means: the tracker says Bug, but the issue is really a feature request, refactoring, documentation, build change, etc. It is about the issue TYPE label. It is not about wrong fix files.
- Benchmarks "generally collect fixed issues labeled 'bugs', assuming that these labels are correct" (p. 1). This is our construction rule.
- Gaps in earlier work (Kochhar et al. [1], [2]; Widyasari et al. [20]), summarised in Table I (p. 2): only traditional techniques, small datasets, no comparison between techniques, and statistics that ignored that the clean set is a subset of the noisy set.
- Two research questions (p. 2): RQ1 how common are mislabeled issues in IRBL benchmarks; RQ2 how do they change IRBL performance.
- Contributions (p. 2): large-scale prevalence analysis; intra-technique impact; inter-technique impact; a replication package [26].
- Headline for GenTag: weighted F1 of 90% at "$0.0003 per issue" (p. 2).

### II. Prevalence of mislabeled issues in IRBL datasets (pp. 2-4)

**II-A. Identification of mislabeled issues (pp. 2-3)**

- Why an automatic classifier: manual labeling does not scale past about 20,000 reports (p. 2).
- Problem with existing LLM classifiers: they offer only a few labels (bug, feature, documentation, question). If the true type is missing, the model is pushed into one of them. Refactoring or build issues can end up as BUG (p. 2).
- GenTag ("Generative AI-based Issue Tagger") uses Herzig et al.'s 13 categories and guidelines (p. 2). Footnote 1 says GenTag "is a supporting tool for the empirical study and is not the primary contribution" (p. 2).
- Prompt design (pp. 2-3):
  - Role: "expert software maintainer".
  - The 13 categories with descriptions.
  - Text reduction: IMPROVEMENT shortened from Herzig's nine cases to four subcategories ("feature enhancements and error handling, exceptions, performance or compatibility improvements"). Definitions of BACKPORT, CLEANUP, SPEC and TASK were removed (p. 3).
  - Text enhancement: BUILD_SYSTEM got file examples (pom.xml, build.xml). TEST was made precise. Broken tests that are fixed to restore correct behaviour count as BUG, not TEST (p. 3).
  - Input is only the issue title and description. The model must also give a short explanation (p. 3).
- Mapping: BUG stays BUG. All other categories become NOT BUG (p. 3).
- Three runs per issue, majority vote (p. 3).

What this means: the classifier never sees the fix commit, comments, or changed files. It decides from title and description only. Performance improvements are placed under IMPROVEMENT, which maps to NOT BUG. This matters for us (see "Connection" section).

**II-B. Validation of the identification process (pp. 3-4)**

- Baselines: "GPT-like model" [34] (zero-shot, few labels) and GenTag-Herzig (same tool with Herzig's original guidelines, no prompt edits) (p. 3).
- Data: Herzig et al.'s 5,591 hand-labeled issues from HTTPClient, Jackrabbit and Lucene-Java (p. 3).
- Setup: GPT-4o mini, temperature 0, $0.15 / $0.60 per 1M input / output tokens. The baseline was re-run with the same LLM, three times, averaged (p. 3).
- Results in Table II (p. 3), explained below. GenTag weighted F1 = 0.90.
- Example, Fig. 1 (p. 4): Jackrabbit issue JCR-667, a spelling mistake "Trasaction". Human label is REFACTORING. GenTag agrees. The baseline calls it a bug because it has no refactoring label.
- Cost: $1.56 for 5,591 issues, about $0.0003 per issue (p. 4).

**II-C. Analysis of IRBL benchmark datasets (p. 4)**

The five datasets as the paper describes them:

| Dataset | What the paper says (p. 4) |
| --- | --- |
| Zhou et al. [3] | 3,479 bug reports, four open-source Java projects |
| Ye et al. [21] | "over 22,000" bug reports, six large open-source Java projects (22,747 in Table IV) |
| Bench4BL [18] | 10,019 bug reports, 51 open-source Java projects |
| GHRB [22] | 131 recent bug reports, 16 Java projects (GitHub) |
| BeetleBox [23] | 19,146 unique bug reports after removing duplicates from 23,782, 29 projects, five languages (Java, C++, Python, Go, JavaScript) (p. 4, footnote 2) |

- The paper does not list the project names of any dataset, and does not say which tracker (Jira, Bugzilla, GitHub) each uses. Only hints: Fig. 3 is a Birt issue with a numeric id 224502 from the Ye et al. data (p. 9); GHRB is "GitHub Recent Bugs" (p. 4).
- Second validation (p. 4): a stratified random sample of 382 issues from the five datasets (95% confidence, 5% margin of error, sampled in proportion to dataset size). Two authors labeled independently with Herzig's guidelines and resolved disagreements by discussion. Krippendorff's alpha = 0.842. GenTag vs. the consensus: weighted F1 0.93 (Table III).

**II-D. Prevalence of mislabeled issues (p. 4)**

- Table IV: non-bug share from 29.01% (GHRB) to 44.01% (Zhou et al.), unweighted mean 34.82%.
- The authors read this as "roughly one-third of the issues labeled as bugs are actually non-bug reports" (p. 4), in line with Herzig et al.
- New benchmarks (GHRB 2024, BeetleBox 2025) are not cleaner than old ones.
- There is no per-project rate and no breakdown by the 13 categories anywhere in the paper.

### III. Impact of mislabeled issues on performance of IRBL techniques (pp. 4-10)

**III-A. IRBL techniques (pp. 4-5)**

- Selection rules (p. 4): public working code; localizes a report within 80 seconds; file-level; supports Java.
- Six techniques (p. 5): VSM (TF-IDF + cosine), BugLocator (rVSM + similar past bugs), BLUiR (structured BM25), BRTracer (segments + stack traces), DreamLoc (Wide and Deep neural model, needs training), GenLoc (embedding retrieval + LLM that explores code with functions).
- DreamLoc and GenLoc use the original code. BugLocator, BLUiR, BRTracer come from Bench4BL [18]; VSM from Widyasari et al. [20] (p. 5).
- GenLoc is by the same first authors (ref [17], p. 12).

**III-B. Dataset, configurations and evaluation metrics (pp. 5-6)**

- Only Ye et al. is used for RQ2. Reasons given (p. 5): most widely used; big enough to train DreamLoc; GHRB is too small; Bench4BL and Zhou et al. have several projects with fewer than 100 reports; BeetleBox is built for cross-project use.
- Split: by issue creation time, first 60% history/training, last 40% test (p. 5).
- Three configurations (p. 5):
  - ORIG: everything kept.
  - TC (Test-Cleaned): non-bugs removed from test only.
  - FC (Fully-Cleaned): non-bugs removed from both parts.
- ORIG vs TC shows the effect of noise in the test set (all six techniques). TC vs FC shows the effect of noise in history/training (only BugLocator, BRTracer, DreamLoc, because the other three do not use history) (p. 6).
- GenLoc was run three times (p. 6).
- Metrics (p. 6): Accuracy@k for k = 1, 5, 10 (at least one buggy file in the top k); MRR (mean of 1 / rank of the first correct file).

**III-C. Statistical test (pp. 6-7)**

- Per-issue reciprocal rank (RR) values are tested. Anderson-Darling shows they are not normal, so non-parametric tests are used. Alpha = 0.05 (p. 6).
- ORIG vs TC is a "partially overlapping" comparison: real bugs are in both sets (paired), non-bugs are only in ORIG (unpaired). Wilcoxon needs fully paired data and Mann-Whitney needs fully independent data, so neither fits (p. 6).
- They use the partially overlapping samples rank test of Derrick et al. [55], T_RNK1 (equal variances) or T_RNK2 (unequal), chosen by a Brown-Forsythe test. Effect size is Cohen's d = 2t / sqrt(nu) (pp. 6-7).
- Cohen's d thresholds they use (p. 7): below 0.2 trivial; 0.2-0.5 small; 0.5-0.8 medium; 0.8-1.3 large; 1.3 or more very large.
- Monte Carlo check for classifier errors (p. 7): flip labels at random. False-negative and false-positive rates each take 1%, 3%, 5%, 8%, 10%, so 25 combinations. 1,000 perturbed datasets each, so 25,000 datasets and 150,000 technique-level evaluations. The 10% ceiling was chosen because it is above GenTag's observed error (0.93 on the manual sample).
- TC vs FC: same test issues, so fully paired. Wilcoxon signed-rank plus rank-biserial correlation r_b. Thresholds (p. 7): below 0.1 trivial; 0.1-0.3 small; 0.3-0.5 medium; 0.5 or more large.
- Inter-technique: every pair of techniques on the same issues, within ORIG and within TC. Wilcoxon, Holm-Bonferroni correction over the 15 pairs in each configuration, rank-biserial effect size (p. 7).

**III-D. Result analysis (pp. 7-10)**

Intra-technique, ORIG vs TC:
- All six techniques lose on every metric when non-bugs leave the test set (p. 7).
- Accuracy@1 falls by 29.26% (VSM), 10.31% (BugLocator), 9.40% (BLUiR), 10.02% (BRTracer), 6.46% (DreamLoc), 5.40% (GenLoc) (p. 7). These are relative changes, not percentage points.
- MRR differences are significant for all six, effect sizes 0.15-0.26 (p. 8).
- This disagrees with Kochhar et al. and Widyasari et al., who saw minimal or non-significant changes. The authors' explanation is the bigger, more diverse benchmark (pp. 7-8, p. 10).
- Practical relevance argument: "83.01% of practitioners consider a bug successfully localized when the correct file appears within the top five ranked results" (p. 8, citing [63]).
- Why VSM is hit hardest (p. 8): Table VII shows non-bugs give 53% of VSM's top-1 hits although they are about one third of the benchmark. Manual look at cases: non-bug reports often name UI labels, method names or field identifiers that match code tokens, so lexical matching finds the file easily. Fig. 3 (p. 9) is the example: Birt issue 224502 asks to rename the "Data Field" label.
- The authors admit the effect sizes are "generally small" but argue they still matter for developer effort and for program repair tools built on top of localization (pp. 8-9).
- Monte Carlo (p. 9): significance (p < 0.05) held in 100% of trials for every technique. 95% intervals of relative MRR change: VSM [-22.17%, -16.52%], BugLocator [-8.31%, -6.10%], BLUiR [-7.70%, -5.60%], BRTracer [-7.92%, -5.79%], DreamLoc [-5.18%, -3.45%], GenLoc [-5.23%, -3.64%].

Intra-technique, TC vs FC (pp. 9-10):
- BugLocator: tiny drops. BRTracer: tiny gains or no change. DreamLoc: clear drop, Accuracy@1 down 12.10% and MRR down 6.98% (p. 9).
- Authors' guess for DreamLoc: a neural model gains from more training data even if some of it is mislabeled; removing a third of the data hurts (p. 9). They say the real reasons "are beyond the scope of this study" (p. 9).
- All three differences are statistically significant (p. 9, Table IX).

Inter-technique (pp. 9-10):
- They compare on ORIG and TC only, not FC (p. 9).
- 14 of 15 pairs are significant (p < 0.001) on both ORIG and TC. The one exception, BLUiR vs BRTracer, is not significant on either (p = 0.060 ORIG, p = 0.243 TC) (p. 9).
- So the order and the significance pattern are the same before and after cleaning. Only effect sizes move (p. 10).
- VSM vs the others: effect sizes 0.74-0.89 on ORIG, and they grow for four of five pairs after cleaning (p. 10).
- DreamLoc's advantage over BugLocator / BLUiR / BRTracer grows: 0.22 to 0.26, 0.16 to 0.20, 0.16 to 0.20 (p. 10).
- GenLoc's advantage shrinks slightly: vs VSM 0.74 to 0.71, BugLocator 0.35 to 0.34, BLUiR 0.28 to 0.27, BRTracer 0.31 to 0.30, DreamLoc 0.16 to 0.13. It stays significantly best (p. 10).

### IV. Discussion (pp. 10-11)

- Mislabeling is persistent, also in new datasets. Treating tracker labels as ground truth is questioned (p. 10).
- Non-bug reports "tend to be easier to localize than genuine bug reports", so they make results look too good (p. 10).
- Recommendation 1: validate issue labels when building a benchmark (p. 10).
- Recommendation 2: clean the evaluation set, but do not blindly clean history/training data. "dataset cleaning should distinguish between ensuring valid evaluation ground truth and preserving potentially useful historical/training information" (p. 10).
- Recommendation 3: use correctly labeled data and account "for statistical dependencies when comparing localization approaches" (p. 11).
- Practical side: worse rankings mean more code inspection effort and weaker program repair (p. 11).

### V. Threats to validity (p. 11)

- Internal: classifier correctness. Mitigated by the Herzig evaluation, the 382-issue sample and the Monte Carlo analysis. They admit that GenTag's errors "may be associated with issue characteristics that also influence localization performance", and that studying such systematic errors is future work (p. 11).
- Other dataset biases are named but not studied: "tangling (i.e., incorrect ground truth) and localization hints" (p. 11). They argue these are the same in noisy and clean sets, so the comparison still holds, though absolute values may shift.
- Construct: Accuracy@k and MRR are standard (p. 11).
- External: impact study is on one dataset, six Java projects. May not hold for industrial systems, other languages, other techniques (p. 11).

### VI. Related work (pp. 11-12)

- Four neighbouring areas: spectrum-based localization, IRBL, issue localization (all issue types, finer granularity), issue resolution (patch generation) (p. 11).
- Dataset-quality studies named: [1], [2], [20], [118]-[120] (p. 12). Kim and Lee [118], "Are datasets for IRBL techniques trustworthy? Impact analysis of bug types on IRBL", is a paper we should also look at.

### VII. Conclusion and future work (p. 12)

- Repeats the headline numbers: 29.01%-44.01%, mean 34.82%; Accuracy@1 drops 5.40%-29.26%; MRR drops 4.68%-21.74% (p. 12).
- Future work: method-level and change-set-level localization; other programming languages (p. 12).

### Appendices

- None. Pages 12-14 are the reference list (121 references).

## Tables and figures explained

**Table I (p. 2). Comparison with prior studies.** Kochhar et al. and Widyasari et al. only did intra-technique comparison. This paper adds established benchmarks, DL/LLM techniques, inter-technique comparison and overlap-aware statistics. Meaning: the novelty claim is about scale and statistics, not about discovering the problem.

**Table II (p. 3). Classifier quality on Herzig's 5,591 issues.**

| Approach | Bug P / R / F1 | Not-bug P / R / F1 | Weighted P / R / F1 |
| --- | --- | --- | --- |
| GPT-like model | 0.61 / 0.98 / 0.76 | 0.99 / 0.67 / 0.80 | 0.86 / 0.78 / 0.78 |
| GenTag-Herzig | 0.91 / 0.65 / 0.76 | 0.84 / 0.96 / 0.90 | 0.86 / 0.85 / 0.85 |
| GenTag | 0.83 / 0.88 / 0.86 | 0.94 / 0.90 / 0.92 | 0.90 / 0.90 / 0.90 |

What it means:
- The baseline calls almost everything a bug (bug recall 0.98, bug precision 0.61). It would under-count mislabeling.
- Herzig's raw guidelines make the LLM too strict: it misses 35% of real bugs (bug recall 0.65). So the prompt edits matter a lot. The classifier is sensitive to prompt wording.
- GenTag on this set: of the issues it calls BUG, 17% are not bugs (precision 0.83). Of real bugs, 12% are thrown out (recall 0.88). This is not a small error for a tool that then defines the "clean" test set.
- The prompt was tuned on this same dataset ("we refined the guidelines through prompt engineering", p. 2), so 0.90 is likely optimistic. Table III is the fairer check.

**Fig. 1 (p. 4).** JCR-667, a spelling fix. Shows the kind of issue that is filed as Bug but is refactoring.

**Table III (p. 4). GenTag on 382 hand-labeled issues from the five benchmarks.**

| Class | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| Bug | 0.96 | 0.93 | 0.95 | 262 |
| Not Bug | 0.85 | 0.93 | 0.89 | 120 |
| Weighted | 0.93 | 0.93 | 0.93 | 382 |

What it means:
- Human consensus says 120 of 382 = 31.4% are non-bugs (my calculation from the Support column). This is the only human estimate of prevalence on the actual benchmarks.
- Not-bug precision 0.85: about 15% of the issues GenTag removes as "non-bug" are real bugs by human judgment.
- Bug recall 0.93: about 7% of real bugs are removed from the clean test set.
- My back-calculation: GenTag flags about 0.93 x 120 / 0.85 = 131 of 382 = about 34% as non-bug, against the human 31.4%. So the 34.82% headline is probably a few points too high. The paper does not make this comparison.

**Table IV (p. 4). Prevalence.**

| Dataset | Year | Issues | Bug % | Non-bug % |
| --- | --- | --- | --- | --- |
| Zhou et al. | 2012 | 3,479 | 55.99% | 44.01% |
| Ye et al. | 2015 | 22,747 | 65.42% | 34.58% |
| Bench4BL | 2018 | 10,019 | 69.29% | 30.71% |
| GHRB | 2024 | 131 | 70.99% | 29.01% |
| BeetleBox | 2025 | 19,146 | 64.21% | 35.79% |

What it means:
- 34.82% is the plain mean of the five percentages. It gives the 131-issue GHRB the same weight as the 22,747-issue Ye et al. Weighted by size I get about 34.9%, so the choice does not change the message (my calculation).
- These are GenTag's labels, not human labels, and carry the error rates of Table III.
- Bench4BL is the closest to our benchmark in style (many projects, Java). Its rate is 30.71%.
- No per-project numbers.

**Table V (p. 8). Accuracy@k, ORIG vs TC.**

| Technique | Acc@1 ORIG / TC / Diff | Acc@5 ORIG / TC / Diff | Acc@10 ORIG / TC / Diff |
| --- | --- | --- | --- |
| VSM | 3.52% / 2.49% / -29.26% | 8.53% / 6.62% / -22.39% | 12.17% / 9.62% / -20.95% |
| BugLocator | 23.37% / 20.96% / -10.31% | 45.32% / 42.11% / -7.08% | 55.57% / 52.57% / -5.40% |
| BLUiR | 25.33% / 22.95% / -9.40% | 48.19% / 45.24% / -6.12% | 58.11% / 54.89% / -5.54% |
| BRTracer | 24.95% / 22.45% / -10.02% | 47.96% / 44.81% / -6.57% | 58.07% / 54.98% / -5.32% |
| DreamLoc | 28.62% / 26.77% / -6.46% | 54.52% / 52.35% / -3.98% | 64.74% / 63.23% / -2.33% |
| GenLoc | 40.55% / 38.36% / -5.40% | 61.24% / 58.49% / -4.49% | 67.00% / 64.41% / -3.87% |

What it means:
- "Diff (%)" is a relative change. In absolute terms the drops are about 1 to 3 percentage points. Example: GenLoc Acc@1 loses 2.19 points; VSM loses 1.03 points. VSM's "-29.26%" looks dramatic only because its base is tiny (3.52%).
- The drop gets smaller as k grows and as the technique gets stronger. Stronger, more semantic methods depend less on easy lexical matches.
- VSM here is extremely weak (Acc@1 3.52%) next to BugLocator (23.37%), which is built on VSM. The paper does not comment on this gap.

**Table VI (p. 8). MRR, ORIG vs TC.**

| Technique | ORIG | TC | Diff | p | Effect size (Cohen's d) |
| --- | --- | --- | --- | --- | --- |
| VSM | 0.069 | 0.054 | -21.74% | <0.001 | 0.26 |
| BugLocator | 0.341 | 0.314 | -7.92% | <0.001 | 0.22 |
| BLUiR | 0.362 | 0.335 | -7.46% | <0.001 | 0.23 |
| BRTracer | 0.360 | 0.333 | -7.50% | <0.001 | 0.22 |
| DreamLoc | 0.406 | 0.387 | -4.68% | <0.001 | 0.15 |
| GenLoc | 0.493 | 0.469 | -4.87% | <0.001 | 0.17 |

What it means:
- Absolute MRR drops are 0.015 to 0.027. Small.
- By the paper's own thresholds (p. 7), d = 0.15 (DreamLoc) and 0.17 (GenLoc) are "trivial", and the other four are "small". The text says "generally small" (p. 8) and does not say two are trivial.
- p < 0.001 with a test set of several thousand issues is expected even for tiny effects. The effect size is the number to read.
- The smallest MRR drop is DreamLoc (4.68%), the largest is VSM (21.74%).

**Fig. 2 (p. 8).** Curve of reciprocal rank against rank. Only shows that 1/rank falls fast at the top. No data.

**Table VII (p. 8). Share of top-ranked hits that come from bug vs non-bug reports (%).**

| Technique | Type | @1 | @2 | @3 | @4 | @5 |
| --- | --- | --- | --- | --- | --- | --- |
| VSM | bug / non-bug | 47 / 53 | 49 / 51 | 51 / 49 | 50 / 50 | 51 / 49 |
| BugLocator | bug / non-bug | 59 / 41 | 60 / 40 | 61 / 39 | 61 / 39 | 62 / 38 |
| BLUiR | bug / non-bug | 60 / 40 | 61 / 39 | 61 / 39 | 62 / 38 | 62 / 38 |
| BRTracer | bug / non-bug | 60 / 40 | 60 / 40 | 61 / 39 | 62 / 38 | 62 / 38 |
| DreamLoc | bug / non-bug | 62 / 38 | 63 / 37 | 63 / 37 | 63 / 37 | 64 / 36 |
| GenLoc | bug / non-bug | 63 / 37 | 63 / 37 | 63 / 37 | 63 / 37 | 63 / 37 |

What it means:
- Non-bugs are about one third of the data (34.58% for Ye et al. overall). If they were as hard as bugs they would give about 35% of the hits. They give 37%-41% for five techniques and 53% for VSM. So non-bugs are easier for everyone, and much easier for pure lexical matching.
- This is the mechanism behind the whole paper: non-bug issues name the code they want changed.
- The exact non-bug share of the test split is not given, so the size of the over-representation cannot be computed exactly.

**Fig. 3 (p. 9).** Birt issue 224502, "BIRT aggregate dialog 'Data Field' label incorrect". A UI label rename filed as a bug. The label text matches a code token, so VSM ranks the right file high.

**Table VIII (p. 10). Accuracy@k, TC vs FC.**

| Technique | Acc@1 TC / FC / Diff | Acc@5 TC / FC / Diff | Acc@10 TC / FC / Diff |
| --- | --- | --- | --- |
| BugLocator | 20.96% / 20.81% / -0.72% | 42.11% / 41.58% / -1.26% | 52.57% / 52.09% / -0.91% |
| BRTracer | 22.45% / 22.82% / 1.65% | 44.81% / 44.81% / 0.00% | 54.98% / 55.21% / 0.42% |
| DreamLoc | 26.77% / 23.53% / -12.10% | 52.35% / 47.40% / -9.46% | 63.23% / 58.49% / -7.50% |

**Table IX (p. 10). MRR, TC vs FC.**

| Technique | TC | FC | Diff | p | Effect size (rank-biserial) |
| --- | --- | --- | --- | --- | --- |
| BugLocator | 0.314 | 0.311 | -0.96% | <0.001 | 0.141 |
| BRTracer | 0.333 | 0.334 | 0.30% | <0.001 | 0.216 |
| DreamLoc | 0.387 | 0.360 | -6.98% | <0.001 | -0.121 |

What Tables VIII and IX mean:
- Removing non-bugs from the history barely changes the two heuristic techniques. Non-bug history is neither helpful nor harmful to them.
- For DreamLoc the drop from cleaning training data (Acc@1 -3.24 points) is bigger than the drop from cleaning the test set (-1.85 points). Cleaning training data costs more than the noise did.
- After full cleaning DreamLoc's Acc@1 (23.53%) is only 0.71 points above BRTracer (22.82%). On ORIG the gap was 3.67 points. So the "ranking does not change" claim is only tested on ORIG and TC; under FC the neural-vs-heuristic gap nearly closes at top-1. The paper does not run the inter-technique test on FC.
- The signs of the effect sizes look inconsistent: BugLocator's MRR goes down but its effect size is positive (0.141), the same sign as BRTracer whose MRR goes up. The paper does not explain the sign convention for this table.

**Table X (p. 11). Pairwise comparison of techniques, MRR, ORIG vs TC.** Effect size is rank-biserial; positive means Technique 2 is better.

| Pair | ORIG p / effect | TC p / effect |
| --- | --- | --- |
| VSM - BugLocator | <0.001 / 0.87 large | <0.001 / 0.88 large |
| VSM - BLUiR | <0.001 / 0.86 large | <0.001 / 0.88 large |
| VSM - BRTracer | <0.001 / 0.87 large | <0.001 / 0.89 large |
| VSM - DreamLoc | <0.001 / 0.89 large | <0.001 / 0.91 large |
| VSM - GenLoc | <0.001 / 0.74 large | <0.001 / 0.71 large |
| BugLocator - BLUiR | <0.001 / 0.09 trivial | <0.001 / 0.09 trivial |
| BugLocator - BRTracer | <0.001 / 0.17 small | <0.001 / 0.19 small |
| BugLocator - DreamLoc | <0.001 / 0.22 small | <0.001 / 0.26 small |
| BugLocator - GenLoc | <0.001 / 0.35 medium | <0.001 / 0.34 medium |
| BLUiR - BRTracer | 0.060 / -0.03 trivial (not sig.) | 0.243 / -0.02 trivial (not sig.) |
| BLUiR - DreamLoc | <0.001 / 0.16 small | <0.001 / 0.20 small |
| BLUiR - GenLoc | <0.001 / 0.28 small | <0.001 / 0.27 small |
| BRTracer - DreamLoc | <0.001 / 0.16 small | <0.001 / 0.20 small |
| BRTracer - GenLoc | <0.001 / 0.31 medium | <0.001 / 0.30 small |
| DreamLoc - GenLoc | <0.001 / 0.16 small | <0.001 / 0.13 small |

What it means:
- No pair flips direction or significance. This is the honest core result: mislabeling did not change who wins.
- Effect-size shifts are 0.00 to 0.04. Only one label changes (BRTracer vs GenLoc, medium to small, 0.31 to 0.30), and that is a threshold artefact. The paper gives no confidence intervals for these effect sizes, so we cannot tell if shifts of 0.01-0.04 are real.
- One oddity: VSM vs GenLoc has a smaller effect (0.74) than VSM vs DreamLoc (0.89), although GenLoc has the higher MRR. Not explained.

## Key findings to cite (with page numbers)

- Across five IRBL benchmarks with over 55,000 issue reports, an LLM classifier judged 29.01%-44.01% of issues labeled as bugs to be non-bugs, mean 34.82% (p. 1, p. 4 Table IV).
- Per dataset: Zhou et al. 44.01%, Ye et al. 34.58%, Bench4BL 30.71%, GHRB 29.01%, BeetleBox 35.79% (p. 4 Table IV).
- The classifier (GenTag, GPT-4o mini, 13 Herzig categories, 3-run majority vote) reaches weighted F1 0.90 on Herzig et al.'s 5,591 hand-labeled issues (p. 3 Table II) and weighted F1 0.93 on 382 hand-labeled benchmark issues (p. 4 Table III). Cost about $0.0003 per issue (p. 4).
- Two authors labeled the 382 issues independently; Krippendorff's alpha 0.842 (p. 4).
- Removing non-bugs from the test set lowers Accuracy@1 by 5.40%-29.26% and MRR by 4.68%-21.74% (relative) across six techniques; all MRR differences significant, effect sizes 0.15-0.26 (pp. 7-8, Tables V and VI).
- Non-bug reports are about one third of the benchmark but give 53% of VSM's top-1 hits and 37%-41% of the other techniques' top-1 hits (p. 8, Table VII).
- Removing non-bugs from history/training data has almost no effect on BugLocator and BRTracer, but lowers DreamLoc's Accuracy@1 by 12.10% and MRR by 6.98% (pp. 9-10, Tables VIII and IX).
- 14 of 15 technique pairs differ significantly on both the original and the test-cleaned data; the order of techniques does not change, only effect sizes shift (pp. 9-11, Table X).
- Results hold under random label flips of up to 10% in each direction: significance kept in 100% of 25,000 simulated datasets (p. 9).

## Quotable sentences

> "These datasets generally collect fixed issues labeled 'bugs', assuming that these labels are correct" (p. 1)

> "roughly one-third of the issues labeled as bugs are actually non-bug reports" (p. 4)

> "the assumption of clean ground truth in IRBL datasets does not always hold" (p. 4)

> "our results suggest that these reports tend to be easier to localize than genuine bug reports" (p. 10)

> "These findings highlight the importance of validating issue labels during benchmark construction to ensure the reliability of IRBL performance evaluations." (p. 10)

> "dataset cleaning should distinguish between ensuring valid evaluation ground truth and preserving potentially useful historical/training information" (p. 10)

> "Although mislabeling does not change the overall ordering of techniques or the statistical significance of pairwise comparisons, it influences the magnitude of their performance differences." (p. 12)

> "GenTag's classification errors may be associated with issue characteristics that also influence localization performance. Investigating the impact of such systematic errors is beyond the scope of this study" (p. 11)

Note: the extracted text has broken spacing in places. Check each quote against the PDF before using it.

## Methodology weaknesses and things glossed over

- The "mislabeled" label is itself an LLM prediction, not a human judgment. Only 382 of 55,522 issues (0.7%) were checked by people. Every prevalence and impact number rests on GenTag.
- GenTag's non-bug precision is 0.85 on the benchmark sample (p. 4). About 15% of the "removed" issues are real bugs. The paper never restates the prevalence with this error taken out. The human rate in the sample is 31.4%, a few points under the 34.82% headline (my calculation).
- The Monte Carlo check only flips labels at random. Real classifier errors are not random: reports that are short, vague, or name code elements are probably both harder to classify and easier or harder to localize. The authors admit this (p. 11) but it is the main risk to the impact result.
- The prompt was engineered on the Herzig dataset and then scored on the same dataset (pp. 2-3). No held-out split is described. The 0.90 on Table II is likely optimistic. Table II also shows that the un-edited guidelines drop bug recall to 0.65, so results depend strongly on prompt wording.
- The manual raters are two of the authors. The paper does not say if they were blind to GenTag's output.
- The stratified sample is proportional to dataset size, so GHRB (131 issues) gets about one sampled issue and Zhou et al. about 24 (my calculation). Per-dataset accuracy cannot be judged from the paper; it is only "in the replication package" (p. 4). The 44.01% figure for Zhou et al. is the most extreme and the least validated.
- No per-project mislabel rates and no breakdown over the 13 categories. We cannot learn from the paper which kinds of non-bug (feature, refactoring, improvement, docs, build, test) dominate. Only two examples are shown (a spelling fix and a UI label rename).
- The classifier sees only title and description (p. 3). It does not see the fix commit, comments, or priority. Herzig's human raters may have used more context; the paper does not discuss this difference.
- "Performance or compatibility improvements" fall under IMPROVEMENT, so they are NOT BUG (p. 3). Whether a performance regression is a bug is a real judgment call. The paper does not discuss borderline classes.
- Impact (RQ2) is measured on one dataset only (Ye et al., six Java projects). Bench4BL, the multi-project Jira-style benchmark closest to ours, was only classified, not used for impact.
- Test set sizes for ORIG and TC are never given. The non-bug share in the 40% test split is not given. Whether the 60/40 split is per project or global is not stated. No per-project results.
- Effect sizes are small or trivial by the paper's own scale (Table VI), but the abstract says performance is "significantly" reduced. With thousands of test issues, p < 0.001 is almost automatic.
- Headline drops are relative percentages. Absolute drops are 1-3 points of Accuracy@k and 0.015-0.027 MRR.
- The inter-technique claim ("ranking unchanged") is tested on ORIG and TC only. On FC, DreamLoc's lead over BRTracer nearly disappears at top-1 (Table VIII), and this is not tested.
- No confidence intervals on the effect sizes in Table X. Shifts of 0.01-0.04 are presented as meaningful.
- Sign convention of effect sizes in Table IX is unclear (BugLocator decreases but has a positive effect size).
- VSM is unusually weak (MRR 0.069). The largest headline number (-21.74%) comes from this weakest baseline. No sanity check of the VSM implementation is reported.
- GenLoc is the authors' own technique (ref [17]). It was run three times but how the three runs were combined for the tests is not stated.
- Wrong ground-truth files (tangled commits) and localization hints in the report text are named as other biases but left out (p. 11). The paper cannot say whether non-bug issues also have noisier fix-file sets.
- No explanation of why earlier studies found no significant effect beyond "our dataset is larger" (p. 10). Different test, different classifier and different VSM code are equally possible reasons.
- Run-to-run agreement of GenTag across the three trials is not in the paper, only in the replication package (p. 3).

## Open questions the paper leaves

- Does the one-third rate hold on Jira data with issuetype = Bug, where the tracker already offers Improvement, New Feature and Task as separate types? The paper gives no tracker-level split. Our 38,001-issue benchmark could answer this directly.
- What are the per-project rates, and do they vary a lot? Our 27 projects could show the spread.
- Which non-bug categories dominate (feature, improvement, refactoring, docs, build, test)? Not reported. We could report the 13-way distribution.
- Are non-bug issues also the ones with larger or noisier fix-file sets? The paper keeps tangling out of scope. We have 1-10 fix commits per issue and could cross the two.
- Do systematic classifier errors (not random flips) change the conclusion? Needs a larger human-labeled set or a second, independent classifier.
- Does the ranking stay stable for modern LLM-agent localizers beyond GenLoc, and on fully cleaned data?
- Does the effect hold outside Java and at method level? Listed as future work (p. 12).
- Is the non-bug vs bug gap explained by simple report features (code identifiers in the text, stack traces, length)? The paper only shows examples. A feature-level analysis would say whether "easy because it names the code" is the real cause.
- Should performance issues count as bugs? Not discussed.

## How we can use it

- **Related-work sentence (draft):** Issue-tracker labels are a known weak point of bug-localization benchmarks: Asad et al. (2026) classify the reports of five benchmarks with an LLM and estimate that 29%-44% of issues labeled as bugs are not bugs, and that removing them lowers MRR by 5%-22% for six techniques without changing their order.
- **Method to borrow:**
  - Run a GenTag-style classifier on our 38,001 issues. At about $0.0003 per issue the cost is roughly $11 (my estimate; if the quoted cost is per run, three runs is about $34). The prompt is said to be in the replication package [26] (p. 3).
  - Report results on both the full set and a "confirmed bug" subset, as ORIG vs TC.
  - Keep non-bug issues in any history/retrieval corpus and only filter the evaluation set (their recommendation, p. 10).
  - Validate with a stratified human-labeled sample, two raters, Krippendorff's alpha, and report per-class precision and recall.
  - Use the partially overlapping samples test [55] when comparing a full set against its cleaned subset, instead of Wilcoxon or Mann-Whitney.
  - Add a label-flip sensitivity analysis, but go further than they did and test non-random errors.
- **Compare with our results:**
  - Our mislabel rate vs their 30.71% for Bench4BL and 34.82% mean.
  - Our drop in Hit@k / MRR after cleaning vs their 1-3 point absolute drops.
  - Whether our ranking of methods is stable, as theirs was.
  - Check overlap first: Herzig's validation set uses HTTPClient, Jackrabbit and Lucene-Java (p. 3). If any of these is among our 27 projects, Herzig's human labels give us free ground truth for those issues.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: gives a concrete gap for a benchmark-validity contribution (framing b). They leave open per-project rates, category breakdown, tangling, Jira-typed trackers and non-Java systems. Their finding that rankings do not change is also a warning: a study that only repeats "noise exists" is incremental.
  - R1.1: the "non-bug reports are easier" mechanism is the same risk as retrieved incidents looking useful only because the query text names the answer. We should check for this kind of lexical shortcut in our own evaluation.
  - R3.13: a model for replicable LLM labeling: fixed model and temperature, three runs with majority vote, released prompt and per-trial outputs.
  - Also helps R3.9 (how to validate an LLM judge) and R3.12 (repeat runs), though these were not in the task list.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- One real link. Under GenTag's prompt, "performance or compatibility improvements" belong to the IMPROVEMENT category, which is mapped to NOT BUG (p. 3). So a performance issue filed as a Jira Bug may be removed as "mislabeled" by this kind of cleaning. If the thesis or the benchmark study looks at performance bugs, a blind use of this classifier could delete exactly those issues. Performance regressions need their own rule.
- Apart from that: No direct link. The paper has no tracing, logs, metrics or telemetry.

## To verify

- arXiv id (hint: 2611.05314), posting date (hint: November 2026) and venue. None of these is printed in the extracted text.
- Year 2026: inferred from reference dates only (p. 13).
- Replication package URL. The text breaks it over two lines: "https://github.com/mou23/Mislabeling-in-IRB" + "L." (p. 13, ref [26]). Probably `https://github.com/mou23/Mislabeling-in-IRBL`. Open it to confirm.
- Whether the package releases per-issue GenTag labels for the five benchmarks, the classifier code, and the 382 human labels. The paper only says it holds the full prompt (p. 3), the three trials and agreement analysis (p. 3), dataset-specific precision / recall / F1 (p. 4) and the technique inclusion decisions (p. 5).
- Project lists and tracker types of the five datasets. The paper gives none. From memory (not from this paper): Ye et al. is AspectJ, Birt, Eclipse Platform UI, JDT, SWT, Tomcat, mostly Bugzilla; Bench4BL is Apache / Commons / JBoss / Spring projects on Jira. Check the original dataset papers before writing this anywhere.
- Overlap between our 27 projects and (a) Bench4BL, (b) Herzig's HTTPClient / Jackrabbit / Lucene-Java.
- Whether the $1.56 cost is for one classification pass or all three (p. 4 does not say).
- Table I was partly garbled in extraction (the tick and cross marks). My reading: both prior studies have a tick only for intra-technique comparison. Check against the PDF.
- Figures 1-3 are text boxes and a curve; their text was recovered, but mixed into nearby lines. Fig. 2 has no data values.
- Equations 2-6 (pp. 6-7) were garbled in extraction. Take the test formulas from Derrick et al. [55], not from these notes.
- Sign convention of the effect sizes in Table IX.
- All quotes: spacing in the extracted text is broken in places, so compare with the PDF.
