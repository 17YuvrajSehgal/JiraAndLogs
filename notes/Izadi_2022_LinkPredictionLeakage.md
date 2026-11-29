# Data leakage and generalizability of issue-commit link prediction (LinkFormer)

## Citation

- **APA:** Izadi, M., Rostami Mazrae, P., Mens, T., & van Deursen, A. (2022). *An empirical study on data leakage and generalizability of link prediction models for issues and commits*. arXiv preprint arXiv:2211.00381. {published venue, volume, pages, DOI: to verify}
- **In-text:** (Izadi et al., 2022)
- **PDF:** `referenced-research-papers/Izadi_2022_LinkPredictionLeakage.pdf`
- **Version:** Preprint / journal manuscript. The first page prints "Empirical Software Engineering Journal manuscript No. (will be inserted by the editor)" and "Received: date / Accepted: date" (p. 1). This is the journal's submission template. It does not prove the paper was accepted or published there. No volume, issue, page range or DOI of the paper is printed. Page numbers here are the manuscript's own (1-30) and will differ from any published version.
- **Cite key:** izadi2022linkleakage

```bibtex
@article{izadi2022linkleakage,
  author  = {Izadi, Maliheh and Rostami Mazrae, Pooya and Mens, Tom and van Deursen, Arie},
  title   = {An Empirical Study on Data Leakage and Generalizability of Link Prediction Models for Issues and Commits},
  journal = {arXiv preprint arXiv:2211.00381},
  year    = {2022},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Notes on the citation fields:
- Authors and title are taken from p. 1. Affiliations: Izadi and van Deursen at "Technical University of Delft"; Rostami Mazrae and Mens at "Université de Mons" (p. 1).
- The arXiv id 2211.00381 and the year 2022 come from the search hint, not from the paper text. The text prints no date. This copy is a later revision: Table 3 lists "Last Activity Apr 2023" for most projects (p. 10) and reference [1] is a SANER 2023 paper (p. 25). So the year of this version may be 2023. See "To verify".
- The second author's name is printed "Pooya Rostami Mazrae" on p. 1, but the same person is cited as "P. R. Mazrae" / "Mazrae et al." inside the paper (pp. 9, 26). Check the family-name form before the bib entry is final.

## Why it matters for our paper (2-4 lines)

It gives published, per-project numbers for how much a random train/test split inflates results compared with a time-ordered split on issue-tracker data, and 17 of the 20 projects use Jira. We can cite it in related work and in the evaluation-validity argument (framing b) as evidence that ignoring time order overstates results. But the leak it measures is in **model training** (future pairs in the training set of a classifier). It is not a measurement of a retrieval memory that contains future tickets at inference time. We must cite it as an analogy, not as direct proof of our claim.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study plus a new method (LinkFormer) |
| Data source | 20 open-source projects merged from three earlier studies: Rath et al. (5 projects), Mazrae et al. (12), Lin et al. (3). Commits from GitHub; issues from Jira (17 projects) or GitHub (3 projects) (pp. 8-9, Table 2) |
| Scope (country, system, domain) | Open-source only. Task: decide if an (issue, commit) pair is a true link. Languages: Python, Java, C++, C#, Groovy, Kotlin, JavaScript, Scala (p. 8) |
| Period | Not stated. No date range of issues or commits is given for any project |
| Sample size (N, unit) | "over 233,000 pairs of issues and commits" (p. 3). Table 2 True Links sum to 116,911; balanced 1:1 with False Links this gives 233,822 pairs (my sum from Table 2, p. 9) |
| Main method | Fine-tune a pre-trained RoBERTa (also DistilBERT, ALBERT) binary classifier on issue + commit text and metadata. Compare random 80/10/10 split with time-ordered 80/10/10 split, per project. Then two transfer settings with 5 folds of 4 projects (pp. 12-13) |
| Evaluation (metric, baseline) | Precision, recall, F1 on a balanced test set. Baselines: DeepLink (RNN), Hybrid-Linker (gradient boosting ensemble), T-BERT (Single-BERT) (pp. 13-14) |
| Main finding (one line, with number) | Every model scores lower on the time-ordered split: average F1 falls by 0.07 (LinkFormer, 0.97 to 0.90) up to 0.25 (T-BERT, 0.86 to 0.61) (Tables 4-5, pp. 15-17) |

## Section-by-section notes

### Abstract (pp. 1-2)

- Problem: developers often forget to put the issue id in the commit message, so links are lost. Automatic link recovery exists, but earlier work was tuned for accuracy "on randomly-split datasets, with limited attention given to the impact of data leakage and the generalizability" (p. 1).
- Three things done: (1) fine-tune pre-trained Transformers on text and metadata; (2) use two split policies, random and temporal; (3) two transfer-learning settings for a generic model (p. 1).
- Headline claims: LinkFormer gives "a 48% improvement in F1-measure within a project-based setting" (p. 1). This 48% is the relative gain over T-BERT on the temporal split (0.90 vs 0.61, p. 16). Cross-project F1 is 88% and project-based F1 is 90% (p. 1).
- Also claims shorter training and test time than the alternatives (p. 2). No timing of the baselines is ever reported, so this is not backed by a comparison (see weaknesses).

### 1. Introduction (pp. 2-4)

- Traceability means being able to trace artifacts (issues, tests, code changes) back to each other. It supports bug localization, defect prediction, impact analysis (p. 2).
- Three stated challenges of existing work: "low accuracy, potential data leakage, and limited generalization", and the last two are "relatively understudied" (p. 2).
- The time argument: issues and commits cause each other in sequence (issue I1, commit C1, bug report I2 about C1, fix C2). Random shuffling destroys this order. "splitting a time-aware dataset randomly can result in data leakage between training and testing sets, potentially leading to the overestimation of a model's accuracy" (p. 2).
- Claim of novelty on time: "To the best of our knowledge, the impact of time on the performance of predictive models for recovering links among issue reports and commits has not been thoroughly investigated" (pp. 2-3).
- Generalization gap: earlier studies used "typically around six projects per study" and always trained one model per project (p. 3).
- Dataset size claims: 20 projects, "over 233,000 pairs"; "7.3 times larger than the dataset used in Rath et al.'s study [28] and 46.4 times larger than the dataset employed in Lin et al.'s research" (p. 3).
- Four settings: project-based random split, project-based temporal split, intermediate fine-tuning, cross-project (p. 4).
- Contributions listed: dataset, model, leakage study (Sections 5.1-5.2), generalizability study (5.3-5.4), open code and data (p. 4). Code: `https://github.com/MalihehIzadi/linkformer`. Data: `https://doi.org/10.5281/zenodo.6524460` (p. 4, footnotes 1-2).

