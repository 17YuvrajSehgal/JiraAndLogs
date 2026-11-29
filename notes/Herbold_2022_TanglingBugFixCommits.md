# Tangling in bug-fixing commits: line-level labelled data set (LLTC4J)

## Citation

- **APA:** Herbold, S., Trautsch, A., Ledel, B., Aghamohammadi, A., Ghaleb, T. A., Chahal, K. K., Bossenmaier, T., Nagaria, B., Makedonski, P., Ahmadabadi, M. N., Szabados, K., Spieker, H., Madeja, M., Hoy, N., Lenarduzzi, V., Wang, S., Rodríguez-Pérez, G., Colomo-Palacios, R., Verdecchia, R., ... Erbel, J. (2022). A fine-grained data set and analysis of tangling in bug fixing commits. *Empirical Software Engineering*. https://doi.org/10.1007/s10664-021-10083-5 (year, DOI, volume and article number: see "To verify")
- **In-text:** (Herbold et al., 2022)
- **PDF:** `referenced-research-papers/Herbold_2022_TanglingBugFixCommits.pdf`
- **Version:** Preprint (arXiv 2011.06244, per task metadata). The file is the journal manuscript template: "Empirical Software Engineering manuscript No. (will be inserted by the editor)", "Received: date / Accepted: date" (p. 1). It is NOT the typeset journal version. All page numbers below are pages of this 55-page preprint and will differ from the journal. Some numbers in the abstract differ from the body (see "To verify"), so the published abstract must be checked before quoting.
- **Cite key:** herbold2022tangling

```bibtex
@article{herbold2022tangling,
  author  = {Herbold, Steffen and Trautsch, Alexander and Ledel, Benjamin and Aghamohammadi, Alireza and Ghaleb, Taher Ahmed and Chahal, Kuljit Kaur and Bossenmaier, Tim and Nagaria, Bhaveet and Makedonski, Philip and Ahmadabadi, Matin Nili and Szabados, Kristof and Spieker, Helge and Madeja, Matej and Hoy, Nathaniel and Lenarduzzi, Valentina and Wang, Shangwen and Rodr{\'i}guez-P{\'e}rez, Gema and Colomo-Palacios, Ricardo and Verdecchia, Roberto and Singh, Paramvir and Qin, Yihao and Chakroborti, Debasish and Davis, Willard and Walunj, Vijay and Wu, Hongjun and Marcilio, Diego and Alam, Omar and Aldaeej, Abdullah and Amit, Idan and Turhan, Burak and Eismann, Simon and Wickert, Anna-Katharina and Malavolta, Ivano and Sul{\'i}r, Mat{\'u}{\v{s}} and Fard, Fatemeh and Henley, Austin Z. and Kourtzanidis, Stratos and Tuzun, Eray and Treude, Christoph and Shamasbi, Simin Maleki and Pashchenko, Ivan and Wyrich, Marvin and Davis, James and Serebrenik, Alexander and Albrecht, Ella and Aktas, Ethem Utku and Str{\"u}ber, Daniel and Erbel, Johannes},
  title   = {A Fine-grained Data Set and Analysis of Tangling in Bug Fixing Commits},
  journal = {Empirical Software Engineering},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {10.1007/s10664-021-10083-5}
}
```

Author list (48 names, order as on p. 1) is taken from the preprint. Year, volume, number, pages are left empty on purpose: the preprint does not show them. Journal name is on p. 1; the DOI comes only from the task metadata.

## Why it matters for our paper (2–4 lines)

This is the standard reference for noise in "files changed by the fix commit = buggy files" ground truth. Our benchmark (38,001 bug reports, 27 projects, ground truth = non-test source files changed by the linked fix commits) uses exactly this assumption. The paper tells us how much noise remains after we drop test and documentation files: for file-level bug localization, 7%–21% of production file changes contain no bug-fixing line, and 9%–23% of bugs are affected (p. 33, Table 6). We use it in the threats-to-validity and benchmark-construction sections, and to justify our filtering rules.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical (registered report) + data set (LLTC4J) |
| Data source | Bug-fixing commits of Apache Java projects, with issue types and issue-commit links already validated by hand in Herbold et al. (2019) (p. 16). Bug ids are Apache Jira keys (IO-466, NET-270; p. 36) |
| Scope (country, system, domain) | Mature open-source Java, Apache Software Foundation only (p. 17) |
| Period | Project histories from 2001 up to 2018/2019 (Table 3, p. 25). Labelling May 16 – Oct 14, 2020; data correction Nov 25, 2020 – Jan 21, 2021 (pp. 19, 21) |
| Sample size (N, unit) | 2,328 bugs, 3,498 commits, 289,904 changed lines, 28 projects (23 complete, 5 partial) (pp. 8, 25, 26). 144,863 of the lines are in Java production files (Table 4, p. 26) |
| Main method | Crowd labelling by researchers ("research turk"). Each commit labelled by 4 people, each changed line gets one of 6 labels, consensus = at least 3 of 4 agree (p. 19) |
| Evaluation (metric, baseline) | Share of lines per label (overall and per commit median with CI), Fleiss' kappa, estimated random-mislabel rate, "problematic tangling" ranges per research use case. No baseline system; compared with prior tangling studies |
| Main finding (one line, with number) | Only 25.1% of all changed lines in bug-fix commits fix the bug; in production code files it is 49.2% of lines (median 75.0% per commit). For file-level bug localization 7%–21% of production file changes are noise (pp. 26–28, 33) |

