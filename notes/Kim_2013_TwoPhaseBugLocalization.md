# Two-phase bug localization that stays silent on "deficient" reports (Kim et al., 2013)

Page numbers below are the journal pages (1597-1610). Page N of the text file = journal page 1596 + N.

## Citation

- **APA:** Kim, D., Tao, Y., Kim, S., & Zeller, A. (2013). Where should we fix this bug? A two-phase recommendation model. *IEEE Transactions on Software Engineering*, 39(11), 1597-1610. https://doi.org/10.1109/TSE.2013.24
- **In-text:** (Kim et al., 2013)
- **PDF:** `referenced-research-papers/Kim_2013_TwoPhaseBugLocalization.pdf`
- **Version:** published journal article. Header on every page: "IEEE TRANSACTIONS ON SOFTWARE ENGINEERING, VOL. 39, NO. 11, NOVEMBER 2013". First page 1597, last page 1610. Received 9 Feb. 2012, revised 11 Nov. 2012, accepted 4 May 2013, published online 20 May 2013 (p. 1597). DOI printed on p. 1597.
- **Cite key:** kim2013where

```bibtex
@article{kim2013where,
  author  = {Kim, Dongsun and Tao, Yida and Kim, Sunghun and Zeller, Andreas},
  title   = {Where Should We Fix This Bug? A Two-Phase Recommendation Model},
  journal = {IEEE Transactions on Software Engineering},
  year    = {2013},
  volume  = {39},
  number  = {11},
  pages   = {1597--1610},
  doi     = {10.1109/TSE.2013.24}
}
```

## Why it matters for our paper (2-4 lines)