### 2. Background and Related Work (pp. 4-8)

- 2.1 (pp. 4-5): Defines issue fields (id, type, status, priority, description, creation date, updated date, resolution) and commit fields (id, message, committer, author, changed files, diff). Table 1 shows an Apache Beam issue and commit that are related but not linked, with little word overlap (p. 5).
- 2.2 (pp. 6-7): Four families of link recovery: information retrieval, heuristic, machine learning, deep learning (from the review by Aung et al.) (p. 6).
  - Heuristic: ReLink, MLink, PaLiMod. Low precision (p. 6).
  - Traditional learning: RCLinker, FRLink, PULink, Rath et al., Hybrid-Linker, Aide-memoire (pull request to issue) (p. 6).
  - Deep learning: DeepLink (Xie et al. and Ruan et al.), T-BERT by Lin et al., which was tested only on three Python projects (p. 7).
  - The gap they state: "the potential impact of time and data leakage between training and testing is not addressed in these studies", and all were trained and tested per project (p. 7).
- 2.3 (pp. 7-8): Context of mined data matters (Mockus; Bird et al.; Kalliamvakou et al.). Key supporting number for us: "Tu et al. [34] analyzed 58 studies related to detecting duplicate issues, localizing issues, and predicting issue-fix time, and revealed that 11 of them were specifically affected by data leakage, while 44 others were suspected to suffer from it" (p. 7). This is Tu et al. (FSE 2018, "Be careful of when"), a paper we should read directly.

### 3. The LinkFormer Approach (pp. 8-12)

**3.1 Data component (pp. 8-11)**

- The 20 projects are the union of three earlier studies. Groovy is the only project shared by two of them (p. 8).
- "While all projects' commits were gathered from GitHub, issues were acquired from either Jira or GitHub" (p. 8). Table 2 shows 17 projects with Jira issues and 3 (Pgcli, Keras, Flask) with GitHub issues (p. 9).
- The paper never uses the word "Apache" for the dataset as a whole. It only calls Beam "the Apache Beam project" (p. 5). Many of the 17 Jira projects are Apache Software Foundation projects by my own knowledge, but that is not stated in the paper, so do not cite the paper for "Apache Jira".
- All projects except Derby were still active in 2023; Derby's last activity is Aug 2019 (pp. 8, 10).
- Missing metadata (authors, timestamps) for the Lin et al. projects was crawled with the GitHub GraphQL API (p. 9).
- Features (pp. 9-10):
  - Text: issue title, issue description, commit message, and code from the diff. Text is tokenized and stop words removed.
  - Metadata: author, committer, timestamps, issue type (mapped to task / feature / bug), commit status (mapped to closed / resolved), one-hot encoded.
  - Only the Git author date is used, not the committer date, following Flint et al. (p. 9-10).
  - Timestamps are cut to the date; the hour is dropped (p. 10).
  - Final feature list: "creator, author, committer, closed, resolved, bug, feature, task, committed time, authored time, created date, and updated date" (p. 10).
- Negative sampling (pp. 10-11): True Links are pairs where the commit names the issue id. False Links pair the same issues with unrelated commits, under four rules: (1) same project; (2) issue and commit within a one-week window; (3) the commit does not mention the issue; (4) issue and commit not by the same author. Then an equal number of False Links is drawn at random, so each project is balanced 1:1 (p. 11).
- The text on p. 10 is confused: it says oversampling or undersampling "can" be used, then says the four constraints are how they "address this problem". What they actually do is rule-based filtering plus random undersampling of False Links.

**3.2 Model component (pp. 11-12)**

- Background on Transformers, BERT, DistilBERT (40% smaller, 60% faster than BERT), RoBERTa, ALBERT (p. 12).
- Three pre-trained models tried: RoBERTa, DistilBERT, ALBERT, picked for "high accuracy, reasonable model size, and short inference time" (p. 12).
- Input: the issue vector is the issue summary plus metadata; the commit vector is the commit message plus metadata. A fully connected classification layer with a sigmoid sits on top (p. 12).
- They say the approach is language-agnostic because "we do not heavily preprocess text or process source code" (p. 12). This conflicts with p. 9, which lists the diff code as a textual feature. It is unclear whether the diff is fed to the model.

### 4. Experiment Design (pp. 12-15)