## Section-by-section notes

### Abstract (pp. 4–5)

- A tangled commit addresses more than one concern at once. If you study bugs from such commits, you also study non-bug changes (p. 4).
- Method: crowdsourced manual labelling of every changed line; 4 labellers per line; 3 of 4 = consensus (pp. 4–5).
- Stated results: 17%–32% of all changes fix the bug; 66%–87% in production code files; about 11% of lines are hard to label; 3%–47% of data is noisy without manual untangling, depending on the use case (p. 5).
- These abstract ranges do NOT match the body (22%–38%, 69%–93%, 2%–47%). See "To verify".
- Keywords include "registered report" (p. 5).

### 1 Introduction (pp. 5–8)

- Mislabelled bug data hurts program repair, bug localization and defect prediction. Two sources: commits wrongly marked as bug fixes (Herzig et al., 2013), and commits where not all changes are the fix (p. 5).
- The usual shortcut is to "assume that all changes in the bug fixing commit are part of the bug fix" (p. 5). This is exactly what our benchmark does at file level.
- Four gaps in prior work (pp. 5–6): (1) only samples, or many commits left unlabelled; (2) mixed granularity (commit vs file) and mixed scope, so prevalence is unclear. Kochhar et al. (2014) found 28% of file changes tangled, Mills et al. (2020) found 50%, Herzig and Zeller (2013) gave a lower bound of 15% of commits (p. 6); (3) little is known about what kinds of change are tangled, and the two larger studies contradict each other (Mills reports six times more refactoring than Nguyen) (p. 6); (4) results are coarse (commit or file level).
- Three ways people handle the problem today (pp. 6–7): seeded bugs (clean, but not real, and "bug localization or defect prediction cannot be evaluated based on seeded bugs", p. 6); no/heuristic untangling (ManyBugs, Bugs.jar, all defect prediction data sets); manual untangling (Defects4J, BugsJS, Mills et al. 2020), which is the gold standard but only samples.
- Footnote 3 (p. 7): Mills et al. flagged all pure additions as tangled. Useful for bug localization (an added file cannot be found from the report), but it is not real untangling.
- Contributions (p. 8): the LLTC4J corpus (2,328 bugs, 28 projects, 3,498 commits, 289,904 lines); evidence that most changes in bug-fix commits are tests or documentation; the idea of "problematic tangling" per use case; mislabel rate "about 7.9%" and 14.3% of production lines without agreement; first use of the "research turk" method. 45 participants became co-authors (p. 8).

### 2 Related Work (pp. 8–12)

