# Using bug report similarity to enhance bug localisation (Davies, Roper, Wood, WCRE 2012)

## Citation

- **APA:** Davies, S., Roper, M., & Wood, M. (2012). Using bug report similarity to enhance bug localisation. In *2012 19th Working Conference on Reverse Engineering* (pp. 125-134). IEEE. https://doi.org/10.1109/WCRE.2012.22
- **In-text:** (Davies et al., 2012)
- **PDF:** `referenced-research-papers/Davies_2012_BugReportSimilarity.pdf`
- **Version:** published (IEEE Xplore copy; header "2012 19th Working Conference on Reverse Engineering", DOI printed on p. 1). Page numbers in these notes are PDF pages 1-10. Printed page numbers are 125-134 (PDF p. 1 = 125).
- **Cite key:** davies2012bugreportsimilarity

```bibtex
@inproceedings{davies2012bugreportsimilarity,
  author    = {Davies, Steven and Roper, Marc and Wood, Murray},
  title     = {Using Bug Report Similarity to Enhance Bug Localisation},
  booktitle = {2012 19th Working Conference on Reverse Engineering},
  year      = {2012},
  pages     = {125--134},
  publisher = {IEEE},
  doi       = {10.1109/WCRE.2012.22}
}
```

Authors, affiliation (University of Strathclyde, Glasgow), venue line and DOI are read from p. 1. Pages 125-134 are read from the page footers. Publisher, month and location are not confirmed from the text (see To verify).

## Why it matters for our paper (2-4 lines)

This is an early measurement of what past fixed bug reports add to fix localization. It is useful for us mainly because of one honest finding: most of the gain did not come from text similarity to past reports. A much simpler signal, "this method had a bug before", gave about the same gain (pp. 8-9). It also shows the shape of the effect: a few bugs improve a lot, many get slightly worse (p. 7, Table VI Wilcoxon). This supports framing (a), "when does incident memory help and when does it hurt". Use in related work and in the motivation for a "which bugs benefit" analysis.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical / method |
| Data source | Dit et al. feature-location dataset (bug descriptions + fixed methods, manually verified), plus extra training bugs mined by the authors from SVN commit comments (p. 4) |
| Scope (country, system, domain) | 4 open-source Java projects: ArgoUML, JabRef, jEdit, muCommander. Method-level localization (p. 4) |
| Period | Bugs raised and fixed between two releases per project, e.g. ArgoUML 0.20 to 0.22, jEdit 4.2 to 4.3 (p. 4, Table I). No calendar dates given |
| Sample size (N, unit) | 372 evaluated bugs (91 + 39 + 150 + 92). 731 additional training-only bugs (266 + 34 + 314 + 117). 22,931 methods in total (p. 4, Table I; totals are my sums) |
| Main method | One C4.5 decision tree per method, trained on TF-IDF terms of past bug reports, answers "is this bug related to this method?". Its yes/no output splits the list of an IR baseline into two parts (pp. 3-4) |
| Evaluation (metric, baseline) | Rank of the first relevant method (FRM), counts in top-1/10/100/1000, MRR, paired t-test and Wilcoxon. Baseline: TF-IDF similarity between bug report and method source ("Source") (pp. 5-7) |
| Main finding (one line, with number) | Combined approach raises top-1 from 6 to 27 bugs and top-10 from 50 to 57 of 372 (p. 6). A "method had any earlier bug" split does about as well (pp. 8-9) |

## Section-by-section notes

Note on quotes: the text extraction has wide spaces and broken words ("lo calisation"). Quotes below have spacing repaired; wording is unchanged.

### Abstract (p. 1)

- IR bug localization treats source code as the corpus and the bug report as the query.
- Idea: duplicate bug reports can be found by similar wording, and duplicates are fixed in the same place. So can non-duplicate bugs fixed in the same place also be found by similar wording?
- Evaluated on 372 bugs in 4 projects. Claims improvement on all projects. Top-1 goes from 6 to 27 bugs, top-10 from 50 to 57.

### I. Introduction (pp. 1-2)