- **RQ1** project-based, random split: shuffle, 80% train, 10% validation, 10% test (p. 13).
- **RQ2** project-based, temporal split: "the first 80% of each project's data is used for training, and the remaining 20% is used for validation and testing (each use 10% of data)" (p. 13). The newest 10% is the test set (p. 16). The paper does not say which date the pairs are sorted by (issue creation date or commit author date).
- **RQ3** intermediate fine-tuning: train on 80% of the data from 16 projects, then fine-tune further on 80% of each of the 4 held-out projects, validate on 10%, test on the last 10% (p. 13).
- **RQ4** cross-project: train on 16 projects, test directly on the test sets of 4 unseen projects. Five folds of four projects so that every project is tested once (p. 13).
- "experiments for RQ3 and RQ4 are both based on temporally-split data" (p. 13).
- Baselines (pp. 13-14): Hybrid-Linker (gradient boosting on text plus a gradient boosting / XGBoost ensemble on non-text), DeepLink by Ruan et al. (word embedding + RNN + similarity), T-BERT Single-BERT by Lin et al.
- Important statement: "all of these baseline approaches shuffle their data randomly and then split their training and test set. As a result, they do not report the performance of their models on temporally-sorted data" (p. 14).
- Only T-BERT is used for RQ3 and RQ4, because the other two are per-project by design (p. 14).
- Metrics: precision, recall, F1 (p. 14).
- Settings: learning rate 3e-5, 6 epochs, max input length 512, batch size 32. Baselines run from their replication packages. Hardware: one GeForce RTX 2080, Threadripper 1920X, 64 GB RAM (pp. 14-15).
- No random seed, no number of repeated runs, and no statistical test are mentioned anywhere in this section.

### 5. Results (pp. 15-19)

**5.1 RQ1, random split (pp. 15-16, Table 4)**

- Average F1: DeepLink 0.62, Hybrid-Linker 0.84, T-BERT 0.86, LinkFormer 0.97 (p. 15).
- LinkFormer "outperforms the three baselines, namely, DeepLink, HybridLinker, and T-BERT by 56%, 15%, and 13%" (p. 16). These are relative gains (0.97/0.62, 0.97/0.84, 0.97/0.86), not percentage points.
- T-BERT's replication package crashed on Cassandra, so that cell is NA. The authors guess it is because Cassandra has the fewest True Links (147) (p. 16).
- "all the results obtained in the randomly-split case are consistent with previous studies" (p. 16). No numbers from the earlier papers are shown to support this.

**5.2 RQ2, temporal split (pp. 16-17, Table 5)**

- Average F1: DeepLink 0.54, Hybrid-Linker 0.67, T-BERT 0.61, LinkFormer 0.90 (p. 16).
- LinkFormer beats them "by 67%, 34%, and 48%" (relative) (p. 16).
- "all approaches (baselines as well as the proposed approach) perform weaker on the temporally-sorted data. However, this drop in performance varies among models (7% to 25% decline in F1-measure)" (pp. 16-17). The 7% and 25% are absolute F1 points (0.97 to 0.90; 0.86 to 0.61), while the "outperform" percentages on the same pages are relative. The paper mixes the two without saying so.
- Variation across projects: T-BERT has the highest standard deviation (0.23 temporal), LinkFormer the lowest (0.10) (p. 17).
- Data-source effect: the five Rath et al. projects (Maven, Pig, Derby, Drools, Infinispan) "occasionally contain tags", which makes them easier and gives "generally higher scores" (p. 17). What "tags" means is not explained. It likely means the issue key still appears in the text, which would be a different, trivial kind of leak (the label is in the input).
- Boxed insight: "all approaches, including the proposed method and baselines exploit training-testing data leakage in randomly split data" (p. 17).

**5.3 RQ3, intermediate fine-tuning (pp. 17-18, Table 6)**

- Average: T-BERT P 0.66 / R 0.85 / F1 0.72; LinkFormer P 0.92 / R 0.89 / F1 0.90 (p. 18).
- LinkFormer beats T-BERT "by 25%" (relative, 0.90/0.72) (p. 18).
- T-BERT had extra pre-training on CodeSearchNet that LinkFormer did not have (p. 18).
- LinkFormer wins on 19 of 20 projects; the exception is Flask (0.90 vs 0.94) (p. 18).

**5.4 RQ4, cross-project (pp. 18-19, Table 7)**

- Average: T-BERT P 0.59 / R 0.73 / F1 0.61; LinkFormer P 0.90 / R 0.87 / F1 0.88 (p. 19).
- LinkFormer beats T-BERT "by 44%" (relative, 0.88/0.61) (p. 18).
- T-BERT gives high recall and low precision in both transfer settings; LinkFormer is balanced (p. 19).
- Boxed insight: LinkFormer is "comparable" across intermediate, cross-project and project-based temporal settings, so it can be used where "training data is limited or unavailable" (p. 19).

### 6. Discussion (pp. 19-24)

**6.1 Splitting data policy and data leakage (p. 20)**

- The mechanism they name: "Random shuffling of datasets during model training can lead to inadvertent inclusion of future data in the learning process" (p. 20). So the leak is **future data in the training set**.
- They link the fix to "masking future data" in Hawkes-process Transformers (Zuo et al.; Zhang et al.) (p. 20). This is an analogy only; nothing is masked inside their model.
- Rath et al. is said to be the only earlier link-recovery work that considered time, and only as a feature, not as a split rule (p. 20).
- "These findings suggest that previous studies have overestimated the performance of their models when using randomly-split data" (p. 20).
- "T-BERT is drastically affected, with a 25% drop in the average F1-measure when moving from random to temporal policy, while LinkFormer is the least affected model, with only a 7% reduction" (p. 20).
- Why models differ in sensitivity is left open: "In the future work, we aim to investigate the reasons for such varying impact" (p. 20).
- Boxed recommendation: "this study strongly recommends the adoption of temporal splitting policy to assess the performance of learning-based models in real-world settings" (p. 21). In the text extraction this box is interleaved with the 6.2 box, so the exact wording should be checked on the PDF.

**6.2 Generalizability (p. 21)**

- LinkFormer in transfer modes is "comparable" to the project-based temporal mode, with low standard deviation. They conclude it "can be applied to predict missing links for any unseen project, even with limited or no available data" (p. 21). This is a strong claim from 20 open-source projects.
- Boxed recommendation: invest in more generalizable models (p. 21).