- 2.1 Magnitude of tangling (pp. 9–11):
  - Kawrykow and Robillard (2011): up to 15.5% of all commits are non-essential (p. 9).
  - Herzig and Zeller (2013): 3,047 bug-fix commits, 2,498 could not be classified; 298 tangled vs 251 not; so "at least 15%" (p. 9).
  - Nguyen et al. (2013): 297 of 1,296 bug-fix commits tangled (22%). By type: 4.9% unrelated improvements, 1.1% refactoring, 1.8% formatting, 3.5% documentation (computed by Herbold et al. from Nguyen's Table III; p. 9 and footnote 6).
  - Kochhar et al. (2014): 100 bugs; 358 of 498 file changes were corrective, so 28% of file changes tangled (p. 10). This is a bug localization study at file level.
  - Kirinuki et al. (2014, 2016): heuristic-selected samples, cannot be read as prevalence (p. 10).
  - Tao and Kim (2015): 78 of 453 commits tangled, about 17%, sampling unclear (p. 10).
  - Wang et al. (2019): 50 known-tangled commits, pairs of students (p. 10).
  - Mills et al. (2020): 803 bugs, 15 Java projects; only 1,154 of 2,311 file changes contributed to the fix (50% tangled). Of tangled changes: 31% tests, 9% refactoring, 8% documentation, 47% code additions. Because additions were all flagged, Herbold et al. put Mills' true range at 32%–50% (p. 11).
- 2.2 Data sets (pp. 11–12): Defects4J and BugsJS are clean but restricted (single commit, failing test required; BugsJS also at most 3 files and 50 lines, no refactoring). They are samples, not all bugs of a project.
- 2.3 Research gap (p. 12): no firm estimate of prevalence or of types of tangled change.

### 3 Research Protocol (pp. 12–25)

- Pre-registered (Herbold et al., 2020, OSF) (p. 12). Deviations are listed in 3.8.
- 3.2 RQs and hypotheses (pp. 12–14):
  - RQ1: what share of changed lines in bug-fix commits contributes to the fix, and can we identify them?
  - H1: fewer than 40% of changed lines contribute to the fix. Derived from Mills et al. (2018): 496 of 1,344 file changes contributed (p. 13).
  - H2: no consensus on at least 10.5% of lines. The threshold is twice the 5.23% expected if each labeller errs randomly 10% of the time (Eq. 1, p. 13). The 10% was "our intuition" (p. 13). The registered value was 16%, a calculation error with n=5 (footnote 7, p. 13).
  - RQ2/H3: does a leaderboard (author order by commits labelled) motivate people to label more than the required 200 commits? (pp. 13–14).
- 3.4 Variables (pp. 14–16): per commit, percentage of lines that are bug fix, whitespace, documentation, refactoring, test, unrelated improvement, no consensus. Extra non-consensus categories added after registration: "Test/Doc/Whitespace" (all four labels are one of these three) and "No bug fix" (nobody chose bug fix).
  - Two views: all changes, and only Java production code files. The second view matters because non-production code "can be easily determined automatically" by file ending and path (p. 15). It measures "the amount of noise that cannot be automatically removed" (p. 16).
  - Table 1 (p. 15) gives the path regexes for test, documentation/example and other non-production folders.
  - Production code in other languages (for example JavaScript in JSPWiki) is not counted as production, so production code is slightly underestimated (p. 16).
- 3.5.1 Bugs (pp. 16–17): source is Herbold et al. (2019): 39 Apache projects, hand-validated issue types and issue-commit links; 10,878 validated bug-fix commits for 6,533 bugs (p. 16). Multi-commit bugs are allowed, as long as each commit fixes one bug: 2,283 issues in 6,393 commits. 254 bugs excluded because their commits fix several bugs. Target pool: 6,279 bugs in 10,389 commits (p. 17). Only about a third was finally labelled (see 4.1.1).
- 3.5.2 Participants (pp. 17–18): need a CS degree or 1 year of Java. Co-authorship needs at least 200 labelled commits and at least 70% agreement with consensus.
- 3.6.1 Data collection (pp. 19–20): labellers see the textual diff of all commits of one bug. Six labels: contributes to bug fix; whitespace only; documentation; refactoring; test; unrelated improvement. Tool (VisualSHARK) offers one-click labelling of a whole file, and pre-labels for documentation (regex), whitespace, and refactoring (RefactoringMiner 1.0). Labellers pick the project, bugs are drawn randomly inside it, and bugs cannot be skipped (to avoid cherry-picking easy bugs).
- 3.6.3 Data correction (pp. 20–21): a tool bug possibly corrupted 28,827 lines (about 10%) where added and deleted line numbers overlapped. Co-authors relabelled. 43 issues were lost. Consensus-ratio and participation analysis (Section 5.1) was done before the correction.
- 3.7 Analysis plan (pp. 21–24): data not normal, so median, MAD and CI of the median. Fleiss' kappa for agreement (Table 2 scale, p. 22). Random-mislabel probability estimated from minority votes in consensus lines (3 agree, 1 differs), with Agresti-Coull intervals. Expected number of no-consensus lines under pure random error = n·6·p²·(1−p)² (Eq. 5, p. 23). Bonferroni over 45 intervals, confidence level 0.998 each (p. 24).
- 3.8 Deviations (pp. 24–25): timeline, corrected H2 threshold, production-code view, whitespace split from documentation, extra non-consensus analysis, random-mislabel estimate.

### 4 Experiments for RQ1 (pp. 25–38)

- 4.1.1 Demographics (p. 26): 79 registered, 15 dropped out, 64 labelled. 17,656 individual commit labellings. Only 3,498 commits reached 4 labellers (1,389 had one, 683 two, 303 three). Fleiss' kappa = 0.67, "substantial agreement".
- Table 3 (p. 25): 28 projects, 2,328 of 3,269 bugs and 3,498 of 4,855 commits completed. Five projects incomplete: archiva (3/278 bugs), deltaspike (6/146), eagle (2/111), jspwiki (1/144), systemml (6/279). Biggest complete ones: ant-ivy 404 bugs, commons-math 234, wss4j 150, commons-lang 147.
- 4.1.2 Content of commits (pp. 26–29): see tables below. Main points:
  - All changes: bug fix 25.1%, test 39.6%, documentation 14.0%, whitespace 4.1%, refactoring 1.8%, unrelated improvement 0.5%, no consensus (with at least one bug-fix vote) 8.9% (Table 4, p. 26; text pp. 26–27).
  - Production code: bug fix 49.2%, documentation 21.7%, whitespace 7.4%, refactoring 3.7%, unrelated 0.6%, no consensus 14.3% (Table 4, p. 26; text p. 28).
  - Per commit: median 25.0% of all changed lines are bug fix; in production files the median is 75.0% (p. 28).
  - Why 75.0% (median per commit) but 49.2% (share of all production lines): most commits are close to 100% bug-fix in production code, but a tail of commits with low percentages (these are the large ones in line count) pulls the pooled line share down (p. 28).
  - Share of commits that contain each kind of tangled change in production files (Fig. 2a ">0" column, p. 27; text pp. 28–29): documentation 49.4%, whitespace 46.9%, refactoring 7.8%, unrelated improvement 2.9%, no-consensus lines 29.7%. No commit is pure whitespace (p. 29).
  - Full consensus on all lines for 71.3% of commits (p. 29).
  - RefactoringMiner 1.0 pre-labels were often wrong: 21.6% of the 23,682 lines it marked as refactoring got a consensus label of bug fix (p. 29).
- 4.1.3 Disagreements (pp. 29–31): random-mistake probability 7.5% overall, 9.0% in production code (p. 29). Observed no-consensus lines are far more than random error predicts (Fig. 3, Table 5). The disagreement is mostly "bug fix vs refactoring vs unrelated improvement" (p. 30). Survey: 35 of 48 participants with at least 200 commits answered; 55% said they were unsure in 11%–20% of lines, another 20% said 21%–30% (p. 30, Fig. 4 caption p. 31).
- 4.2.1 Prevalence (p. 31): bug-fixing lines per commit between 22% and 38% (all changes). Production code: "between 60% and 93%" in the running text, "between 69% and 93%" in the summary box on the same page. H1 not rejected.
- 4.2.2 Impact of tangling (pp. 32–33). Key definitions:
  - Benign tangling = does not hurt the research use. Problematic tangling = "results in noise within the data without manual intervention" (p. 32).
  - Bug localization: changes outside production files are irrelevant "as these changes are ignored for the bug localization anyways. Within production code files, all tangling is irrelevant, as long as a single line in a file is bug fixing, assuming that the bug localization is at the file level" (p. 32). So a production file change is problematic only if it has NO bug-fixing line.
  - Defect prediction: assumes a modern SZZ that ignores whitespace, documentation and auto-detectable refactoring, plus a non-production filter. For fix labels the situation is the same as bug localization. Unrelated improvements and undetected refactorings can also create wrong bug-inducing commits. Commit-level features (Kamei et al., 2013) are computed on all changes, so there all tangling is problematic (pp. 32–33).
  - Program repair: refactoring and unrelated improvements in production code are problematic (p. 32).
  - Table 6 (p. 33) gives the ranges. Lower bound: all no-consensus lines are bug fixes and all refactorings are auto-detectable. Upper bound: no-consensus lines are unrelated improvements and refactorings are not detectable (p. 33).
- 4.2.3 Reliability (p. 34): with 4 labellers and 3-of-4 consensus, expected wrong consensus labels = 111 lines, error rate 0.09%. With 2 labellers who must agree it would be about 0.37%. H2 rejected for all changes (8.9% < 10.5%) but the 10.5% level is exceeded in production code (14.3%).
- 4.2.4 Comparison to prior work (pp. 34–35): their program-repair range 12%–35% is consistent with Herzig and Zeller's 15% lower bound. When they copy the Kochhar/Mills setting (all Java files, tests included, file-level bug localization) they get 39%–48% problematic file changes. This matches Mills et al. (32%–50%) and does not confirm Kochhar et al. (28%) (p. 35). They may underestimate refactoring and unrelated improvements, because many hide in no-consensus lines (p. 35).
- 4.2.5 Corner cases (pp. 36–37):
  - A validated bug with a validated link can still have a fix commit that changes only tests (IO-466: already fixed as a side effect of IO-423) (p. 36).
  - A linked commit can change only the change log; the real fix is in the parent commit, which did not mention the issue (NET-270) (p. 36). This is a missing link, so the true buggy files are lost.
  - "New block problem" (Fig. 5, p. 37): wrapping `a.foo()` in a null check makes the line a whitespace-only change, yet it is part of the fix. So whitespace filters can remove real fix lines, and removing pure additions (as Mills et al. do) can also remove real fixes.
- 4.2.6 Implications (pp. 37–38): "Heuristics are effective!" Most tangling is removed by filtering non-production files and whitespace/documentation changes. "Heuristics are imperfect!" Up to 47% may still be affected. Tools named in footnote 17 (p. 38): pycoSHARK, VisualSHARK, inducingSHARK.
- 4.2.7 Summary (p. 38): 22%–38% overall, 69%–93% in production code.

### 5 Experiments for RQ2 (pp. 38–41)

- Gamification (author order by number of commits). Most people stopped near 200–250 commits. The top five labelled 5,467 commits, 5.4 times the minimum (p. 40). 14 of 26 participants with at least 250 commits answered Q2; 3 said "No" and 3 "Unsure" (p. 40). So 7%–13% of participants were motivated (p. 40). H3 not rejected (p. 41).
- All participants above 200 commits reached at least 70% consensus (pp. 38–39).
- Not relevant for our benchmark, except as a model of how to run a multi-rater labelling study.

### 6 Threats to Validity (pp. 41–45)

- Construct (pp. 41–42): six labels may inflate no-consensus counts; minority votes are assumed to be random mistakes; no learning-curve analysis; labellers may accept pre-labels; gamification results may be biased because participants knew it was studied; survey answered by the authors themselves.
- Conclusion (p. 42): authors claim "There are no threats to the conclusion validity of our study."
- Internal (pp. 43–44): commit size is the main worry. Fig. 9 relates lines changed in production files and number of commits per bug to the share of bug-fix lines and no-consensus lines. Result: "no pattern within the data that is related to the size and that no clear correlation is visible"; only "very weak linear correlations that are significant" (p. 43), significant at p < 0.01 only because of the data volume (p. 44 caption). No per-project analysis, to avoid unplanned subgroup analysis (p. 43). Tangling inside one line is not captured (labellers were told to mark such lines as bug fix) (p. 43). No disagreement-resolution phase (p. 43).
- External (pp. 44–45): mature Apache Java only; purposive sampling; open source only.
- Reliability (p. 45): labellers are fellow researchers, but diverse.

### 7 Conclusion (pp. 45–46)

- Summary (p. 45): most tangling is benign and found by heuristics; problematic tangling can still give up to 47% noise; about 14% of production lines have active disagreement.
- Future work (pp. 45–46): re-check past studies done on tangled data; inspect no-consensus lines; study whether tangled doc/test changes are related to the fix; tangling per project needs independent data; tangling outside bug-fix commits; other languages; closed source.

### Appendices (pp. 52–55)

- A (p. 52): the instruction email. Labellers were asked to report wrong issue-commit links or issues that are not bugs.
- B (pp. 53–54): Table 7 (pairwise mislabel probabilities in production code) and Table 8 (all observed label combinations in no-consensus lines).
- C (pp. 54–55): recruitment over time (Fig. 10), driven by MSR, ICSE, ASE, SCAM/ICSME 2020 and Twitter.

## Tables and figures explained

**Table 1 (p. 15) – path regexes for non-production code.** Folder names for tests (`test`, `tests`, `testing`, `src/it`, ...), documentation/examples (`doc`, `docs`, `example(s)`, `sample(s)`, `demo`, `tutorial`, ...) and other (`_site`, `gen-java`, `external`, ...). Validated by hand in earlier work for these Apache projects. Meaning for us: this is the same kind of filter we already apply (drop test and doc files). The list is project-specific (for example `derbyTesting`, `nifi-mock`), so a generic regex on other projects will miss some folders.

**Table 3 (p. 25) – labelled data per project.** 2,328 of 3,269 bugs and 3,498 of 4,855 commits. Mean is about 1.5 commits per bug. 23 projects are complete, so there is no selection of easy bugs inside them. The Commons family dominates (17 of 28 projects are `commons-*`), which are small libraries.

**Table 4 (p. 26) – line labels over all data.** Counts and shares:

| Label | All changes (289,904) | Production code (144,863) | Other Java code (111,826) |
| --- | --- | --- | --- |
| Bug fix | 72,774 (25.1%) | 71,343 (49.2%) | 361 (0.3%) |
| Test | 114,765 (39.6%) | 8 (0.0%) | 102,126 (91.3%) |
| Documentation | 40,456 (14.0%) | 31,472 (21.7%) | 749 (0.7%) |
| Refactoring | 5,297 (1.8%) | 5,294 (3.7%) | 3 (0.0%) |
| Unrelated improvement | 1,361 (0.5%) | 824 (0.6%) | 11 (0.0%) |
| Whitespace | 11,909 (4.1%) | 10,771 (7.4%) | 781 (0.7%) |
| Test/Doc/Whitespace (no consensus, none is bug fix) | 4,454 (1.5%) | 0 (0.0%) | 4,454 (4.0%) |
| No bug fix (no consensus, nobody chose bug fix) | 13,052 (4.5%) | 4,429 (3.1%) | 1,754 (1.6%) |
| No consensus (at least one bug-fix vote) | 25,836 (8.9%) | 20,722 (14.3%) | 1,587 (1.4%) |

What it means:
- Only one changed line in four is the fix. Test lines are more common than fix lines (39.6% vs 25.1%). Any ground truth that keeps test files is mostly not about the bug.
- After dropping non-production files, about half of the remaining lines are confirmed fix lines. Almost all of the rest is documentation (comments/Javadoc inside source files, 21.7%), whitespace (7.4%) or undecided (14.3%). Confirmed refactoring plus unrelated improvement is only 4.3% of production lines (p. 28).
- So in production code the confirmed "wrong concern" code changes are small. The real uncertainty is the 14.3% of lines where labellers disagree, and these are mostly fix-vs-refactoring-vs-unrelated disputes.
- 289,904 − 144,863 − 111,826 = 33,215 lines are in non-Java files (my subtraction; the paper says 256,689 lines were Java code, p. 28).

**Fig. 2a (p. 27) – per-commit percentages.** Median share of bug-fix lines per commit: 25.0% (MAD 34.8, CI [22.2, 29.2]) for all changes; 75.0% (MAD 37.1, CI [70.6, 79.2]) for production code. Test median 13.0% (CI [0.0, 23.4]), documentation 10.2% (CI [7.8, 12.5]) for all changes. All other medians are 0. The ">0" column (share of commits with at least one such line in production code): bug fix 95.5%, documentation 49.4%, whitespace 46.9%, no consensus 29.7%, refactoring 7.8%, no bug fix 5.8%, unrelated 2.9%, test 0.1%.

What it means: the MADs are huge (about 35 points), so the "typical commit" hides a wide spread. The 95.5% figure means that about 4.5% of commits have no consensus bug-fix line in production code at all. The denominator of the ">0" column is not stated clearly (all 3,498 commits, or only those that touch production code). Figures 2b and 2c (histograms and boxplots) are not recoverable from the text; the text says the all-changes histogram peaks near 0% and the production histogram peaks near 100% with a long tail (p. 28).

**Fig. 3 (p. 29) – expected vs observed no-consensus lines.** Bars not recoverable from text. Message: observed is well above what random mislabels would give (p. 29).

**Table 5 (p. 30) – expected vs observed double mislabels in production code.** Expected under random error vs observed: bug fix 847 vs 12,837; documentation 3 vs 3,987; refactoring 570 vs 6,700; unrelated 821 vs 8,251; whitespace 42 vs 3,951; test 5 vs 252. Meaning: observed disagreement is 10 to 1000 times larger than chance. Labellers actively disagree about what counts as part of the fix. This is a property of the task, not sloppiness.

**Table 6 (p. 33) – problematic tangling by research use.** This is the key table for us.

| Research topic | Bugs | File changes (production) |
| --- | --- | --- |
| Program repair | 12%–35% | 9%–32% |
| Bug localization | 9%–23% | 7%–21% |
| Defect prediction (bug fix) | 3%–23% | 2%–21% |
| Defect prediction (inducing) | 5%–24% | 3%–18% |
| Defect prediction (total) | 8%–47% | 5%–39% |

What it means for file-level ground truth like ours:
- Bug localization row: between 7% and 21% of changed production files are false positives as "buggy files", meaning they contain no line that fixes the bug. Between 9% and 23% of bugs have this problem. My reading is that "Bugs" means bugs with at least one such file; the paper does not define the column in words.
- The range is not a confidence interval. It is a best case / worst case over the no-consensus lines (all bug fix vs all unrelated) and over whether refactorings can be auto-detected (p. 33). The truth is somewhere inside.
- These numbers already assume non-production files were removed. Without that, in the Kochhar/Mills setting with all Java files, it is 39%–48% (p. 35). So dropping tests cuts file-level noise roughly in half or better.
- If refactoring detection were added to bug localization data, the numbers would fall to the "defect prediction (bug fix)" row, 3%–23% of bugs and 2%–21% of files (p. 33). The lower bound improves a lot, the upper bound not at all. The authors warn that automated refactoring detection "may be unreliable and could lead to wrong filtering of lines that actually contribute to the bug fix" (p. 33).
- Defect prediction total (8%–47% of bugs, 5%–39% of files) is the worst because wrong inducing commits are added on top. Inducing values are only the extra commits affected beyond the fix commits (Table 6 caption).

**Table 7 (p. 53) – pairwise random-mislabel probabilities, production code.** A true refactoring line is mislabelled as bug fix 13.7% of the time; a true unrelated improvement as bug fix 18.5%. A true bug-fix line is mislabelled as refactoring 3.6% or unrelated 4.2%. Meaning: single labellers lean toward calling things "bug fix", so one-person labelling would overstate the fix share.

**Table 8 (pp. 53–54) – label combinations in no-consensus lines.** Top rows: "2 bug fix, 2 refactoring" 3,680 lines (14.6%); "2 bug fix, 2 unrelated" 3,516 (14.0%); "1 refactoring, 1 unrelated, 2 bug fix" 1,971 (7.8%). The first three rows alone are 36.4% of no-consensus lines, all of them fix-vs-refactor-vs-unrelated ties.

**Fig. 9 (p. 44) – size vs tangling.** Scatter plots with regression lines; the r values are in the figure and are not in the extracted text. The text says correlations are very weak though significant (p. 43). Meaning: in this data, larger fixes are not clearly more tangled in percentage terms. But see weaknesses: a constant percentage on a bigger commit still means more false-positive files in absolute count, and the paper does not give file-level noise by commit size.

**Figs. 4, 6, 7, 8, 10** – survey and participation plots (pp. 31, 39, 40, 55). Contents not recoverable beyond the captions and the text quoted above.

## Key findings to cite (with page numbers)

- Corpus: 2,328 bugs, 28 Apache Java projects, 3,498 commits, 289,904 changed lines, each line labelled by four people (pp. 8, 19, 25, 26).
- Source data had issue types and issue-commit links validated by hand for 39 Apache projects (p. 16). So the reported noise is on top of clean links.
- Consensus rule: at least 3 of 4 labellers agree (p. 19). Fleiss' kappa = 0.67 (p. 26).
- 25.1% of all changed lines in bug-fix commits are bug-fix lines; 39.6% are test changes; 14.0% documentation (p. 26).
- In production code files: 49.2% bug fix, 21.7% documentation, 7.4% whitespace, 4.3% refactoring plus unrelated improvements, 14.3% no consensus (Table 4, p. 26; p. 28).
- Per commit: median 25.0% bug-fix lines overall, 75.0% in production code files (p. 28).
- Authors' estimate: 22%–38% of changed lines contribute to the fix overall; 69%–93% in production code (summary boxes pp. 31, 38).
- File-level bug localization: 7%–21% of production file changes and 9%–23% of bugs are problematically tangled (Table 6, p. 33). With all Java files (tests kept): 39%–48% of file changes (p. 35).
- Defect prediction: 2%–21% of file changes for fix labels, 5%–39% in total including inducing commits; 8%–47% of bugs in total (Table 6, p. 33).
- Tangled change types in production code by share of commits: documentation 49.4%, whitespace 46.9%, refactoring 7.8%, unrelated improvement 2.9% (Fig. 2a, p. 27).
- Random mislabel rate per labeller: 7.5% overall, 9.0% in production code (p. 29). Expected error of consensus labels: 0.09% (111 lines); with two agreeing labellers about 0.37% (p. 34).
- No consensus on 8.9% of all lines and 14.3% of production lines, mostly from real disagreement, not chance (pp. 30, 34).
- RefactoringMiner 1.0: 21.6% of 23,682 lines it flagged as refactoring were bug fixes by consensus (p. 29).
- No clear relation between commit size (or number of commits per bug) and share of bug-fix lines; only very weak correlations (p. 43).
- Validated bug + validated link can still give a fix commit with no production change (IO-466, NET-270) (p. 36).

## Quotable sentences

> "A common approach to obtain information about bug fixes is to mine software repositories for bug fixing commits and assume that all changes in the bug fixing commit are part of the bug fix" (p. 5)

> "For bug localization, tangling outside of production code files is also irrelevant, as these changes are ignored for the bug localization anyways. Within production code files, all tangling is irrelevant, as long as a single line in a file is bug fixing, assuming that the bug localization is at the file level." (p. 32)

> "Any analysis that should target production code but does not carefully remove tests cannot be trusted, because test changes are more common than bug fixing changes." (p. 38)

> "Heuristics are imperfect! Depending on the use case and the uncertainty in our data, up to 47% could still be affected by tangling, regardless of the heuristics used to clean the data." (p. 38)

> "As researchers, we should be skeptical and assume that unvalidated data is likely very noisy and a severe threat to the validity of experiments, until proven otherwise." (p. 33)

> "This shows that even if the issue types and issue links are manually validated, there may be false positives in the bug fixing commits, if there is no check that production code is modified." (p. 36)

Note: the PDF text extraction dropped many spaces. I restored spaces in these quotes; check exact wording against the PDF before pasting into the paper.

## Methodology weaknesses and things glossed over

- **No direct file-level table.** The paper never prints "X of Y production files have no bug-fix line". File-level noise appears only as the Table 6 ranges (7%–21%). There is no count of files, no number of files per bug, and no distribution. For our use this is the most important number and it is the least documented.
- **The ranges are bounds, not estimates.** Lower and upper bounds come from extreme assumptions about no-consensus lines. A 3x spread (7% to 21%) gives little guidance. There is no central estimate.
- **Unclear how refactoring detection enters the bug localization row.** The text says bug localization would drop to the defect-prediction fix row (2%–21%) with automated refactoring detection (p. 33). The exact rule for when a file counts as problematic under each assumption is not written out. One has to use the replication kit to reproduce it.
- **Abstract and body disagree.** Abstract: 17%–32%, 66%–87%, 3%–47%, "about 11%" hard lines (p. 5). Body: 22%–38%, 69%–93%, 2%–47%, 8.9% / 14.3% (pp. 31, 33, 34, 38). Also "60% and 93%" vs "69% and 93%" on the same page (p. 31), and mislabel rate "about 7.9%" (p. 8) vs 7.5% / 9.0% (p. 29). Likely leftovers from before the data correction. We must cite body numbers and check the journal version.
- **Small inconsistency in line counts.** Text says "11,826 lines in other code files" (p. 28) but Table 4 says 111,826 (p. 26). The table value is the one that sums correctly to 256,689 Java lines.
- **Only about a third of the planned data was labelled.** Target was 6,279 bugs in 39 projects (p. 17); result is 2,328 bugs in 28 projects (p. 25). The paper does not say which 11 projects were never started or why. Labellers chose projects themselves (p. 20), so the finished projects are not a random subset. Small `commons-*` libraries dominate.
- **Commits fixing several bugs were excluded** (254 bugs, p. 17). These are tangled by definition, so prevalence is likely understated for data sets that keep them. Our benchmark does not exclude them as far as I know.
- **Commit-size analysis is thin.** Only Pearson correlations on percentages (Fig. 9). Nothing on whether big commits have more false-positive files, which is what matters for file-level ground truth. The gap between 49.2% (pooled lines) and 75.0% (median per commit) already shows that large commits have a lower fix share (p. 28), which sits oddly next to "no pattern related to size" (p. 43).
- **No per-project results**, by design, to avoid subgroup analysis (p. 43). So we cannot tell whether noise is concentrated in a few projects.
- **"Documentation" inside production files is a big bucket (21.7%)** and is treated as benign. For bug localization at file level that is fine only if the file also has a fix line. A file changed only in Javadoc is a false positive. The paper does not report how many such files exist.
- **Labellers had no project knowledge and no way to run code.** Consensus of four outsiders is treated as ground truth. Developers were not asked.
- **Possible "default to bug fix" bias** is admitted but not measured (p. 34). Table 7 shows mislabels lean toward bug fix.
- **No disagreement resolution** (p. 43), so 14.3% of production lines stay undecided.
- **Tool bug corrupted about 10% of lines** (p. 20). Fixed by relabelling, but the agreement analysis in Section 5.1 used pre-correction data (p. 21).
- **"There are no threats to the conclusion validity"** (p. 42) is a strong claim for a study with ad-hoc bounds and post-registration changes.
- **Java and Apache only.** Apache has strict issue tracking, so tangling elsewhere may be higher. The authors say so (pp. 44–46).

## Open questions the paper leaves

- What is the point estimate (not just bounds) of production files with no bug-fix line, and how does it change with the number of files per fix? — We could compute it from the public LLTC4J data for the projects that overlap with our benchmark.
- Does file-level noise grow with the number of fix commits per issue (we allow 1–10)? — The paper only says no clear correlation for line percentages (p. 43). We can measure it on LLTC4J and report it.
- How does tangling differ across projects? — Left open on purpose (p. 46). Our 27-project benchmark could test this on independent data, which is what the authors ask for.
- Does this noise change the ranking of bug localization or retrieval methods, or only the absolute scores? — The paper cites Kochhar, Herzig and Mills for effects but does not test it (p. 33). We could re-score our methods on the LLTC4J-clean subset vs the raw ground truth.
- How much noise is there when issue types and links are NOT validated by hand (our case)? — Not covered. The paper's numbers are a lower bound for us.
- Are tangled documentation/test changes related to the fix or fully unrelated? (p. 46) — Not for us.
- Does it generalize beyond Java, Apache, open source? (p. 46) — Partly: our benchmark is also mostly Apache Jira, so the paper transfers well to us but we add nothing on generality.
- Why do labellers disagree on 14.3% of production lines? (p. 46) — Not for us.

## How we can use it

- **Related-work sentence (draft):** "Ground truth mined from fix commits is noisy: in a line-level manual study of 3,498 bug-fixing commits from 28 Apache Java projects, only 25.1% of changed lines fixed the bug, and even after test and documentation files are removed, 7%–21% of the changed production files contain no bug-fixing line (Herbold et al., 2022)." (numbers from pp. 26, 33; check against journal version)
- **Method to borrow:**
  - Their "problematic vs benign tangling per use case" framing (p. 32). We should state which tangling is problematic for file-level retrieval: only files with no fix line.
  - Path regexes for test/doc/example/generated folders (Table 1, p. 15), to compare with our own filter.
  - A check that every linked fix commit changes at least one production file (p. 36). Issues whose commits touch only tests or change logs should be dropped or flagged.
  - If we ever do human labelling: 4 raters, 3-of-4 consensus, report kappa, and report no-consensus items separately (pp. 19, 22, 34).
  - Do not rely on RefactoringMiner-style filters without checking (pp. 29, 33). Do not treat whitespace-only edits as always irrelevant (p. 37).
- **Compare with our results:**
  - Their projects are Apache Jira projects, like most of ours. Where projects overlap, we can use LLTC4J line labels to mark each of our ground-truth files as "has a fix line" or not, and report our own file-level false-positive rate as a point estimate. This would turn a cited threat into a measured one.
  - For the "precedent = earlier issue whose fix changed the same file" definition: with 7%–21% of files being false positives per fix, some precedent links will be created by files that were only reformatted, commented or refactored in the earlier fix. Frequently touched files will create many such false precedents. We should report how many precedent links rest on a single shared file and test a stricter rule (for example, a shared file that is not the only link, or one validated on the LLTC4J subset).
  - Our ground truth uses unvalidated issue types and links, so the paper's range is a floor for our noise, not a ceiling.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (supports a benchmark-validity contribution: we can quantify ground-truth noise instead of ignoring it); R1.1 (usefulness of a retrieved incident defined by shared changed file needs this caveat and a measured noise rate); R3.13 (replicability: public data set and replication kit, and a documented filtering rule we can cite and mirror).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about version-control ground truth for bug data, not about traces, logs or metrics. One indirect lesson carries over: any benchmark where an agent is scored against "what the fix commit changed" (for example performance-fix PRs checked against tracing signals) inherits the same tangling noise, so the scored target should be limited to production code and checked for commits with no real fix in them.

## To verify

- Publication details: year (2022), volume, issue/article number and DOI are not in this preprint. DOI 10.1007/s10664-021-10083-5 and "Empirical Software Engineering 2022" come from the task metadata only. Confirm on the publisher page and fill the BibTeX fields.
- Author name spellings and order against the published version (extraction lost diacritics; I wrote Rodríguez-Pérez, Sulír, Strüber, Tuzun/Tüzün from pp. 1–4). Whether initials such as "Taher A. Ghaleb", "Nathaniel G. Hoy", "James C. Davis" are used in the journal.
- Abstract numbers in the journal version: the preprint abstract says 17%–32%, 66%–87%, about 11%, 3%–47% (p. 5); the body says 22%–38%, 69%–93%, 8.9%/14.3%, 2%–47% (pp. 31, 33, 34, 38). Check which the published paper uses before citing the abstract.
- p. 31: "between 60% and 93%" in the text vs "between 69% and 93%" in the box. Probably a typo; check the journal.
- p. 28: "11,826 lines in other code files" vs 111,826 in Table 4 (p. 26). Probably a typo in the text.
- Table 6: exact definition of the "Bugs" column and of when a file change counts as problematic under the lower/upper bound. Not stated in words; check the replication kit (https://github.com/sherbold/replication-kit-2020-line-validation, p. 26).
- Fig. 2a ">0" column: denominator (all commits or only commits with production changes) is not stated.
- Fig. 9: Pearson r values are only in the figure, which the text extraction dropped. Read them from the PDF.
- Figs. 2b, 2c, 3, 4, 6, 7, 8, 10: plots not recoverable from text; I used only captions and the running text.
- Which 11 of the 39 source projects have no labelled data: not stated in the paper.
- Exact wording of all quotes (spaces were restored by hand from garbled extraction).
- Whether the replication kit moved to Zenodo as promised in footnote 14 (p. 26).