- Maintenance is "often estimated at over 50%" of project effort (p. 1). Developers spend much time finding where to fix.
- Tool adoption is low. The authors blame setup cost: tools that need execution traces of passing and failing runs ask for too much effort per bug (p. 1). Their goal is a tool that works inside the bug tracker with zero extra effort.
- Motivating example: three jEdit bugs about Perl syntax (1659666, 1760646, 1807549). They are not duplicates, but all were fixed in the same method, `TokenMarker.markTokens`. That method never mentions Perl, so a source-text match would likely miss it (pp. 1-2).
- The authors expect the technique to apply to only part of the bugs and say this is acceptable. The plan is to stack many small gains (p. 2).

### II. Related Work (p. 2)

- Feature location has three families: static, dynamic (traces), textual (IR). This paper is in the textual family because it needs no developer effort.
- LSI (Marcus et al.) and LDA (Lukins et al.) beat grep but often rank the answer too low to be useful.
- Closest work: Zhou et al. [11] (BugLocator, ICSE 2012) "used bug report information in a similar way" but "only evaluated this at the source file level" (p. 2). Canfora and Cerulo [6] index each line of code by the text of bug reports and commits linked to it.
- Inspiration: duplicate detection. Runeson et al. found about 40% of duplicates by text similarity (p. 2).

### III. Techniques & Implementation (pp. 3-4)

**A. Bug description approach ("Bug")** (p. 3)

- One binary classifier per method. Question: "Is this bug related to this method?" (p. 3).
- Input: document-term matrix of bug descriptions, TF-IDF weights. Stop words removed. Identifiers split on non-letters and camelCase. No stemming (it did not help).
- Classifier: C4.5 decision tree in Weka. Chosen because trees are easy to read and fast to train. SVMs were tried a little; "the difference may be slight" (p. 3).
- Class imbalance: for a method, nearly all bugs are negatives. A positive bug is always used for training. A negative bug is used with 5% chance. The 5% was picked "after initial experimentation" (p. 3). With all negatives the classifier always says "no".
- Output is a set, not a ranking. A method is either predicted relevant or not.
- So this is **per-method classifiers**, not similarity voting and not nearest-neighbour retrieval of past reports. Past reports are never shown or ranked themselves.

**B. Source code approach ("Source")** (pp. 3-4)

- The baseline. Each method (body plus comments) is one document. TF-IDF, stop words, identifier splitting, Porter stemming. Built in Python with Gensim.
- Query = the bug description, taken automatically.
- LSI and LDA were tried and "did not appear to be any more successful" (p. 4). No numbers given.
- The source model is built once from the start version and is not updated when code changes (p. 4).

**C. Combined approach ("Comb")** (p. 4)

- Bug splits methods into "predicted relevant" and "not relevant". Each part is sorted by Source similarity. The relevant part is shown first.
- Effect: a correct prediction moves a method up a lot. A wrong prediction pushes the true method down by at most the number of false positives.

**D. Availability** (p. 4)

- Code and results at `https://personal.cis.strath.ac.uk/s.davies/` (p. 4). Not checked whether it still resolves.

### IV. Evaluation (pp. 4-7)

**A. Subjects** (pp. 4-5)

- Four Java projects from the Dit et al. dataset. Eclipse, the fifth project, was dropped "due to differences in its composition" (p. 4, footnote 8).
- Extra training bugs: all SVN commit comments are scanned for any string of digits. Each number is looked up in the bug tracker. No keyword check, no check that the commit really fixed that bug (p. 4). These bugs are used only for training.
- Evaluated bugs were raised and fixed between the two releases. Training bugs run from project start to the end revision (p. 5).
- Bug only works for methods with more than one bug, because it needs evidence to train. "Applicable" bugs are those where at least one fixed method "was involved in another bug fix" (p. 5). These are 43, 23, 96 and 57 bugs, that is 219 of 372, which the paper reports as 59% (p. 5, Table I).
- Methods with any bug are 10%-80% of all methods across projects. Methods with more than one bug are 1%-24% (p. 5).

**B. Source code approach results** (p. 5)