**6.3 Runtime and architectures (pp. 21-22)**

- Project-based LinkFormer trains "on average in just 8 minutes per project". The cross-project generic model takes 43 minutes. Predicting the whole Flink test set takes 12 seconds (p. 22).
- RoBERTa is the most accurate backbone; DistilBERT and ALBERT are close (p. 22, Appendix B).
- Boxed recommendation: consider runtime and pick the architecture by resource limits (p. 22).

**6.4 Future direction (pp. 22-23)**

- Many-to-many links (current work is one-to-one), maybe with graph neural networks (p. 22).
- Better use of source code for cross-project linking (p. 22).
- Balancing inside the learner instead of a pre-balanced dataset (p. 23).
- Other artifacts (tests, requirements), other sources (code reviews, pull requests) (p. 23).
- Better negative sampling than a fixed one-week window (p. 23).

**6.5 Threats to validity (pp. 23-24)**

- Internal: correctness of True and False Links; reused datasets may still hold wrong links. The one-week rule for False Links follows earlier work, "However, there exist links that are more than seven days apart" (p. 23).
- External: only open-source projects; findings may not hold for commercial projects (p. 24). Five folds are used for the generic model (p. 24).
- They write: "our best model outperforms the baselines in at least 19 projects out of 20 projects in all settings" and that average scores "are significantly higher in all settings" (p. 24). No statistical test supports "significantly" (see weaknesses), and the "19 of 20" claim is loose for RQ1 (see Table 4 notes).
- Construct: F1 is the standard metric (p. 24).

### 7. Conclusion (p. 24)

- Repeats the two recommendations: use a temporal split for evaluation; build generalizable models. Future work: models that process source code well.
- Funding: ARC-21/25 UMONS3 and DigitalWallonia4.AI ARIAC, grant 2010235 (p. 24). Data availability: Zenodo DOI 10.5281/zenodo.6524460 (p. 25).

### References (pp. 25-26)

- 40 references. Ones worth following for our argument: [34] Tu et al., "Be careful of when: an empirical study on time-related misuse of issue tracking data", ESEC/FSE 2018, pp. 307-318 (p. 26); [9] Flint et al., "Escaping the time pit", MSR 2021 (p. 25); [16] Kochhar et al., "Potential biases in bug localization", ASE 2014 (p. 25); [27] Partachi et al., "Aide-memoire", TOSEM 2022 (p. 26).

### Appendix A. Precision and recall (pp. 27-28, Tables 8-9)

- On the random split all models have balanced precision and recall. On the temporal split they become unbalanced: "T-BERT's precision drops more than its recall. On the contrary, DeepLink's recall decreases more than its precision" (p. 27).
- Averages, random (Table 8, p. 27): DeepLink P 0.66 / R 0.60; Hybrid-Linker 0.83 / 0.85; T-BERT 0.86 / 0.91; LinkFormer 0.97 / 0.96.
- Averages, temporal (Table 9, p. 28): DeepLink 0.62 / 0.50; Hybrid-Linker 0.68 / 0.71; T-BERT 0.57 / 0.74; LinkFormer 0.93 / 0.88.

### Appendix B. Backbone comparison (pp. 27-30, Tables 10-13)

- F1 only, for RoBERTa (LinkFormer), DistilBERT, ALBERT.
- Random: 0.97 / 0.96 / 0.96 (p. 28). Temporal: 0.90 / 0.89 / 0.88 (p. 29). Intermediate: 0.90 / 0.88 / 0.84 (p. 29). Cross-project: 0.88 / 0.88 / 0.86 (p. 30).

## Tables and figures explained

**Figure 1 (p. 8), Figure 2 (p. 11).** Workflow and training diagrams. The figures are not in the text extraction, only the captions. Content not recoverable here.

**Table 1 (p. 5).** One Apache Beam issue and its unlinked fixing commit. Shows that related pairs can share few words. Oddly, the footnote URL is a GitHub issue (`github.com/apache/beam/issues/23671`), while Table 2 lists Beam as a Jira project.

**Tables 2-3 (pp. 9-10).** The 20 projects. True Links per project range from 147 (Cassandra) and 178 (Freemarker) up to 35,590 (Ambari). The dataset is very uneven: Ambari alone is about 30% of all True Links (35,590 of 116,911, my sum). The 17 Jira projects hold 114,391 True Links and the 3 GitHub-issue projects only 2,520 (my sum). With a 10% test split and 1:1 balancing, the test set is roughly 29 pairs for Cassandra and 36 for Freemarker (my estimate: 2 x True Links x 0.10). One wrong prediction moves F1 by several points on those projects.

**Table 4 (p. 15) vs Table 5 (p. 16): the random vs temporal comparison.** This is the part we need. F1 per project. Drop = random minus temporal, in absolute F1 points. Positive means the random split looked better. The drop column is my subtraction from the two tables; the paper prints only the averages.