It is an early bug localizer that is allowed to give no answer. Phase 1 decides if a bug report is "predictable"; only then phase 2 recommends files. We use it in related work and in the method section as the prior art for abstention, and to show the gap: it abstains because of the report (as it claims), it never measures whether a useful precedent exists in the history, and it has no risk-coverage analysis. That gap is where an "incident memory with abstention" study can claim novelty (N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | method + empirical evaluation |
| Data source | Mozilla Bugzilla bug reports with patches attached and accepted by reviewers (p. 1601) |
| Scope (country, system, domain) | Open source, Mozilla only: "Firefox" (2 modules) and "Core" (6 modules) (p. 1601) |
| Period | Per module, in Table 1; values not readable in the extracted text |
| Sample size (N, unit) | 8 modules. ff-bookmark 1,437 and ff-general 720 bug reports; the six Core modules have 573-1,906 reports each (p. 1601). Exact total not recoverable (Table 1 lost) |
| Main method | Bag-of-words + metadata features. Phase 1: binary classifier "predictable" vs "deficient". Phase 2: multiclass Naive Bayes over files, top-k output (pp. 1600-1601) |
| Evaluation (metric, baseline) | 70/30 split in time order. Likelihood (top-k hit), precision, recall, average rank, Feedback (share of reports answered). Baselines: Usual Suspects, one-phase model, BugScout (pp. 1602-1603) |
| Main finding (one line, with number) | The model answers 49% of test reports on average (range 18-78%), and for those, top-10 contains at least one correct file 70% of the time on average (range 52-88%); one-phase model answering everything gets 44% (pp. 1603, 1607) |

## Section-by-section notes

### Abstract (p. 1597)

- Two-phase model. Phase 1 checks "whether the given bug report contains sufficient information for prediction". If yes, phase 2 predicts files to fix from the report content.
- The model "speaks up" only if confident, otherwise "remains silent".
- Mozilla Firefox and Core: predictions made for "almost half of all bug reports"; "on average, 70 percent of these predictions pointed to the correct files".
- Compared with Usual Suspects, the one-phase model and BugScout. Two-phase is best.
- Note already here: "correct" means at least one right file in the top 10. The abstract does not say that.

### 1. Introduction (p. 1597)

- Problem: the first step of debugging, deciding where to start, needs expert knowledge of where features live and "where similar bugs have been fixed in the past".
- Basic idea (one-phase): extract summary, initial description, product version, platform from the report; learn from known bugs with known fix locations; predict for a new report.
- Claim: one-phase "does not work well" because "Many bug reports do not contain enough of the information required for a good prediction."
- So: first check if the report is "predictable"; only then predict; "otherwise, we leave everything as it is. This way, if we make a prediction, it can be very precise."
- Three stated contributions: (1) two-phase model that weeds out "unpredictable" inputs, claimed first to handle "the data quality issue during prediction"; (2) Usual Suspects as a strong baseline (most frequently fixed files); (3) evaluation with likelihood, precision, recall against three other models.

### 2. Related work (pp. 1598-1599)

- 2.1 Bug localization. Dynamic analysis (statistical debugging, test-suite based) needs program runs and good test suites. Static analysis (slicing) is costly and inaccurate. Repository mining: defect prediction, co-change mining (Ying et al., Zimmermann et al. ROSE). Co-change tools need one changed file to start; this paper finds the first file, so it is complementary (p. 1598).
- 2.2 IR and concept location. LSI, LDA, VSM. BugScout (Nguyen et al. [1]) uses LDA topics of reports and source files. Zhou et al. [2] (BugLocator) combine report-to-code text similarity with similarity to previously submitted reports; the authors report it as "60 percent accuracy on Eclipse", and say that performance is "comparable only to our one-phase model on Mozilla subjects" (p. 1599). This is an indirect comparison across different projects, not a run of BugLocator on their data.
- Their difference from IR work: no user interaction, no query writing, and "one crucial filtering step that eliminates inadequate bug reports" (p. 1599).
- 2.3 Data quality in SE research. Noise in defect datasets hurts prediction (Kim et al. [43]: performance drops when the dataset has 20-35 percent noise, p. 1599). Missing links between bugs and commits (Bird et al., ReLink). They place their phase 1 in this line: it removes "deficient bug reports" before recommendation. Claim: first model "to consider the quality and information sufficiency of bug reports" (p. 1599).

### 3. Our approaches (pp. 1600-1601)

**3.1 Feature extraction (p. 1600)**

- Sources: summary, initial description, metadata (version, platform, OS, priority, severity, reporter).
- Text: bag of words, stemming, 429 stop words removed. Feature value = term frequency.
- Comments by the same reporter within 24 hours of submission count as part of the initial description. All other comments, assignee and reviewer are excluded, because the goal is to predict "right after the bug report is submitted". This is a good guard against using information from after triage.
- Metadata used as nominal values without processing.
- "We built a corpus using features extracted from all bug reports to train and test our prediction models." So the vocabulary is built over training and test reports together.

**3.2 One-phase model (p. 1600)**

- Naive Bayes, multiclass over files, trained on (report features, fixed files). Outputs a probability per file; top k files are recommended.
- They say the approach "is independent of specific machine learning techniques" but only Naive Bayes is tried.

**3.3 Two-phase model (pp. 1600-1601)**

- Motivation: report quality varies (Hooimeijer and Weimer; Zimmermann et al.). Reports the one-phase model fails on "usually have insufficient information (e.g., no initial description)" (p. 1600). No count is given for this claim.
- Fig. 2 example: Mozilla bug #403040, a vague description; the reviewer had to ask the submitter for more detail (p. 1600).

*Phase 1 (p. 1601). What it decides:* binary label "predictable" or "deficient" for a new report. Only "predictable" reports go to phase 2.

*Phase 1 features:* the same feature vector V(b) as above (report words + metadata). There are no hand-made quality features (no length, no "has steps to reproduce", no readability). There is also no feature about the history, such as similarity to the nearest past report.

*How "predictable" is defined and labelled* (this is the core of the paper, p. 1601):
- Take resolved reports B = {b1..bn} sorted by filing date. P(bi) = the files in the patch.
- For each bj, train a one-phase model Mj on only the earlier reports b1..b(j-1). Predict files for bj.
- "If the prediction result hits any file in P(bj), bj is labeled as 'predictable'; otherwise, it is labeled as 'deficient.'"
- This gives training pairs (V(bj), L(bj)) for j = 2..n. b1 has no label because nothing comes before it.
- So the label is "prediction history": did a model trained on the past get this report right. It is not a human judgment of report quality. The label is built in time order (walk-forward), which is clean.
- Not stated: how many top files count for the "hit" (k for labelling), and which learning algorithm the phase 1 classifier uses.
- If a new report is "deficient", "developers may ask the report submitter to give more information about the bug" (p. 1601).

*Phase 2 (p. 1601). What it predicts and from what:*
- Input: reports that phase 1 called "predictable".
- Trained on (V(b), P(b)) pairs of the m "predictable" reports only. So yes, training data = past fixed reports with their patched files, but only the subset the walk-forward step labelled predictable.
- Multiclass classification over files; top k recommended with probabilities.
- For "deficient" reports "the model simply produces an empty set because no prediction is actually conducted".

### 4. Evaluation setup (pp. 1601-1603)

- Research questions (p. 1601): RQ1 predictive power of the two-phase model; RQ2 how many reports are predictable after phase 1; RQ3 which features matter; RQ4 can recommended files help developers.
- 4.1 Subjects (pp. 1601-1602). Mozilla Firefox and Core. Chosen because Mozilla developers attach patches to the bug report itself and only reviewed, accepted patches are committed. So the report-to-files link does not need commit-message matching, and the oracle "does not suffer from noise due to missing links".
  - ff-bookmark: 1,437 reports; ff-general: 720 reports; both have more than 4,600 features and about two patch files per report.
  - core-js, core-dom, core-layout, core-style, core-xpcom, core-xul: 573-1,906 reports, about 5,500-13,500 features, about four patch files per report.
  - Feature breakdown examples (p. 1602): ff-bookmark 7,585 features = 906 summary + 6,673 description + 6 metadata. core-js 10,982 = 2,056 + 8,920 + 6.
- 4.2 Training and test sets (p. 1602). Reports sorted in time order by bug ID. First 70% train, last 30% test. Same split for all four models.
- 4.3 Models for comparison (p. 1602).
  - Usual Suspects: recommends the top-k most frequently fixed files in the training set, for every report. Ignores the report text.
  - BugScout [1]: cosine similarity of LDA topic distributions between report and each source file, multiplied by the file's bug-proneness (number of past bugs). Settings: hyperparameters alpha and beta 0.01, 300 topics (the Greek letters are garbled in the text; alpha/beta is my reading).
- 4.4 Measures (pp. 1602-1603).
  - Likelihood = NC / (NC + NIC). A prediction is correct if at least one of the k recommended files is in the real patch.
  - Precision = |FB ∩ FR| / |FR|. Recall = |FB ∩ FR| / |FB|. FB = files really fixed, FR = files recommended.
  - Average rank of correctly predicted files (lower number is better).
  - Mann-Whitney test, 95% confidence, chosen because results may not be normal.
  - Feedback = NP / (NP + ND), the share of reports classified predictable. This is what we would now call coverage.

### 5. Results (pp. 1603-1608)

**5.1 Performance, RQ1 (p. 1603)**
- Likelihood, two-phase: k=1 gives 19-57% across modules. k=10 gives 52-88%.
- Precision, two-phase: k=1 gives 6-47%, average 23%. k=10 gives 7-11%.
- Recall, two-phase: average rises from 9% (k=1) to 33% (k=10). ff-bookmark reaches 60% at k=10.
- Meaning: at k=10 the model shows ten files and on average about one of them is right (precision about 10%), and it finds about a third of the files that needed fixing. The 70% headline is "at least one right file somewhere in ten", which is a soft target.

**5.2 Comparison (pp. 1603-1606)**
- Two-phase vs one-phase at k=10: 52-88% (average 70%) vs average 44%. The one-phase average is below the worst two-phase module (p. 1603).
- Bonferroni correction: p < 0.05/4 = 0.0125 counts as significant. "the two-phase model significantly outperforms the one-phase model for half of the modules" (p. 1603). So the gain is significant in 4 of 8 modules only.
- One-phase vs Usual Suspects: p > 0.0125 for all eight modules (pp. 1603-1604). The text-based classifier is not better than "always suggest the most fixed files".
- BugScout performs like Usual Suspects, probably because it also uses bug-proneness (p. 1604).
- Average rank (Table 3): two-phase has the best rank in six of eight modules, not core-js and core-xul (p. 1605).
- Summary on p. 1606 says the difference is "statistically significant in most cases". This does not match "half of the modules" on p. 1603 for the one-phase comparison. Table 2 values are lost, so I cannot check the other pairs.

**5.3 Feedback, RQ2 (p. 1607)**
- Feedback ranges from 18% to 78% across the eight modules, average 49%. So about half of the test reports get no recommendation, and in the worst module 82% get none.

**5.4 Sensitivity analysis, RQ3 (p. 1607)**
- Reported for ff-bookmark only ("we observed similar patterns for the other modules", no data shown).
- Four feature sets: metadata only, summary only, description only, summary + description. Metadata only is worst; summary + description is best of these four; all features together is better still.
- Even with metadata only, the two-phase model beats the one-phase model trained on all features. The authors read this as proof that filtering matters. Another reading: the gain comes mostly from which reports are scored, not from better file prediction (see weaknesses).

**5.5 Examples of use, RQ4 (pp. 1607-1608)**
- Bug #415757 (ff-bookmark): first patch 5 February 2008, rejected; three more rejected; all missed `nsNavHistory.h`; accepted two days after first submission. The model ranked `nsNavHistory.h` fifth in its top 10.
- Bug #415960: two missed files. The model did not recommend `editBookmarkOverlay.xul`, but put `browser-places.js` fourth. Developers took nearly one month to find that file was missing.
- RQ4 is answered with these two picked cases only. No user study, no time measurement.

### 6. Discussion (p. 1608)

- Usual Suspects, one-phase and BugScout are "not significantly different from each other for all modules". In some cases Usual Suspects is better. Meaning: fix frequency alone is a strong signal in these modules.
- Feedback vs likelihood: for core-style (feedback 74%) and core-js (78%), the two-phase model is not significantly different from one-phase. "when feedback gets closer to 1, nearly all bug reports are classified as 'predictable' and no report is filtered out." So the benefit exists only where the model declines a lot.
- Stack traces: only 0.73% of reports on average have a stack trace in the initial description (max 2.34%, min 0.08%). Too few to test whether they help. Traces in later comments are not used. Left as future work.

### 7. Threats to validity (p. 1608)

- Open source only; accepted patches may still miss files.
- One community (Mozilla), chosen for high-quality data. Absolute numbers may not generalize; they argue the relative gain over one-phase is less affected.
- One 70/30 split; other splits may give different accuracy because of concept drift.
- Likelihood counts a prediction correct if one file matches; other measures may read differently.

### 8. Conclusion and future work (pp. 1608-1609)

- "Si tacuisses, philosophus mansisses": staying silent avoids misleading recommendations that destroy trust in the tool (cites the "paperclip" thesis [62]).
- Restates: recommendation for almost half of reports, 70% point to correct files.
- Future work: (1) finer granularity (class, method, statement) or coarser (package), "adapt prediction granularity while keeping the confidence constant"; (2) better precision and recall for weak modules such as core-js and core-dom, with feature selection; (3) use for bug triage (who should fix).

### Appendices

None. References [1]-[66] on pp. 1609-1610, then author biographies.

## Tables and figures explained

- **Fig. 1 (p. 1600)** One-phase pipeline diagram. Content not in the text; only the caption.
- **Fig. 2 (p. 1600)** Excerpt of bug #403040 as an uninformative report. The excerpt text itself is not in the extraction.
- **Fig. 3 (p. 1601)** Two-phase pipeline: binary filter, then multiclass file prediction.
- **Table 1 (p. 1602)** Dataset per module: period, total reports with patches, reports with accepted patches, distinct files fixed, features, and files per report (average, standard deviation, maximum). All cell values are missing from the text. Only the numbers repeated in the prose are known (see Section 4.1). The number of distinct files per module matters a lot (it is the number of classes) and I could not recover it.
- **Fig. 4 (p. 1604)** Likelihood vs k (1-10), one plot per module, four models. Each plot also prints the test-set size, the number of predictable reports, and feedback. This strongly suggests the two-phase likelihood is computed over the predictable test reports only, while the other models are computed over all test reports. Curves not recoverable; numbers come from the prose.
- **Fig. 5 (p. 1605)** Precision vs k. **Fig. 6 (p. 1606)** Recall vs k. Both averaged over bug reports. Curves not recoverable.
- **Table 2 (p. 1607)** Mann-Whitney p-values between model pairs; bold if below 0.0125. Values lost. From the prose: two-phase vs one-phase significant in half of the modules; one-phase vs Usual Suspects not significant in any module.
- **Table 3 (p. 1607)** Average rank of correctly predicted files at top-10. Values lost. Prose: two-phase best in 6 of 8 modules.
- **Fig. 7 (p. 1607)** Feature sensitivity on ff-bookmark. Curves lost; ordering from prose: metadata < summary or description alone < summary + description < all.

What the headline numbers mean together (my own rough arithmetic, not in the paper): 49% answered times 70% correct among answered is about 34% of all test reports getting a useful top-10. The one-phase model that answers everything gets 44% of all reports. So the two-phase model does not find more bugs in total. It gives fewer answers, and a larger share of the answers it does give are right. This is a product of two cross-module averages, so treat it as an order-of-size check only. The paper never shows this view.

## Key findings to cite (with page numbers)

- Phase 1 classifies about half of test reports as predictable: feedback 18-78% across eight modules, average 49% (p. 1607).
- For answered reports, top-10 likelihood is 52-88%, average 70%; top-1 likelihood is 19-57% (p. 1603).
- One-phase model (answers all reports): average top-10 likelihood 44% (p. 1603).
- Two-phase precision: 6-47% at k=1 (average 23%), 7-11% at k=10. Average recall 9% at k=1 to 33% at k=10 (p. 1603).
- Two-phase is significantly better than one-phase in only half of the modules at the Bonferroni level 0.0125 (p. 1603).
- One-phase text classifier and BugScout are not significantly better than the Usual Suspects frequency baseline in any module (pp. 1603-1604, 1608).
- Where feedback is high (core-style 74%, core-js 78%), two-phase and one-phase do not differ significantly (p. 1608).
- "Predictable" label = a one-phase model trained on all earlier reports hits at least one patched file for this report (p. 1601).
- Only 0.73% of reports have a stack trace in the initial description (max 2.34%, min 0.08%) (p. 1608).
- Train/test: reports sorted by bug ID, first 70% train, last 30% test (p. 1602).

## Quotable sentences

> "our two-phase model “speaks up” only if it is confident of making a suggestion for the given bug report; otherwise, it remains silent." (p. 1597)

> "To the best of our knowledge, this is the first time a prediction model handles the data quality issue during prediction." (p. 1597)

> "If the prediction result hits any file in P(bj), bj is labeled as “predictable”; otherwise, it is labeled as “deficient.”" (p. 1601)

> "For “deficient” reports, the model simply produces an empty set because no prediction is actually conducted." (p. 1601)

> "The reason is that when feedback gets closer to 1, nearly all bug reports are classified as “predictable” and no report is filtered out." (p. 1608)

> "By staying silent when it does not have enough confidence, our two-phase model avoids misleading recommendations that would otherwise destroy confidence in the prediction model [62]." (p. 1608)

(Quotes checked against the extracted text; the extraction has wide spacing, so check punctuation against the PDF before pasting into the paper.)

## Methodology weaknesses and things glossed over

- **Different populations in the main comparison.** Two-phase likelihood appears to be scored only on the reports phase 1 accepted (Fig. 4 caption, p. 1604; abstract "70 percent of these predictions"). The baselines are scored on all test reports. The paper never scores one-phase, Usual Suspects or BugScout on the same accepted subset. So we cannot tell how much of 70% vs 44% is "phase 1 picked the easy reports" and how much is "phase 2 trained on cleaner data predicts better". The metadata-only result in Section 5.4 hints that selection is most of it.
- **No evaluation of the abstention decision itself.** There is no accuracy, precision or recall for phase 1. We do not know how many declined reports the one-phase model would have got right (wrongly silent), or how many accepted reports were wrong beyond the 30% average. No confusion matrix.
- **One operating point, no risk-coverage curve.** Phase 1 gives a hard yes/no. No threshold is varied. Coverage (feedback) and accuracy among answered are reported as two separate numbers per module. There is no curve, no AURC-style summary, no comparison with a simple confidence baseline such as "answer only if the top Naive Bayes probability is above t". That simple baseline is the obvious competitor and it is missing.
- **The label mixes several causes of failure.** "Deficient" means "the one-phase model missed". A miss can come from a poor report, from a weak model, or from a bug whose files were never fixed before (a classifier cannot output a file it never saw as a label). The paper reads every miss as report deficiency. Nobody checked the declined reports by hand; the only evidence is one example (Fig. 2) and the unquantified "e.g., no initial description" (p. 1600).
- **No analysis of which reports are declined.** No length, no missing-field rate, no share of never-before-fixed files among declined reports.
- **Details missing for reproduction.** The k used for the "hit" when labelling, the phase 1 learning algorithm, class balance of phase 1 labels, and whether Table 1's "total reports" or "accepted patches" count is the working set are not stated in the text.
- **Feedback varies a lot (18-78%) with no explanation.** A tool that is silent for 82% of reports in one module has limited use; the paper reports only the average in the abstract.
- **Soft success metric.** "Correct" = one right file in ten. Average patch has two to four files (p. 1601). Precision at k=10 is 7-11%.
- **Significance claims are uneven.** "half of the modules" (p. 1603) vs "most cases" (p. 1606).
- **Vocabulary built from all reports, including test** (p. 1600). Small leak; real deployment would not know future words.
- **"reporter" is a feature** (p. 1600). Phase 1 may learn who writes predictable reports, which is not report quality and may not carry to new reporters.
- **Inconsistent metadata list.** Section 3.1 lists version, platform, OS, priority, severity, reporter; the example vector shows product classification, product, component, platform (p. 1600).
- **Single split, single learner, single community.** Authors admit split and community (p. 1608). No repeated runs or other classifiers.
- **RQ4 rests on two chosen cases.** No user study on whether silence is acceptable or whether developers trust the tool more.
- **BugLocator not run.** Compared only by quoting its Eclipse number (p. 1599).

## Open questions the paper leaves

- Is a declined report really low quality, or is it a new kind of bug with no precedent in the history? The paper cannot separate these. Our study can, if we log for each query whether any past ticket shares the root cause or fix location.
- What does the full trade-off look like between coverage and error among answered cases? Our study can report a risk-coverage curve with a tunable threshold and compare against confidence-score baselines on the same instances.
- Would a plain confidence threshold on the phase 2 scores do as well as a learned phase 1? Not tested; easy for us to test.
- Does the learned filter survive concept drift (new components, new reporters)? Only one 70/30 split is used.
- Do stack traces or logs in the report change predictability? Left as future work because only 0.73% of reports had traces (p. 1608). Our data has logs for each report, so we can answer this.
- What is the cost of silence to the user? No measurement of wrongly declined reports or of developer reaction.
- Does the idea carry over from a closed label set (files of one module) to open retrieval over past incidents, where the "answer" is a past ticket and not a class?

## How we can use it

- **Related-work sentence (draft):** Kim et al. (2013) proposed a two-phase bug localizer that first classifies a bug report as "predictable" or "deficient" and recommends files only for predictable reports; on eight Mozilla modules it answered 49% of reports on average and at least one of ten recommended files was correct for 70% of those. Their filter is trained on whether a past-only model succeeded, uses only the report's own words and metadata, and is evaluated at a single operating point; it does not ask whether a relevant earlier fix exists in the history, and it reports no risk-coverage analysis.
- **Method to borrow:**
  - The walk-forward labelling: for each item, train or index only on earlier items, check if the answer is right, and use that as the label for an abstention model. This is leak-free and fits a retrieval memory directly (index only tickets resolved before the query).
  - "Feedback" as a named coverage measure, always reported next to accuracy among answered.
  - Usual Suspects as a cheap must-have baseline. In our setting: always return the most frequent past root causes or most-fixed components.
  - Use only what is known at filing time (initial description plus the reporter's comments within 24 hours).
- **Compare with our results:** Report coverage and accuracy-among-answered at a matched coverage of about 49%, and also the product (useful answers over all queries), which this paper hides. Score every baseline on the same answered subset.
- **How "deficient report" abstention differs from "no useful precedent" abstention:**
  - Theirs is a property of the query. The decision uses only the report's words and metadata. The stated reason for silence is "this report does not say enough". The suggested action is to ask the submitter for more information.
  - Ours is a property of the pair (query, memory). A detailed, well-written report can still have no earlier incident with the same cause. The reason for silence is "nothing in the store is useful for this". The right action is different: treat it as a novel incident and investigate from the telemetry, not ask for a better report.
  - Their label already contains both cases mixed (a miss can be a poor report or a never-seen file), but the classifier cannot see the memory, so it can only catch "no precedent" by accident through word patterns.
  - To decide "no precedent" one needs signals from the retrieval step: similarity score of the best match, the gap between top results, agreement among retrieved tickets, time since the nearest match. None of these appear in the paper.
  - Evaluation differs too: we need ground truth for "a useful precedent exists" per query, which this paper never builds.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty: abstention on missing precedent, with risk-coverage evaluation on real data, is not covered by this prior work). R2.6 (PLAN.md: MAXCONF(R) is undefined and the 0.5 threshold is unjustified): this paper has no confidence score or threshold at all (a hard yes/no from a learned classifier), so it gives no precedent for choosing a threshold, and its lack of a threshold sweep is the same weakness the reviewer raised with us.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

One small link. The paper reports that only 0.73% of Mozilla bug reports carry a stack trace in the initial description (p. 1608), so it could not test runtime evidence at all. Reports with logs or traces attached are exactly the case it leaves open. Otherwise no direct link: no tracing, no metrics, no performance bugs, no LLMs.

## To verify

- Table 1 (p. 1602): all cell values are missing from the extracted text (periods, report counts for six Core modules, accepted-patch counts, number of distinct files, files-per-report statistics). Check the PDF before citing any per-module number other than those in the prose.
- Tables 2 and 3 (p. 1607): p-values and average ranks are missing. The "half of the modules" vs "most cases" mismatch needs the real Table 2.
- Figs. 1-7: only captions were extracted. Per-module feedback, per-module likelihood, and the test-set sizes printed in Fig. 4 need the PDF.
- Whether two-phase likelihood, precision and recall are computed over predictable test reports only. The Fig. 4 caption and the abstract point that way, but the text never states it in one sentence.
- BugScout hyperparameter symbols on p. 1602 are garbled; "alpha and beta = 0.01" is my reading.
- The k used when labelling reports as predictable, and the phase 1 classifier type: not found in the text; confirm they are not in a figure.
- Exact punctuation of the quotes (extraction spacing).
- Reviewer id R2.6 was checked against PLAN.md on 2026-11-27 (undefined MAXCONF and unjustified 0.5 threshold); the "How we can use it" line above was updated.
- The claim that this is the only earlier localizer that declines to answer is ours, not checked here. The paper's own claim is narrower: first "to consider the quality and information sufficiency of bug reports" (p. 1599), as of 2013.