- Authors call the baseline "relatively disappointing". Best case, the FRM is in the top 10 for only 50 bugs.
- For 106 bugs, no correct method can be returned at all. All fixed methods were created after the start version that the model was built from. These bugs are scored as if the FRM is at the last position (p. 5). 106 of 372 is 28% (my calculation).

**C. Bug description approach results** (pp. 5-6)

- Time order is respected. Classifiers start empty. Bugs are processed "in the order in which they were raised". Each bug is first classified, the result is recorded, then the classifier is updated with the true label (p. 5). Extra training bugs are interleaved the same way but not scored.
- Because Bug gives no order, the authors assume the worst case: all false positives come before the true method. So Bug-alone numbers are a lower bound (p. 5).
- Bug alone is worse than Source (Table IV, p. 6). It never puts the FRM at rank 1.

**D. Combined approach results** (pp. 6-7)

- Top-1: 27 bugs vs 6. Top-10: 57 vs 50. Top-100 drops from 144 to 140 (p. 6).
- Fig. 1: visible gain for JabRef and jEdit, the other two "fairly similar" (p. 6).
- MRR improves in all four projects. Paired t-test is significant at 0.05 for 2 of 4 (JabRef, jEdit). Wilcoxon is "largely not significant" (p. 6-7, Table VI).

### V. Analysis (pp. 7-8)

- **A. ArgoUML bug 4364** (p. 7): FRM moved from 672 to 8. Bug predicted 113 methods, only 1 correct. The tree fired on absence of "panel" plus presence of "access". For this method the classifier got 2 of its 4 bugs right and also gave 15 false positives that hurt other bugs.
- **B. jEdit bug 1747300** (p. 7): 17 methods in the fix. Source's FRM at 59 was pushed to 69 by Comb. A different relevant method moved from 63 to 3 and became the FRM. The tree was a single test on absence of the word "java". Authors admit many classifiers "were very simple", and some "always predicted that all bugs were relevant to a method" (p. 7).
- **C. JabRef bug 1540646** (p. 7): a failure case. FRM at 88 under Source. Bug predicted 39 methods, none relevant. FRM fell to 126.
- **D. Changes in position** (pp. 7-8): when Comb helps, it helps by a lot; when it hurts, it hurts by little (Table VII, Fig. 2). Reason given: Bug returns few methods for most bugs, so the worst-case push-down is small (p. 8).
- **E. Previous bug approach ("Prev")** (p. 8): control experiment. Drop the classifiers. Split methods into "had a bug before" and "never had a bug", sort each part by Source. Prev has "a similar positive effect to MRR as Comb, significant for 2 of the projects" (p. 8). Prev flags far more methods, so its effect is more varied in both directions. Authors say Prev could be preferable for its simplicity.

### VI. Validity (pp. 8-9)

- Bug-to-method links may be wrong (wrong bug number, unrelated change in same commit). Defence: the evaluated set is a standard dataset.
- FRM may not match how developers read a list.
- Only Java, only open source. Bugs with links may be a biased sample (cites Bird et al.) (p. 9).
- Possible implementation errors; code is released.

### VII. Future work (pp. 9-10)

- "a large part of the benefit of the approach comes from identifying methods which previously contained bugs" (p. 9). Stronger classifiers might widen the gap between Comb and Prev.
- Fix the 106-bug limitation by updating the source model.
- Study with real developers and time to fix (p. 9).
- A. Hierarchy of classifiers (sub-project, package, file, method).
- B. Pick key words, for example from the bug summary.
- C. Other signals: stack traces (Schroter et al.: about 60% of bugs with stack traces were fixed in a method named in the trace, p. 9), recently changed code, test coverage.
- The combination rule is called "simplistic" by the authors (p. 10).

### VIII. Conclusions (p. 10)

- Repeats 6 to 27 and 50 to 57 on 372 bugs. Improvement on all 4 projects, significant for 2.
- Admits "some of the benefit may have come from simply identifying methods which previously had bugs in them" and that used alone the technique "is not particularly effective" (p. 10).

### References (p. 10)

25 references. No appendix.

## Tables and figures explained

**Table I, Evaluated Projects (p. 4)**