| Project (issue tracker) | DeepLink rand / temp (drop) | Hybrid-Linker rand / temp (drop) | T-BERT rand / temp (drop) | LinkFormer rand / temp (drop) |
| --- | --- | --- | --- | --- |
| Maven (Jira) | 0.66 / 0.79 (-0.13) | 0.81 / 0.85 (-0.04) | 0.90 / 0.78 (0.12) | 1.00 / 0.97 (0.03) |
| Pig (Jira) | 0.66 / 0.83 (-0.17) | 0.74 / 0.76 (-0.02) | 1.00 / 0.75 (0.25) | 1.00 / 0.99 (0.01) |
| Derby (Jira) | 0.63 / 0.47 (0.16) | 0.85 / 0.86 (-0.01) | 1.00 / 0.54 (0.46) | 1.00 / 1.00 (0.00) |
| Drools (Jira) | 0.64 / 0.47 (0.17) | 0.84 / 0.74 (0.10) | 1.00 / 0.94 (0.06) | 1.00 / 0.99 (0.01) |
| Infinispan (Jira) | 0.55 / 0.57 (-0.02) | 0.87 / 0.85 (0.02) | 1.00 / 0.43 (0.57) | 1.00 / 0.99 (0.01) |
| Cassandra (Jira) | 0.80 / 0.75 (0.05) | 0.91 / 0.63 (0.28) | NA / NA | 0.90 / 0.77 (0.13) |
| Freemarker (Jira) | 0.89 / 0.13 (0.76) | 0.87 / 0.42 (0.45) | 0.11 / 0.16 (-0.05) | 0.97 / 0.71 (0.26) |
| Netbeans (Jira) | 0.59 / 0.09 (0.50) | 0.88 / 0.44 (0.44) | 0.65 / 0.81 (-0.16) | 0.94 / 0.90 (0.04) |
| Calcite (Jira) | 0.66 / 0.44 (0.22) | 0.87 / 0.60 (0.27) | 0.94 / 0.91 (0.03) | 0.99 / 0.97 (0.02) |
| Arrow (Jira) | 0.43 / 0.43 (0.00) | 0.84 / 0.69 (0.15) | 0.94 / 0.91 (0.03) | 0.97 / 0.97 (0.00) |
| Airflow (Jira) | 0.45 / 0.64 (-0.19) | 0.86 / 0.54 (0.32) | 0.97 / 0.60 (0.37) | 0.98 / 0.98 (0.00) |
| Beam (Jira) | 0.66 / 0.54 (0.12) | 0.86 / 0.58 (0.28) | 0.70 / 0.50 (0.20) | 0.95 / 0.75 (0.20) |
| Causeway (Jira) | 0.79 / 0.54 (0.25) | 0.88 / 0.40 (0.48) | 0.92 / 0.12 (0.80) | 0.92 / 0.70 (0.22) |
| Groovy (Jira) | 0.64 / 0.60 (0.04) | 0.88 / 0.54 (0.34) | 0.97 / 0.50 (0.47) | 0.96 / 0.91 (0.05) |
| Ignite (Jira) | 0.64 / 0.52 (0.12) | 0.90 / 0.78 (0.12) | 0.81 / 0.52 (0.29) | 0.94 / 0.94 (0.00) |
| Flink (Jira) | 0.72 / 0.65 (0.07) | 0.91 / 0.68 (0.23) | 0.94 / 0.73 (0.21) | 0.97 / 0.94 (0.03) |
| Ambari (Jira) | 0.82 / 0.67 (0.15) | 0.96 / 0.84 (0.12) | 1.00 / 0.37 (0.63) | 0.99 / 0.94 (0.05) |
| Pgcli (GitHub) | 0.49 / 0.62 (-0.13) | 0.67 / 0.72 (-0.05) | 0.89 / 0.70 (0.19) | 0.95 / 0.75 (0.20) |
| Keras (GitHub) | 0.35 / 0.50 (-0.15) | 0.75 / 0.78 (-0.03) | 0.97 / 0.82 (0.15) | 0.99 / 0.90 (0.09) |
| Flask (GitHub) | 0.42 / 0.57 (-0.15) | 0.68 / 0.62 (0.06) | 0.74 / 0.50 (0.24) | 0.91 / 0.93 (-0.02) |
| **Average (printed)** | **0.62 / 0.54** | **0.84 / 0.67** | **0.86 / 0.61** | **0.97 / 0.90** |
| **Std. dev. (printed)** | 0.15 / 0.18 | 0.07 / 0.14 | 0.21 / 0.23 | 0.03 / 0.10 |

What the numbers mean:

- Size of the inflation, average F1 (from the printed averages, pp. 15-16):

| Model | Random | Temporal | Drop (points) | Drop (relative to random) |
| --- | --- | --- | --- | --- |
| DeepLink | 0.62 | 0.54 | 0.08 | about 13% |
| Hybrid-Linker | 0.84 | 0.67 | 0.17 | about 20% |
| T-BERT (19 projects) | 0.86 | 0.61 | 0.25 | about 29% |
| LinkFormer | 0.97 | 0.90 | 0.07 | about 7% |

  The points column for T-BERT and LinkFormer is what the paper states (p. 20). The DeepLink and Hybrid-Linker drops and all the relative values are my arithmetic. The paper's "7% to 25% decline" (p. 17) is this points column.
- The inflation is not uniform. It is an average over very different projects (my counts from the table above):
  - DeepLink: lower on temporal in 12 projects, equal in 1, **higher on temporal in 7**. Range from -0.19 (Airflow) to +0.76 (Freemarker).
  - Hybrid-Linker: lower in 15, higher in 5. Range -0.05 to +0.48 (Causeway).
  - T-BERT: lower in 17 of 19, higher in 2. Range -0.16 (Netbeans) to +0.80 (Causeway).
  - LinkFormer: lower in 15, equal in 4, higher in 1 (Flask). Range -0.02 to +0.26 (Freemarker). The median drop is only 0.03. Most of the 0.07 average comes from six projects: Freemarker 0.26, Causeway 0.22, Beam 0.20, Pgcli 0.20, Cassandra 0.13, Keras 0.09.
- So the honest summary is: random splits inflate F1 on average for every model, by 7 to 25 points, but for a single project and model the effect can be zero or even reversed. The paper only says "the behavior varies per project as well as per model" (p. 20) and does not show the per-project gaps.
- The ranking of models changes. On the random split T-BERT (0.86) is ahead of Hybrid-Linker (0.84). On the temporal split the simple gradient-boosting Hybrid-Linker (0.67) is ahead of T-BERT (0.61) (pp. 15-16). This is a stronger point for us than the average drop: a random split can pick the wrong winner. The paper does not comment on this flip.
- Standard deviations grow under the temporal split for every model (for example LinkFormer 0.03 to 0.10). Random splits hide between-project variation as well as inflating the mean.
- The Jira subset behaves like the whole. Mean drop on the 17 Jira projects (my calculation): DeepLink 0.12, Hybrid-Linker 0.21, T-BERT 0.27 (16 projects), LinkFormer 0.06. On the 3 GitHub-issue projects: DeepLink -0.14, Hybrid-Linker -0.01, T-BERT 0.19, LinkFormer 0.09. Three projects is too few to say anything about Jira vs GitHub.
- Ceiling effect: LinkFormer scores 1.00 on five projects on the random split and 0.97-1.00 on the same five on the temporal split. These are the five Rath et al. projects that "occasionally contain tags" (p. 17). When the task is this easy, a split comparison can show no gap at all. This pulls LinkFormer's average drop down.
- "Outperforms in at least 19 of 20 projects in all settings" (p. 24) does not hold cleanly for RQ1. On the random split LinkFormer is below Hybrid-Linker on Cassandra (0.90 vs 0.91) and below T-BERT on Groovy (0.96 vs 0.97) and Ambari (0.99 vs 1.00), and ties T-BERT on five more projects (Table 4, p. 15). On the temporal split it is strictly best on all 20 (Table 5, p. 16).
- T-BERT's averages are over 19 projects (Cassandra is NA), the others over 20. Cassandra is one of the hardest projects, so T-BERT's average is slightly flattered. LinkFormer without Cassandra would be 0.970 random and 0.907 temporal (my calculation), so the effect is small.

**Table 6 (p. 18), RQ3 intermediate fine-tuning.** T-BERT F1 0.72 (sd 0.18) vs LinkFormer 0.90 (sd 0.09). For LinkFormer the average is identical to the project-based temporal result (0.90 in Table 5). Per project the change is within plus or minus 0.03 for most projects; the larger moves are Cassandra +0.11, Pgcli +0.07, Keras -0.07 (my subtraction). Meaning: adding 16 other projects before fine-tuning gave **no average gain** over training on the project alone. The paper presents this as "comparable"; it is also a null result for transfer. For T-BERT the extra projects helped (0.61 to 0.72).