| | ArgoUML | JabRef | jEdit | muCommander |
| --- | --- | --- | --- | --- |
| Start version | 0.20 (r9699) | 2.0 (r1456) | 4.2 (r5111) | 0.8.0 (r1596) |
| End version | 0.22 (r10969) | 2.6 (r3265) | 4.3 (r16702) | 0.8.5 (r3578) |
| Evaluated bugs | 91 | 39 | 150 | 92 |
| Applicable bugs | 43 | 23 | 96 | 57 |
| Additional training bugs | 266 | 34 | 314 | 117 |
| Methods | 10806 | 2946 | 5263 | 3916 |
| Methods with 0 bugs | 8169 | 2655 | 2784 | 767 |
| Methods with 1 bug | 1956 | 247 | 2168 | 2226 |
| Methods with >=2 bugs | 681 | 44 | 311 | 923 |

Meaning: the method counts add up to the totals in each column (I checked). The history signal can only fire on the ">=2 bugs" rows, which is a small part of the code: 44 of 2946 methods in JabRef, 923 of 3916 in muCommander. Yet 59% of evaluated bugs touch such a method. Applicable share per project (my calculation): 47%, 59%, 64%, 62%. This is the closest thing in the paper to "how often does useful history exist". It is an upper bound on how many bugs the Bug classifiers could ever help.

**Table II, FRM in top-x, Source baseline (p. 5)**

| | ArgoUML | JabRef | jEdit | muCommander | Sum (mine) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 (1%) | 0 (0%) | 2 (1%) | 3 (3%) | 6 |
| <=10 | 9 (10%) | 5 (13%) | 23 (15%) | 13 (14%) | 50 |
| <=100 | 29 (32%) | 16 (41%) | 67 (45%) | 32 (35%) | 144 |
| <=1000 | 63 (69%) | 27 (69%) | 93 (62%) | 53 (58%) | 236 |
| Total | 91 | 39 | 150 | 92 | 372 |

Meaning: the baseline is very weak. Top-10 is 50 of 372 = 13%. So every later gain is measured against a low bar.

**Table III, number of methods predicted relevant by Bug (p. 5)**

Rows are Minimum, Median, Maximum per project. The extraction fused the columns ("3 14 40", "63 36 1982", "302 46 70183"). Values are not safely recoverable. See To verify. The text says only that Bug predicts "a fraction of the methods" but almost always more than a real fix needs (p. 5). Two values are confirmed elsewhere in the text: 113 predicted methods for ArgoUML bug 4364 and 39 for JabRef bug 1540646 (p. 7).

**Table IV, FRM in top-x, Bug alone (p. 6)**

| | ArgoUML | JabRef | jEdit | muCommander | Sum (mine) |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 |
| <=10 | 1 (1%) | 0 (0%) | 5 (3%) | 0 (0%) | 6 |
| <=100 | 9 (10%) | 12 (31%) | 25 (17%) | 7 (8%) | 53 |
| <=1000 | 21 (23%) | 12 (31%) | 25 (17%) | 19 (21%) | 77 |

Meaning: history text alone is much worse than the weak baseline: 6 vs 50 bugs in top-10. Two caveats. These are worst-case ranks because Bug has no ordering. And Bug cannot answer at all for the 41% of bugs that are not "applicable".

**Table V, FRM in top-x, Comb (p. 6)**

| | ArgoUML | JabRef | jEdit | muCommander | Sum (mine) | Source sum |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 (4%) | 2 (5%) | 16 (11%) | 5 (5%) | 27 | 6 |
| <=10 | 12 (13%) | 10 (26%) | 24 (16%) | 11 (12%) | 57 | 50 |
| <=100 | 29 (32%) | 18 (46%) | 65 (43%) | 28 (30%) | 140 | 144 |
| <=1000 | 67 (74%) | 27 (69%) | 93 (62%) | 54 (59%) | 241 | 236 |