**Table 7 (p. 19), RQ4 cross-project.** T-BERT F1 0.61 (sd 0.21) vs LinkFormer 0.88 (sd 0.12).
- LinkFormer loses only 0.02 on average against its own within-project temporal result (0.90). So a model that never saw the target project is almost as good as one trained on it.
- Per project the picture is mixed (my subtraction, Table 7 minus Table 5): Freemarker +0.14 and Cassandra +0.11 (the two smallest projects gain from other projects' data); Keras -0.21, Causeway -0.18, Flask -0.09, Pgcli -0.05, Groovy -0.05, Beam -0.04. The three GitHub-issue Python projects all get worse, which fits the fact that 17 of 20 training projects are Jira-based and mostly Java.
- Causeway cross-project: precision 0.94, recall 0.36, F1 0.52. The model misses almost two thirds of the true links there.
- T-BERT wins one project (Keras, 0.80 vs 0.69).

**Tables 8-9 (pp. 27-28).** Precision and recall behind Tables 4-5. Under the temporal split T-BERT's precision collapses on some projects while recall stays high: Ambari P 0.23 / R 0.94, Infinispan P 0.30 / R 0.76, Groovy P 0.33 / R 1.00, Derby P 0.38 / R 0.94 (p. 28). This means T-BERT says "linked" for most pairs on new data. DeepLink fails the other way on Netbeans (P 0.30 / R 0.05) and Freemarker (P 0.12 / R 0.14) (p. 28). T-BERT on Freemarker has P 0.06 / R 0.94 even on the random split (p. 27), which looks like a broken run, not a real model result.

**Tables 10-13 (pp. 28-30).** Backbone choice matters little on average (at most 0.06 F1 between RoBERTa and ALBERT, in RQ3). Single cells can differ a lot: Cassandra temporal is 0.77 (RoBERTa), 0.86 (DistilBERT), 0.35 (ALBERT) (p. 29). With about 29 test pairs this is noise, and it shows how unstable the small projects are.

## Key findings to cite (with page numbers)

- Average F1 falls for all four models when the split changes from random to time-ordered: DeepLink 0.62 to 0.54, Hybrid-Linker 0.84 to 0.67, T-BERT 0.86 to 0.61, LinkFormer 0.97 to 0.90 (Tables 4 and 5, pp. 15-16).
- The paper's own summary: a "7% to 25% decline in F1-measure" (p. 17); T-BERT "25% drop", LinkFormer "only a 7% reduction" (p. 20). These are absolute F1 points.
- All three baselines were originally evaluated only on randomly shuffled data (p. 14).
- "previous studies have overestimated the performance of their models when using randomly-split data" (p. 20).
- Model ranking flips: T-BERT beats Hybrid-Linker on the random split (0.86 vs 0.84) and loses on the temporal split (0.61 vs 0.67) (pp. 15-16). The paper prints the numbers but does not state the flip.
- Dataset: 20 projects, over 233,000 issue-commit pairs, balanced; 17 projects with Jira issues, 3 with GitHub issues (pp. 3, 9).
- Cross-project (unseen project) F1 for LinkFormer is 0.88 vs 0.90 within-project, both on temporal splits (pp. 16, 19).
- Intermediate fine-tuning F1 for LinkFormer is 0.90, the same as within-project (pp. 16, 18).
- Second-hand number: Tu et al. checked 58 issue-tracking studies; 11 were affected by data leakage and 44 more were suspected (p. 7). Cite Tu et al. directly after reading it, not through this paper.
- Recommendation: "strongly recommends the adoption of temporal splitting policy" (p. 21).

## Quotable sentences

> "splitting a time-aware dataset randomly can result in data leakage between training and testing sets, potentially leading to the overestimation of a model's accuracy and its failure to generalize to real-world settings." (p. 2)

> "It is important to note that all of these baseline approaches shuffle their data randomly and then split their training and test set. As a result, they do not report the performance of their models on temporally-sorted data." (p. 14)

> "all approaches (baselines as well as the proposed approach) perform weaker on the temporally-sorted data. However, this drop in performance varies among models (7% to 25% decline in F1-measure)." (pp. 16-17)

> "Random shuffling of datasets during model training can lead to inadvertent inclusion of future data in the learning process." (p. 20)

> "These findings suggest that previous studies have overestimated the performance of their models when using randomly-split data." (p. 20)

> "to obtain a realistic assessment of the model's performance in practical settings where future data is unavailable, it is crucial to employ a temporal split strategy for the training, validation, and test data" (p. 17)

Note: the extracted text has many missing spaces. The quotes above are re-spaced. Check exact wording against the PDF before using them in the paper.

## Methodology weaknesses and things glossed over

- **No statistical test at all.** No p-values, confidence intervals or effect sizes anywhere. The word "significantly" on p. 24 has no test behind it. The random-vs-temporal comparison is paired (same 20 projects, same models), so a Wilcoxon signed-rank test would have been easy. For us: we cannot cite this paper for a "statistically significant" inflation, only for the observed averages.
- **Single run, no seeds.** A random split depends on the shuffle, and fine-tuning depends on the seed. Neither is repeated or reported. The random-split number for each project is one draw. With test sets of about 29 to 36 pairs on the smallest projects, the per-project gaps are noisy. This is the same criticism our reviewers made of us (R3.1, R3.12).
- **The cause of the drop is not isolated.** The paper attributes the whole gap to "future data in training". At least four other things change between the two splits and are never separated:
  1. Entity overlap. False Links are built from the same issues that appear in True Links (p. 10). Under a random split the same issue (and likely the same commit) sits in train and test with different partners. A model can memorise the issue. This is a leak, but it is not about the future.
  2. Distribution shift. The newest 10% of a project can simply be harder or different (new contributors, new modules, new conventions). A drop from that is real difficulty, not removed leakage.
  3. Class balance. Balance is enforced per project, not per split. The newest 10% may not be 1:1. Test-set class ratios are not reported.
  4. Different test sets. The random and temporal test sets hold different pairs, so the two F1 values are not measured on the same instances. A clean design would fix one test set (the newest 10%) and vary only what goes into training.
- **Leaky features are kept in both splits.** The model input includes `updated date`, and the `closed` / `resolved` status (p. 10). These fields are written after the issue is worked on. An issue's last-update date is often close to its fixing commit's date. This is exactly the time-related misuse Tu et al. describe, and the paper cites Tu et al. but does not check its own features. The temporal split does not remove this.
- **The negative sampling makes time a shortcut.** False Links must lie within one week of the issue (p. 10), while True Links may be more than seven days apart (p. 23). Together with timestamp features, the date gap can separate the classes without any reading of the text. No ablation of metadata vs text is given.
- **Balanced 1:1 test sets are unrealistic.** In real use almost all candidate (issue, commit) pairs are not links. Precision and F1 on a balanced set are far higher than they would be in deployment. All absolute numbers in the paper, for both splits, are optimistic for this reason.
- **Classification, not ranking.** The paper scores isolated pairs. It reports no retrieval metric (Hit@k, MRR, MAP). So it says nothing direct about ranked retrieval of past issues.
- **The sort key for the temporal split is not stated.** A pair has an issue date and a commit date. Which one orders the pairs, and whether an issue can have pairs on both sides of the cut, is not said.
- **RQ4 is only time-ordered inside each project.** The 16 training projects cover the same calendar years as the 4 test projects. That is fine for a cross-project claim, but it is not a "trained only on the past" setting.
- **T-BERT results look fragile.** NA on Cassandra; P 0.06 on Freemarker on the random split (p. 27); and its recall values across Tables 8 and 9 are almost all multiples of about 1/17 (0.94, 0.88, 0.82, 0.76, 0.70, 0.64, 0.58, 0.41, 0.35). This pattern suggests T-BERT was scored on a very small number of positive test items per project, whatever the project size. This is my inference from the printed values, not something the paper says. If true, the headline "25% drop", which is T-BERT's, rests on tiny test sets.
- **Baseline handicap.** T-BERT was designed for text only and with its own pipeline; the paper runs it from its replication package and does not say whether it received the metadata features or was tuned. LinkFormer's large lead may partly reflect input differences.
- **The "tags" remark is not followed up.** If the five Rath et al. projects still carry issue keys or tags in the text (p. 17), then the 1.00 F1 values there come from the label being visible in the input. Those five projects should have been cleaned or reported separately.
- **Relative and absolute percentages are mixed.** "Outperforms by 48%" is relative; "25% drop" is absolute points (pp. 16-17, 20). Easy to misquote.
- **Runtime claim without comparison.** The abstract claims less training and testing time than the alternatives (p. 2), but only LinkFormer's own times are given (p. 22).
- **Model description gap.** It is unclear how metadata is "concatenated" with text for a Transformer, whether the diff code is used (p. 9 says yes, p. 12 says source code is not processed), and how a 512-token limit is shared between issue and commit.
- **Transfer result oversold.** "Any unseen project" (p. 21) is concluded from 20 open-source projects, 17 of them Jira-based and mostly Java, with F1 between 0.52 and 0.99 across projects in the cross-project setting (p. 19).

## Open questions the paper leaves

- Why are some models hurt much more than others by the temporal split? The authors leave this to future work (p. 20). — Partly ours: we can test whether retrieval-style systems (BM25, bi-encoder, hybrid) lose more or less than trained classifiers under a time rule.
- How much of the drop is true future leakage and how much is entity overlap or drift? — Yes, we could answer a version of this. Hold the test set fixed and vary only the memory: (a) past tickets only, (b) past plus future tickets, (c) past plus future with near-duplicates of the query removed.
- Does the inflation also appear for **retrieval memory at inference time**, where no model is trained on the future but the index contains tickets created or resolved after the query incident? — The paper does not address this. This is the gap our paper targets.
- Is the effect statistically reliable across projects and seeds? — We can do the paired test on our own data, and also re-run a paired test on their Tables 4-5 as a small secondary analysis (clearly labelled as ours).
- Do post-hoc fields (updated date, resolution status, comments written after the fix) leak even under a temporal split? — Relevant to us: our Jira tickets carry resolution text and root-cause fields that did not exist when the incident opened. A time rule on creation date alone is not enough; the memory must also be cut by what was known at query time.
- Does the result hold for closed-source or industrial projects (p. 24)? — We cannot answer this with our data.
- Does the result hold with realistic class imbalance and ranking metrics? — We report ranking metrics, so we can.
- Why did the simple model (Hybrid-Linker) overtake the Transformer baseline under the temporal split? — Possible link to our finding that simple pipelines hold up well; worth one sentence.

## How we can use it

- **Related-work sentence (draft):** "Izadi et al. (2022) trained four issue-commit link prediction models on 20 open-source projects, 17 of them tracked in Jira, and found that average F1 was 7 to 25 points lower when the test set was the newest 10% of each project instead of a random 10%. They concluded that earlier studies using random splits had overestimated their models. Their study concerns future data in the training set of a classifier; it does not examine a retrieval memory that holds tickets from after the query time, which is the case we study."
- **Method to borrow:**
  - Report the same system under a random and a time-ordered protocol side by side, per project, and show the gap.
  - Go further than they did: keep the test set fixed, repeat over seeds, run a paired test (Wilcoxon signed-rank over projects), and report whether the system ranking changes, not only the average.
  - Their five-fold leave-four-projects-out design is a simple template for a cross-project check.
- **Compare with our results:** If we measure Hit@5 with a time-unaware memory vs a past-only memory, we can place our gap next to their 7 to 25 F1 points, with a clear note that the metric, task and kind of leak differ. Their ranking flip (T-BERT vs Hybrid-Linker) is the comparison to look for in our own data.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): supports framing (b). It shows the community already accepts that time-unaware evaluation of issue data overstates results, and that this was shown for training splits only. The inference-time memory case is still open. That open case is a defensible novelty claim, provided we do not present this paper as having already shown it.
  - R3.13 (replicability): a model for stating the split rule exactly, and a cautionary example. Their lack of seeds, repeated runs and tests is what we must not repeat (also touches R3.1, R3.12).