Meaning:
- Top-1 gain is real but small in absolute terms: 21 more bugs out of 372, from 1.6% to 7.3% (percentages mine). 14 of the 21 come from jEdit alone.
- Top-10 gain is 7 bugs, 13.4% to 15.3%. JabRef doubles (5 to 10). jEdit gains 1. muCommander loses 2 (13 to 11).
- Top-100 gets worse overall (144 to 140): jEdit loses 2, muCommander loses 4. These are bugs pushed down by false positives.
- So the headline "improves on all projects" holds for MRR and top-1 only. At top-10 and top-100 muCommander is worse.

**Table VI, MRR Source vs Comb (p. 7)**

| | ArgoUML | JabRef | jEdit | muCommander |
| --- | --- | --- | --- | --- |
| MRR Source | 0.0461 | 0.0538 | 0.0532 | 0.0682 |
| MRR Comb | 0.0718 | 0.1187 | 0.1371 | 0.0825 |
| p (paired t-test) | 0.0932 | 0.0440 | 0.0001 | 0.2889 |
| p (Wilcoxon) | 0.9859 | 0.1903 | 0.9053 | 0.7708 |

Meaning: MRR roughly doubles in JabRef and jEdit, but from a very low level. MRR is driven by the few bugs that jump to rank 1. The Wilcoxon p-values near 1 in a one-sided test are a strong hint that, counted bug by bug, more bugs moved down than up (my reading; the authors only say Wilcoxon ignores the size of the change, p. 7). The t-test is used on reciprocal-rank differences that the authors admit are not normal (p. 6). For JabRef n = 39, close to their own "more than 30" rule.

**Table VII, size of rank change for improved (+) and worsened (-) bugs, Comb (p. 7)**

Rows: Minimum, Median, Maximum for (+) and for (-). Columns are fused in the extraction for the last two projects. Readable first two columns (ArgoUML, JabRef), with moderate confidence: Median (+) 176 and 65; Maximum (+) 10737 and 302; Median (-) 49 and 31; Maximum (-) 284 and 39. Do not cite these without checking the PDF. The table does **not** give how many bugs improved and how many worsened. Meaning as stated by the authors: gains are large, losses small (p. 7).

**Table VIII, FRM in top-x, Prev (p. 8)**

| | ArgoUML | JabRef | jEdit | muCommander | Sum (mine) |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 (3%) | 1 (3%) | 11 (7%) | 5 (5%) | 20 |
| <=10 | 7 (8%) | 12 (31%) | 40 (27%) | 16 (17%) | 75 |
| <=100 | 28 (31%) | 20 (51%) | 62 (41%) | 31 (34%) | 141 |
| <=1000 | 51 (56%) | 27 (69%) | 96 (64%) | 56 (61%) | 230 |

Meaning: this is the key table for us. The no-text control ("method had a bug before") gets 75 bugs in top-10, more than Comb (57) and Source (50). It is a little lower at top-1 (20 vs 27). The authors describe this as "otherwise performance is similar" (p. 8) and do not point out that Prev is clearly ahead at top-10. Prev hurts ArgoUML (top-10 7 vs 9 for Source, top-1000 51 vs 63), the project where only 24% of methods ever had a bug.

**Table IX, MRR Source vs Prev (p. 8)**

| | ArgoUML | JabRef | jEdit | muCommander |
| --- | --- | --- | --- | --- |
| MRR Source | 0.0461 | 0.0538 | 0.0532 | 0.0682 |
| MRR Prev | 0.0619 | 0.1185 | 0.1402 | 0.0943 |
| p (paired t-test) | 0.1092 | 0.0280 | 0.0000 | 0.0768 |
| p (Wilcoxon) | 0.1645 | 0.0666 | 0.0000 | 0.0309 |

Meaning: Prev's MRR matches Comb in JabRef (0.1185 vs 0.1187) and beats it in jEdit (0.1402 vs 0.1371) and muCommander (0.0943 vs 0.0825). Comb wins only in ArgoUML (0.0718 vs 0.0619). Prev's Wilcoxon p-values are far better than Comb's, so Prev helps more bugs more evenly. The text-similarity part of the method adds little beyond bug-proneness.

**Figures 1-3 (pp. 6, 8, 9)**

Log-scale plots of FRM position per bug. Fig. 1: Source vs Comb, each sorted separately. Fig. 2: Source line with Comb crosses for the same bug. Fig. 3: the same for Prev. Only the captions survive in the text; the point positions cannot be read. The flat tail at the top of each plot is the bugs with no returnable method (p. 6).

## Key findings to cite (with page numbers)

- Evaluation: 372 bugs, 4 Java projects (ArgoUML 91, JabRef 39, jEdit 150, muCommander 92), method level (p. 4, Table I).
- History is usable for only part of the bugs: 219 of 372 (59%) have a fixed method that was involved in another bug fix (p. 5, Table I).
- Methods with more than one bug are only 1%-24% of methods (p. 5).
- Past-report text alone is worse than the code baseline: FRM in top-10 for 6 bugs vs 50; never at rank 1 (pp. 5-6, Tables II and IV; sums mine).
- Combined: top-1 from 6 to 27, top-10 from 50 to 57, top-100 from 144 down to 140 (p. 6).
- MRR improves in all 4 projects, t-test significant in 2; Wilcoxon not significant in any (p. 7, Table VI).
- Failure case: JabRef bug 1540646, 39 predicted methods, none relevant, FRM from 88 to 126 (p. 7).
- A split on "method previously had a bug", with no text similarity, gives a similar MRR gain, significant in 2 projects (p. 8, Table IX).
- For 106 of 372 bugs the baseline cannot return any correct method because the methods did not exist in the indexed version (p. 5).

## Quotable sentences

> "It appears unlikely that any such technique would be applicable for a large number of bugs, but this is not a major issue." (p. 2)

> "Bug is only suitable for methods which have been involved in more than one bug, as it requires some evidence to train the classifier." (p. 5)

> "In fact, many classifiers were very simple, and not all appeared to be making decisions 'intelligently'." (p. 7)

> "In general, where Comb improved a bug's ranking it did so by a large amount, whereas for those where it worsened, it was normally by a small amount." (p. 7)

> "While it appears a large part of the benefit of the approach comes from identifying methods which previously contained bugs, the bug description approach still seems viable." (p. 9)

## Methodology weaknesses and things glossed over

- **The control beats the method and this is played down.** Prev has 75 bugs in top-10 against 57 for Comb, and equal or better MRR in 3 of 4 projects (Tables V, VIII, VI, IX). The text says "similar". The paper's title claim (bug report similarity helps) is therefore weakly supported; the supported claim is "bug history helps".
- **No count of helped vs hurt bugs.** Table VII gives ranges only. The Wilcoxon p-values (0.99, 0.91, 0.77) suggest most bugs got slightly worse under Comb, but the paper never says how many.
- **No analysis of which bugs benefit.** Three hand-picked examples only. No link between gain and report length, stack trace presence, number of earlier bugs in the method, or similarity to the earlier reports.
- **Time order is by raise date, not fix date.** The classifier is updated with the true fix right after each prediction (p. 5). In real use, an earlier-raised bug may still be open when the next one arrives. This is a mild leak.
- **"Applicable" may look into the future.** It is defined as a method "involved in another bug fix" (p. 5), not an earlier one. So 59% is likely an overestimate of how often earlier history exists at report time.
- **Random 5% negative sampling with no repeats.** No seed, no number of runs, no variance (p. 3). Results could change run to run. The 5% was tuned on the same data.
- **Weak, frozen baseline.** Plain TF-IDF on the start version. 106 bugs (28%) are unanswerable by construction and scored at the last rank (p. 5). LSI/LDA dismissed with no numbers (p. 4).
- **Unfair asymmetry.** Bug and Prev use fix history that reaches methods created after the start version in principle, but Comb can only order what Source indexed. The interaction is not discussed.
- **Noisy training links.** Any digit string in a commit comment counts as a bug link if the number exists in the tracker (p. 4). Authors accept this because the bugs are training-only.
- **Statistics.** t-test on non-normal reciprocal ranks; no correction for 4 projects times 2 methods; small samples (JabRef 39).
- **Only FRM.** jEdit bug 1747300 needed 17 methods; finding one counts as success (p. 7).
- **Tiny scale and one language.** 372 bugs, 4 small-to-medium Java projects, Eclipse dropped without detail (p. 4).
- **No comparison with BugLocator** [11], which they name as the closest work (p. 2).