- **What this paper does and does not support (be exact):**
  - Supports: "random train/test splits on issue-commit data inflate reported F1 compared with time-ordered splits, by 7 to 25 points on average across four models and 20 projects" (pp. 16-17, 20).
  - Supports: "prior link-recovery baselines were evaluated only on random splits" (p. 14).
  - Does **not** support: any claim about retrieval-augmented systems, incident memory, RCA, or what happens when an index contains future items at inference time. All four models are supervised classifiers with no retrieval step at test time.
  - Does **not** support: a statistically tested effect, or an effect that holds for every project (it reverses in 7 of 20 projects for DeepLink).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no tracing, logs, metrics or LLM agents. The only indirect link is a general evaluation rule that applies to any study on time-ordered operational data: test on data from after the training or memory cut-off, and keep post-hoc fields out of the input. The same rule applies to performance-regression or trace-anomaly datasets built from a project's history.

## To verify

- Published venue, year, volume, pages and DOI. The text shows only the Empirical Software Engineering manuscript template (p. 1). Check arXiv and the journal site before citing it as a journal article.
- arXiv id 2211.00381 and year 2022 come from the search hint, not from the paper. This copy appears to be a 2023 revision (Table 3 "Apr 2023", p. 10; reference [1] dated 2023, p. 25). Record which arXiv version the PDF is.
- Family-name form of the second author: "Rostami Mazrae" (p. 1) vs "Mazrae" (pp. 9, 26).
- Figures 1 and 2 (pp. 8, 11) were not recoverable from the text extraction.
- The two recommendation boxes on p. 21 are interleaved in the extraction. Check exact wording on the PDF before quoting.
- All quotes were re-spaced because the extraction dropped spaces between words. Check each against the PDF.
- Table 4, Cassandra row: read as DeepLink 0.80, Hybrid-Linker 0.91, T-BERT NA, LinkFormer 0.90. Column alignment in the extraction shifts on the NA rows; confirm on the PDF (same for Tables 5-9).
- The per-project "drop" values, the counts of projects that rise or fall, the Jira vs GitHub subset means, the relative percentages and the True Link sums are my arithmetic from the printed tables, not numbers stated in the paper. They were computed by script and the script reproduces the paper's printed column averages (0.62/0.84/0.86/0.97 and 0.54/0.67/0.61/0.90), but label them as "our calculation from Tables 4-5" if used.
- My inference that T-BERT was scored on about 17 positive test items per project (recall values are multiples of about 1/17) is unconfirmed. Check the T-BERT evaluation code in the replication package before repeating it.
- Whether the Jira projects are all Apache Software Foundation projects is not stated in the paper (Drools and Infinispan are, to my knowledge, not Apache). Verify from the project sites if we want to say "Apache Jira".
- Which date field orders the temporal split, and whether metadata was given to the baselines: check the code at `https://github.com/MalihehIzadi/linkformer`.
- Tu et al. numbers (58 studies, 11 affected, 44 suspected, p. 7) are second-hand here. Read Tu et al. (FSE 2018) and cite it directly.