## Open questions the paper leaves

- How many bugs does the history signal help and how many does it hurt? Only magnitudes are given. — Yes, our study can report the full helped / unchanged / hurt split.
- Which bugs benefit? What properties predict a gain or a loss? — Yes, this is the core of framing (a).
- Does text similarity to a past report add anything once "this place failed before" is controlled for? Here the answer looks like "very little". — Yes. We need the same control for incident memory: a frequency-only prior over services or root causes with no retrieval.
- How often does a truly earlier, similar, already-resolved report exist at the time a new one arrives? The 59% figure is not time-safe and not similarity-based. — Yes, measurable on real Jira data with resolved-before-created filtering.
- Would a stronger model (authors suggest SVM; today embeddings or LLMs) separate similarity from bug-proneness? (p. 9) — Partly; we can test modern retrievers against the same prior.
- Does it change developer time to fix? (p. 9) — Not without a human study.
- Does it hold at file level, on larger systems, and outside Java? (p. 9) — Partly.

## How we can use it

- **Related-work sentence (draft):** Early work on reusing past bug reports for localization found that the gain was concentrated in a few bugs and that a text-free prior, whether the method had been fixed before, gave a similar improvement to learned report similarity (Davies et al., 2012). This suggests that evaluations of incident memory need a frequency-only control and a per-case analysis of when history helps or misleads.
- **Method to borrow:**
  - The Prev control. For us: rank candidates by "how often was this service / component / root cause the answer in earlier incidents", with no retrieval. Report retrieval gain over this prior, not only over no-memory.
  - Prequential evaluation: predict in time order, then reveal the label (p. 5). Use resolution time, not creation time, to avoid their leak.
  - Report both a mean-based test and a rank-based test. Their disagreement (Table VI) is itself the finding that gains are concentrated.
- **Compare with our results:** Not directly comparable (method-level code localization, 2012 IR baseline). Comparable in shape: share of cases where history is applicable (59%), and a helped vs hurt breakdown, which they do not give and we should.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty: the "when does memory help, when does it hurt, and is it more than a frequency prior" question is left open here since 2012). Indirectly R1.1 (usefulness of retrieved incidents), because it shows a retrieved history signal can look useful on a mean metric while most cases get worse.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak links only.
- The authors argue that tools needing execution traces of failing and passing runs see low adoption because of per-bug setup cost (p. 1). This is the same adoption barrier for tracing-based diagnosis; an agent that collects traces automatically removes that cost.
- They cite that about 60% of bugs with stack traces were fixed in a method named in the trace (p. 9, citing Schroter et al.). Runtime evidence in a report is a strong localization signal, stronger than history text here.

No direct link to kernel tracing, metrics or LLM agents.

## To verify

- Table III (p. 5): all values. Extraction gives "Minimum 3 14 40", "Median 63 36 1982", "Maximum 302 46 70183" for four projects. Column splits are unknown.
- Table VII (p. 7): all values. Raw strings: Minimum (+) "3 1 12", Median (+) "176 65 2964", Maximum (+) "10737 302 1671041", Minimum (-) "5 5 46", Median (-) "49 31 1762", Maximum (-) "284 39 48153". Last two projects are fused.
- Figures 1, 2, 3 (pp. 6, 8, 9): content not recoverable from text. Fig. 2 would show how many bugs moved up or down.
- Sums across projects (50, 144, 236, 53, 77, 140, 241, 75, etc.) and all percentages of 372 are my calculations, except 6, 27, 50, 57, 144, 140, 106 and 59%, which the paper states.
- Citation: publisher (IEEE), conference month and location, and ISBN are not in the extracted text. The copyright line on p. 1 is garbled. Check on IEEE Xplore.
- Whether "applicable bugs" counts only earlier bug fixes or any other bug fix (p. 5 wording is "another bug fix").
- Whether the code link on p. 4 still works.
