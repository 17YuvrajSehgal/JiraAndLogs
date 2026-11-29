# Critical review of common log datasets for sequence-based anomaly detection (Landauer et al.)

## Citation

- **APA (only fields confirmed by the text we read):** Landauer, M., Skopik, F., & Wurzenberger, M. A Critical Review of Common Log Data Sets Used for Evaluation of Sequence-based Anomaly Detection Techniques. {year, venue, volume, pages, DOI: to verify, see below}
- **From search metadata, NOT confirmed by the text:** Proc. ACM Softw. Eng. (FSE 2024), DOI 10.1145/3660768, arXiv 2309.02854. The text we read carries no venue, no year, no DOI and no arXiv id. Its only date is a footnote "accessed 04-09-2023" (p. 2).
- **In-text:** (Landauer et al., 2024) if the FSE 2024 record is confirmed. Otherwise (Landauer et al., 2023) for the preprint.
- **PDF:** `referenced-research-papers/Landauer_2024_CriticalReviewLogDatasets.pdf`
- **Version:** preprint (arXiv version, two-column IEEE-style layout, 14 pages). Not the final version. Page numbers below are from this 14-page preprint and will differ from the ACM version. The ACM version may also have extra text (for example a threats section), which this one does not have.
- **Cite key:** landauer2024critical

```bibtex
@article{landauer2024critical,
  author  = {Landauer, Max and Skopik, Florian and Wurzenberger, Markus},
  title   = {A Critical Review of Common Log Data Sets Used for Evaluation of Sequence-based Anomaly Detection Techniques},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Empty fields are on purpose. See "To verify".

## Why it matters for our paper (2-4 lines)

This is a clean example of a "the benchmark makes the task look easy" paper that was accepted at a top SE venue (if the FSE record is confirmed). It shows a recipe we can copy for framing (b): describe the datasets, run very simple baselines, show they match published deep models, then give recommendations. It also gives citable numbers that two fault-injection log datasets (OpenStack, Hadoop) have labels that leave almost no trace in the data. That supports our answer to R1.3 and R2.4. Use in intro, related work, method (baselines) and threats.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical dataset review plus baseline evaluation |
| Data source | Six public log datasets: HDFS (Xu et al., also LogDeep and Loghub versions), BGL (CFDR), Thunderbird (CFDR), OpenStack (Loghub), Hadoop (Loghub), ADFA-LD (Creech et al.) (Table I, p. 4) |
| Scope (country, system, domain) | Log-based anomaly detection on event-type sequences. Distributed file system, two supercomputers, a cloud platform, a Hadoop lab cluster, Linux system calls |
| Period | Data collected 2005-2006 (BGL, Thunderbird), Nov. 2008 (HDFS), about 2013 (ADFA), Oct. 2015 (Hadoop), May 2017 (OpenStack) (Table I, p. 4) |
| Sample size (N, unit) | Sequences: HDFS 575,061; BGL 69,252; Thunderbird 5,855; OpenStack 2,069; Hadoop 978; ADFA 5,951 (Table I, p. 4) |
| Main method | Manual and statistical inspection of each dataset, then 6 families of simple detectors run 25 times each with random 1% normal training samples (10% for Hadoop) (p. 8) |
| Evaluation (metric, baseline) | F1 (mean and max over 25 runs), plus precision, recall/TPR, TNR. Compared with F1 numbers copied from 7 published papers, not re-run (Table II, p. 9) |
| Main finding (one line, with number) | Simple detectors that ignore event order reach F1 96.0 to 98.8 on HDFS and 98.8 on BGL, which is in the range of published deep models (82.3 to 99.9) (Table II, p. 9) |

## Section-by-section notes

### Abstract (p. 1)

- Deep learning detectors increasingly target anomalies that show up as changes in the order of events inside a trace.
- HDFS, BGL, Thunderbird, OpenStack and Hadoop became standard evaluation data, but nobody checked if they fit this purpose.
- The paper analyses six public datasets, looking at how anomalies show up and at simple ways to detect them.
- Claim: "most anomalies are not directly related to sequential manifestations and that advanced detection techniques are not required to achieve high detection rates on these data sets" (p. 1).

### I. Introduction (pp. 1-2)

- Starts from data quality criteria for evaluation datasets: correctness, completeness, relevance, timeliness, realism (p. 1, citing Kenyon et al.). Adds one more: the way anomalies show up must match the type of detector being tested (p. 1).
- Motivation is a personal observation: during manual analysis "we noticed that many anomalies are either straightforward to detect or not directly related to changes of sequential patterns" (p. 1).
- Inspired by Wolsing et al., who showed that simple methods compete with neural networks for industrial control systems (p. 1). So the "simple baselines beat complex models" idea is borrowed from another field.
- Two research questions, written in prose inside the intro, not as a numbered RQ list (p. 1):
  1. "How do anomalies manifest themselves in common log data sets?"
  2. "What are drawbacks that render these data sets inadequate for evaluation of sequence-based anomaly detection techniques?"
- Explicit non-goal: "this study does not recreate or compare any results from state of the art approaches" (p. 2). They did not re-run any deep model.
- Scripts are public: https://github.com/ait-aecid/anomaly-detection-log-datasets (p. 2, footnote 1).
- Three stated contributions (p. 2): a review of common datasets and their properties; a baseline evaluation with simple detectors; a critical discussion of suitability.

### II. Background and related work (pp. 2-3)

- Standard pipeline (Fig. 1, p. 2): parse lines into event templates (for example with Drain), group events into sequences using a sequence identifier (for example the HDFS block id) or a sliding window, then feed sequences, count vectors or embeddings into a detector.
- The authors' own earlier survey of 62 deep learning approaches found that "only a few publicly available log data sets are used by almost all of the reviewed publications" (p. 2).
- Related surveys compare detectors, not datasets. Le and Zhang (ICSE 2022) compared five models on four datasets and found results depend strongly on preprocessing, imbalance and noise. Chen et al. found that unknown event types and anomalies wrongly placed in training data hurt results, and that classic methods are faster than deep ones (p. 2).
- Gap claim: "we are not aware of any works that critically analyze data sets used to evaluate these approaches" (p. 3). Kenyon et al. did this for intrusion detection data, but not for these log datasets.

### III. Analysis of log data sets (pp. 3-7)

Datasets are chosen and ordered by how often they are used, based on the authors' earlier survey. ADFA is added by the authors as a possible alternative (p. 3).

**A. HDFS (pp. 3-4).** The most used dataset and the focus of the paper.
- Collected in 2008 by Xu et al. on a Hadoop cluster with more than 200 nodes (p. 3). Labels are per block id (per sequence), assigned by domain experts.
- How labels were made: more than 575,000 sequences were clustered into event count vectors, which gave only 680 unique vectors to label by hand (p. 3). So the ground truth itself was built from unordered counts. The authors use this later as an argument that order does not matter in HDFS (p. 11).
- The authors get 666 unique count vectors instead of 680, probably because public templates differ from the original ones (p. 3).
- Version problems: the Loghub copy is missing about 22,000 lines for unknown reasons (p. 3). The LogDeep parsed copy has no sequence identifiers and no timestamps, so completeness cannot be checked, and some authors wrongly believe HDFS has no timestamps (p. 3).
- Event types (Fig. 2, p. 3): many event types occur only in anomalous sequences. Table I gives 33 event types in total, 20 seen in normal sequences and 32 seen in anomalous ones (p. 4). So 13 types never occur in normal data (my subtraction from Table I). Event type 20 occurs in both classes but mostly in anomalous ones.
- Length (Fig. 3, p. 3): all normal sequences are longer than 12 events, and "more than a third of the anomalous sequences have short lengths of 2, 3, or 4" (p. 3).
- Duplication (p. 4): 575,061 sequences reduce to 26,814 unique sequences (4.7%), and those reduce to 666 unique count vectors (2.5% of unique sequences, 0.1% of all sequences).
- Why so many unique sequences but so few count vectors: events logged at the same time end up in random order. The three most common normal sequences differ only in where event 22 sits among the first four events (Fig. 4, p. 4). So order variation in HDFS is logging noise, not a sign of a fault.
- Fig. 4 (p. 4) lists the top anomalous sequences. The top five are 2 to 4 events long with counts 1643, 1361, 1307, 1252 and 612. That sums to 6,175, which is about 37% of the 16,838 anomalous sequences (my sum, consistent with "more than a third").

**B. BGL (pp. 4-5).**
- Supercomputer at LLNL, 32,768 nodes upgraded to 65,536, logs from 2005-2006 (p. 4). Real production system.
- Labels are per event, not per sequence. Labelled events form "almost completely disjoint sets": the label "does not depend on the context of occurrence of the event but can be inferred from the event message itself" (p. 5). In plain words, you can tell an anomaly from the single log line.
- Table I: 394 event types, 339 in normal and 60 in anomalous (p. 4). 339 + 60 = 399, so only about 5 types are shared (my arithmetic).
- To compare with other work, a sequence is called anomalous if it has at least one anomalous event (p. 5). Sequences are built from node identifiers. This gives 45.4% anomalous sequences (Table I, p. 4).
- No simple length rule separates classes, but a few anomalous sequences have more than 10,000 events (p. 5). One bad event makes the whole long sequence anomalous. The authors say splitting would be sensible but keep it unchanged (p. 5).
- Loghub copy: a few lines missing or labelled differently for unknown reasons (p. 4).
- Different papers group BGL differently (node ids versus time windows) (p. 4). That alone makes results hard to compare.

**C. Thunderbird (p. 5).**
- Supercomputer at Sandia, same period as BGL, 211,212,192 lines and 6,178 event types (Table I, p. 4). Most papers use only the first 5 million or 20 million lines. This paper uses all of it (p. 5).
- Sequence identifiers exist but most works ignore them and use windows (p. 5). Identifier groups: 77.1% two characters plus digits, 17.1% period plus digits, 4.8% complex descriptors, 0.4% user names, 0.3% "ibr", 0.2% number signs, 0.1% IP addresses (p. 5).
- Same finding as BGL: anomalous events are recognisable from the message syntax alone (p. 5).
- With node-id sequences, 73.6% of the 5,855 sequences are anomalous and every sequence is unique (Table I, p. 4).

**D. OpenStack (pp. 5-6).**
- Made by the DeepLog authors. "synthetically produced for the purpose of evaluating anomaly detection techniques" (p. 5): a script repeats VM tasks, and three anomaly types are injected (a timeout, and errors during VM destruction and cleanup).
- Only 27.8% of lines carry a VM instance identifier. All other lines are dropped from the analysis (p. 5).
- Original data no longer available. They use the Loghub copy (p. 5).
- 98.5% of normal sequences and 98.5% of anomalous sequences are identical to a sequence in the other class (Table I, p. 4; p. 5). Only 27 unique sequences exist in total.
- The original authors said anomalies should show in timing. The authors check inter-arrival times (Fig. 7) and find no meaningful difference. "Only 5 out of 198 anomalous sequences show an increase of inter-arrival time between event type 3 and event type 22" (p. 6). That is 2.5%.
- Other authors saw the same problem (p. 6). The dataset is dropped from the evaluation.

**E. Hadoop (p. 6).**
- "synthetically generated in a lab environment" (p. 6): WordCount and PageRank runs, then three injected faults (machine down, network disconnected, disk full).
- Original data no longer available. Loghub copy used (p. 6).
- 83.2% of normal sequences have an identical twin in the anomalous set. 75.5% of anomalous sequences are identical to a normal one (p. 6).
- 82.9% of sequences are anomalous (811 of 978) (Table I, p. 4).
- Some event types occur only in anomalous runs, but many come from a single run, for example "Failed to renew lease" printed every second (p. 6).
- They also compared event parameters of identical sequences by hand and found nothing that separates the classes (p. 6).
- Kept in the evaluation only "to emphasize issues with misleading evaluation metrics" (p. 6).

**F. ADFA (pp. 6-7).**
- ADFA-LD, made in 2013 by Creech and Hu. A test environment with vulnerable web applications. System call logs during normal use and six attack cases (p. 6). So this is also a testbed with injected events, but the events are attacks and the data are system calls.
- All event types (system call numbers) in the data also occur in normal sequences, except one occurrence of type 173 (Fig. 9, p. 6). So "new event type" cannot find the attacks.
- Anomalous sequences are not shorter or longer than normal ones (p. 7).
- Not used by a single paper in their survey (p. 7). Proposed as a better dataset because system calls need no parsing and are logged in a consistent order (p. 7).

**G. Data set complexity (p. 7).**
- N-gram entropy (Fig. 10): Thunderbird and ADFA have the highest total entropy. After normalising for the number of event types, ADFA is highest, HDFS close behind. OpenStack is low and does not grow with N (p. 7).
- Lempel-Ziv complexity (Fig. 11): all datasets are at a similar level except OpenStack, which flattens after about 1,000 processed events because new sequences repeat old sub-sequences (p. 7). HDFS ends slightly lower than the rest.
- No numeric values are given in the text for these two measures. Only the plots carry them.

### IV. Evaluation study (pp. 7-11)

**A. Setup (pp. 7-8).**
- Five datasets: HDFS, BGL, Thunderbird, Hadoop, ADFA (p. 7).
- Detectors must be generic and simple enough that one can see why an instance was flagged (p. 7). Input is only event-type sequences plus timestamps, same as typical deep models.
- Semi-supervised: train on normal data only. Random 1% of normal sequences for training, following DeepLog. 10% for Hadoop because it has only 167 normal sequences (p. 8). Test set is the rest of the normal data plus all anomalies.
- 25 repetitions of sampling and evaluation per dataset and detector (p. 8).
- Metrics: precision, recall/TPR, TNR, F1 (p. 8).
- Threshold: detectors have zero or one threshold. They try all values from 0 to 1 in steps of 0.01 and "select the one that maximizes F1" (p. 8). This uses the test labels. See weaknesses.

**B. Detection techniques (pp. 8-9).** These are the simple baselines.
1. New event types: flag a sequence if it has an event type never seen in training. No threshold (p. 8).
2. Deviating sequence lengths: learn min and max length in training, flag anything outside. No threshold. Also combined with (1) by OR (p. 8).
3. Event count vector clustering (ECVC): turn each sequence into a vector of event counts, flag it if its L1 similarity to every training vector is below a threshold. Variant with IDF weighting. Also combined with (1) and (2) by OR (p. 8). Ignores order.
4. N-grams with N = 2, 3, 10: learn all contiguous sub-sequences from training, flag a test sequence if its share of unseen sub-sequences exceeds a threshold (Forrest et al., 1996) (p. 8). Uses order.
5. Edit distance: normalised edit distance to every training sequence, flag if no close match (p. 8). Uses order.
6. Event timing: learn min and max inter-arrival time for each pair of consecutive event types, flag if a test gap is too far outside the range (p. 9).

**C. Results (pp. 9-11).**

*1) Sequence-based detection (pp. 9-10).*
- HDFS is evaluated twice (LogDeep copy and Xu et al. original) because results differ. New events plus length gives F1 90.4% on LogDeep but only 72.0% average on the original (p. 9).
- Reason: the LogDeep training split has no event type 20. Type 20 is an anomaly indicator that also occurs in 219 (0.04%) of normal sequences. If a random sample pulls one of those into training, the detector stops flagging type 20 and scores drop (p. 9). So the widely used LogDeep split is an unusually lucky sample.
- "for the HDFS data set, more than half of all anomalies are very simple to detect based on the combination of new event types and sequence lengths" (p. 9).
- ECVC beats edit distance and N-grams on HDFS. The authors read this as: position of events matters less than how often they occur, and random ordering of simultaneous events hurts order-based methods (p. 9).
- BGL: new event type detection alone is enough for competitive results (p. 9).
- Thunderbird: edit distance is best, ECVC and new-event close behind. The authors say this shows order is "a relevant factor" here (p. 10).
- Hadoop: F1 91.5%, TPR 100%, precision 84.4%, but TNR 0%. The detector flags every sequence (p. 10). The good-looking F1 has no value.
- ADFA: low precision for all detectors, and no clear difference between order-based and count-based detectors (p. 10). Proposed as a candidate for future work.

*2) Influence of thresholds (pp. 10-11).*
- They admit: "In practice, however, such a fine-tuning is not feasible due to the lack of a ground truth" (p. 10).
- Fig. 13 comes from a single run (p. 10).
- HDFS: ECVC gives high F1 for thresholds below 0.1. ECVC and 2-gram have near perfect TNR at any threshold (p. 10).
- BGL: ECVC and edit distance work for thresholds below 0.25 (p. 10).
- Thunderbird: 2-gram finds no true positives for any threshold above 0, because a few very different sequences squash all normalised scores toward 0 (p. 11).
- Hadoop: best F1 is at threshold 0, where everything is flagged and TNR is 0% (p. 11).
- Conclusion: thresholds must be tuned per dataset (p. 11).

*3) Event-based detection (p. 11).*
- For BGL and Thunderbird, new-event-type detection on single events gives "very high detection scores and TNR of around 99.9%" with only 1% training data (p. 11, Fig. 14). Exact F1 values are only in the figure.

### V. Discussion (pp. 11-13)

**A. Appropriateness of data sets (pp. 11-12).**
- Core statement: "the link between anomalies and sequential patterns is less pronounced than expected" (p. 11).
- Table III (p. 12) is the answer to both RQs, one row per dataset version.
- HDFS: anomalies show as new event types, short lengths and event counts. None needs ordered sequences (p. 11).
- Strong claim about DeepLog-style models: "a major part of their correctly detected instances thus implicitly relies on simple detection of new events [7] or detection of short sequences as a result of padding" (p. 12). And HDFS scores "give the misleading impression that a majority of anomalies are disclosed by the complex sequence-based detection techniques, even though they make up a much smaller share" (p. 12). This is argued, not measured. They did not run DeepLog.
- BGL and Thunderbird: no need for sequences. Still good for other tasks such as parser generation (p. 12).
- Hadoop and OpenStack: "We therefore advise against using these data sets for evaluation of anomaly detection techniques" (p. 12).
- ADFA: promising because simple detectors fail. But: "our experiments are not suitable to confirm that the anomalies in the ADFA data set indeed manifest as changes of sequential patterns" (p. 12).
- On why bad benchmarks survive: researchers are drawn to data that is convenient (labelled, large, pre-processed) and accepted by the community. They expect HDFS to stay in use "unless superior alternatives are proposed" (p. 12).

**B. Appropriateness of evaluations (pp. 12-13).**
- Results are "hardly reproducible or comparable". Many authors do not publish code, parameters and data. Even re-implementations of the same model on the same data do not agree across papers (p. 12).
- Authors tune parameters, repeat runs and report only the best result (p. 12).
- Train/test splits vary widely: 1%, 20%, 50%, 80% (p. 12). Random versus chronological sampling also changes results a lot (p. 12).
- Some papers report only precision, recall and F1 and leave out false positive rate or TNR, which hides the Hadoop-type failure (pp. 12-13).
- Deep models are hard to explain, so the real reason a sequence is flagged can go unnoticed. Evaluations should be able to show the benefit of deep models clearly, to justify their runtime cost (p. 13).

**C. Recommendations and future work (p. 13).** Five recommendations:
1. Create new datasets built for sequence-based detectors. System call logs like ADFA are suggested because they are ordered, easy to group, need no parsing, and "enable anomaly injection by executing adverse functions on the host".
2. Repeat runs and report scores with variances. Best-run reporting makes detectors look better than they are.
3. "Ensure that data sets are suitable for evaluation. In particular, the way anomalies manifest in the data should be verified and explained beforehand."
4. "Use simple detection techniques fitting to the anomaly manifestations as baselines for comparison."
5. Ensure reproducibility: publish code and data, state sampling strategy, splits and parameters, and discuss their influence.

Stated limits and future work (p. 13):
- Detectors use only event types and timestamps. Anomalies often show in event parameters, which are not used. A simple "new value in a categorical parameter" detector is suggested.
- Only semi-supervised detection is covered. Supervised classification is future work.
- Confirming that ADFA anomalies are truly sequential is future work (p. 12).

### VI. Conclusion (p. 13)

Repeats the main points: order changes "hardly occur as part of anomalies"; in HDFS, shuffled sub-sequences come from simultaneous logging, not from faults; some datasets have anomalous sequences that do not differ from normal ones at all; simple detectors reach competitive rates; new datasets and better evaluation methods are needed.

### Appendices

None in this version. No threats-to-validity section in this version.

## Tables and figures explained

**Table I (p. 4): overview of the six datasets.** One column pair (absolute, relative) per dataset. Rows: lines, parsed events, event types, sequences, unique sequences, sequences shared with the other class, unique count vectors, count vectors shared with the other class, dates, duration, number of anomaly labels, label type.

Rows that matter most:

| Dataset | Sequences | Anomalous share | Unique sequences | Anomalous sequences identical to a normal one | Event types (normal / anomalous / total) |
| --- | --- | --- | --- | --- | --- |
| HDFS | 575,061 | 2.9% | 26,814 (4.7%) | 17 (0.1%) | 20 / 32 / 33 |
| BGL | 69,252 | 45.4% | 27,571 (39.8%) | 0 | 339 / 60 / 394 |
| Thunderbird | 5,855 | 73.6% | 5,855 (100%) | 0 | 5,577 / 652 / 6,178 |
| OpenStack | 2,069 | 9.6% | 27 (1.3%) | 195 (98.5%) | 30 / 27 / 30 |
| Hadoop | 978 | 82.9% | 223 (22.8%) | 612 (75.5%) | 229 / 345 / 349 |
| ADFA | 5,951 | 12.5% | 3,852 (64.7%) | 6 (0.8%) | 174 / 90 / 175 |

What it means:
- HDFS is almost all duplicates. 95% of sequences repeat another one. A detector is scored mostly on a small set of repeated patterns.
- BGL and Thunderbird, when grouped by node id, are not "rare anomaly" problems at all. Close to half and three quarters of the sequences are anomalous.
- OpenStack and Hadoop have a label problem. If 98.5% and 75.5% of anomalous sequences are exactly equal to a normal sequence, no detector that sees only event sequences can separate them. Any high score on them is an artefact.
- Label type: sequences for HDFS, OpenStack, Hadoop, ADFA. Events for BGL and Thunderbird. Distinct anomaly labels: 1, 43, 33, 1, 3, 6.

**Table II (p. 9): mean and maximum F1 over 25 runs.** F1 in percent. First HDFS column (LogDeep) has a single value because that split is fixed.

| Detector | HDFS LogDeep | HDFS Xu et al. | BGL | Thunderbird | Hadoop | ADFA |
| --- | --- | --- | --- | --- | --- | --- |
| Event | 63.3 | 53.9 (79.0) | 98.8 (99.4) | 92.4 (94.3) | 28.8 (32.7) | 22.1 (33.2) |
| Length | 54.1 | 56.0 (59.0) | 2.8 (12.1) | 65.1 (96.6) | 19.4 (50.8) | 2.9 (6.3) |
| Event + Length | 90.4 | 72.0 (92.7) | 98.7 (99.4) | 91.9 (94.0) | 33.5 (53.7) | 22.4 (32.8) |
| ECVC | 96.0 | 96.0 (96.6) | 93.5 (94.0) | 94.7 (97.0) | 91.5 (91.5) | 33.9 (46.5) |
| Event + Length + ECVC | 98.8 | 96.4 (98.7) | 98.7 (99.4) | 91.9 (94.0) | 91.5 (91.5) | 31.6 (37.9) |
| ECVC (idf) | 96.3 | 96.5 (97.5) | 93.7 (94.3) | 94.7 (97.0) | 91.5 (91.5) | 31.0 (38.9) |
| Event + Length + ECVC (idf) | 96.9 | 97.1 (98.4) | 98.7 (99.4) | 91.9 (94.0) | 91.5 (91.5) | 30.6 (38.2) |
| 2-gram | 85.2 | 86.2 (95.9) | 92.3 (93.0) | 84.9 (84.9) | 91.5 (91.5) | 27.9 (30.3) |
| 2-gram + Length | 95.1 | 87.8 (95.6) | 96.1 (96.9) | 84.9 (84.9) | 91.5 (91.5) | 26.5 (29.0) |
| 3-gram | 81.5 | 85.3 (91.0) | 62.7 (62.7) | 84.9 (84.9) | 91.5 (91.5) | 28.4 (29.6) |
| 10-gram | 33.5 | 5.7 (5.7) | 62.7 (62.7) | 84.9 (84.9) | 91.5 (91.5) | 28.2 (28.8) |
| Edit | 71.8 | 71.6 (72.0) | 93.4 (93.6) | 95.2 (97.4) | 91.5 (91.5) | 34.3 (44.0) |
| Event + Length + Edit | 97.8 | 83.3 (98.0) | 98.7 (99.7) | 91.9 (94.0) | 91.5 (91.5) | 32.4 (36.2) |
| Event Timing | - | 45.0 (53.2) | 81.6 (82.5) | 89.1 (95.5) | 89.1 (91.4) | - |

Published numbers copied by the authors (same table, p. 9): Le et al. 96.6 / 99.9 / 76.0 (HDFS LogDeep / BGL / Thunderbird); Guo et al. 82.3 / 90.4 / 96.64; Yang et al. 98.8 (HDFS LogDeep) and 98.2 (BGL); Chen et al. 94.5 (HDFS Xu) and 96.7 (BGL); Meng et al. 95.0 and 96.0; Catillo et al. 95.0 (BGL) and 97.0 (Hadoop); Sudqi Khater et al. 94.9 (ADFA). Column positions for these rows are read from the spacing of the extracted text. See "To verify".

What the numbers mean:
- HDFS: two rules with no learning and no threshold (unseen event type, length outside training range) already give F1 72.0 on average and up to 92.7. A count-vector detector with no order information gives 96.0. Adding the two rules gives 96.4 to 98.8. Published deep models are at 82.3 to 98.8. So the order-aware deep models have no visible room to add value on HDFS.
- HDFS: order-aware simple detectors are worse than the order-free one (edit distance 71.6, 2-gram 86.2, against ECVC 96.0). Using order hurts, because order in HDFS is partly random.
- BGL: one rule (unseen event type) gives 98.8. Published models are at 90.4 to 99.9.
- Thunderbird: unseen event type gives 92.4, edit distance 95.2. Published: 76.0 and 96.64.
- Mean versus max gaps are large for some cells (HDFS Event 53.9 mean, 79.0 max; Event + Length + Edit 83.3 mean, 98.0 max). A paper that reports the best run would report a number 15 to 25 points above the typical one. This is the paper's evidence for recommendation 2.
- LogDeep versus original HDFS: Event + Length is 90.4 on LogDeep and 72.0 on the original. An 18-point gap from the choice of preprocessed copy alone.
- ADFA: best simple detector is 34.3 mean. The copied published number is 94.9.

My own check, not in the paper: several cells equal the score of a detector that flags everything. With N anomalous sequences and the normal test set, "flag all" F1 works out to about 5.7 for HDFS, 62.7 for BGL, 84.9 for Thunderbird, 91.5 for Hadoop and 22.5 for ADFA (computed from Table I counts, p. 4, with 1% or 10% of normals removed for training). These match exactly the HDFS 10-gram cell (5.7), the BGL 3-gram and 10-gram cells (62.7), all Thunderbird N-gram cells (84.9) and all Hadoop cells (91.5). The paper says this only for Hadoop (p. 10) and hints at it for Thunderbird 2-gram (p. 11). Two consequences:
- The F1 floor is very different per dataset. 84.9 on Thunderbird is the score of doing nothing useful. So Thunderbird's best 95.2 is only about 10 points above trivial.
- On ADFA all simple detectors score 22.1 to 34.3 against a trivial 22.5. They are close to useless there. This supports "ADFA is hard for these detectors" but not yet "ADFA is a good benchmark".

**Table III (p. 12): anomaly manifestations and issues per dataset version.** This is the paper's answer to both RQs.
- HDFS: new event types, sequence lengths, event counts. Issues: most anomalies easy; random order in some sub-sequences; LogDeep training data not representative and gives "excessively high detection rates"; LogDeep has no timestamps; Loghub is missing lines.
- BGL: new event types. Detectable without sequences. Sometimes analysed with sliding windows although identifiers exist. Loghub has missing or relabelled lines.
- Thunderbird: new event types. Detectable without sequences.
- OpenStack: manifestation "None". Anomalies show neither in sequences nor in timing.
- Hadoop: new event types (few), none (most).
- ADFA is not in this table.

**Figures.** Content could not be recovered from the text file. What the text says about them:
- Fig. 1 (p. 2): pipeline from raw logs to parsed events to sequences to windows.
- Fig. 2, 5, 8, 9 (pp. 3, 5, 6): event type frequencies in normal versus anomalous sequences for HDFS, BGL, Hadoop, ADFA.
- Fig. 3, 6 (pp. 3, 5): sequence length distributions for HDFS and BGL.
- Fig. 4 (p. 4): top seven normal and anomalous HDFS sequences with counts. Readable in the text. The most common normal sequence occurs 73,691 times.
- Fig. 7 (p. 5): OpenStack inter-arrival times as boxplots. No visible difference between classes (p. 6).
- Fig. 10, 11 (p. 7): N-gram entropy and Lempel-Ziv complexity.
- Fig. 12 (p. 10): boxplots of TPR, precision, TNR, F1 over 25 runs for HDFS, BGL, Hadoop, ADFA. Thunderbird is not in the caption.
- Fig. 13 (p. 11): metrics against threshold.
- Fig. 14 (p. 11): event-level detection on BGL and Thunderbird, TNR around 99.9%.

## Key findings to cite (with page numbers)

- Only a few public log datasets are used by almost all of 62 surveyed deep learning approaches (p. 2).
- HDFS: 575,061 sequences contain only 26,814 unique sequences (4.7%) and 666 unique event count vectors (p. 4).
- HDFS: all normal sequences are longer than 12 events, while more than a third of anomalous sequences have length 2, 3 or 4 (p. 3).
- HDFS ground truth was itself made by clustering unordered count vectors (pp. 3, 11).
- HDFS: unseen event type plus length rule gives F1 72.0 mean, 92.7 max; count-vector clustering gives 96.0; combined 96.4 to 97.1 mean on the original data and 98.8 on the LogDeep copy (Table II, p. 9).
- HDFS: more than half of all anomalies are found by the combination of new event types and sequence lengths (p. 9).
- HDFS: the LogDeep copy gives 90.4 where the original gives 72.0 for the same detector, because its training split lacks event type 20 (p. 9).
- BGL: unseen-event-type detection alone gives F1 98.8 mean (Table II, p. 9). Event-level TNR is about 99.9% with 1% training data (p. 11).
- BGL and Thunderbird: anomalous events can be told from the log message itself, without context (p. 5).
- OpenStack: 98.5% overlap between normal and anomalous sequences; only 5 of 198 anomalous sequences show the expected timing change (pp. 5-6).
- Hadoop: 83.2% of normal and 75.5% of anomalous sequences have an identical twin in the other class (p. 6). F1 91.5% with TNR 0% (p. 10).
- The authors advise against using Hadoop and OpenStack for anomaly detection evaluation (p. 12).
- Training shares used across papers range over 1%, 20%, 50% and 80% (p. 12).
- Loghub copies of HDFS (about 22,000 lines missing) and BGL (lines missing or relabelled) differ from the originals for unknown reasons (pp. 3, 4).

## Quotable sentences

> "Our findings suggest that most anomalies are not directly related to sequential manifestations and that advanced detection techniques are not required to achieve high detection rates on these data sets." (p. 1)

> "the label of a specific event does not depend on the context of occurrence of the event but can be inferred from the event message itself." (p. 5)

> "This renders application of anomaly detection techniques that only consider event sequences without contextual information infeasible." (p. 6, on OpenStack)

> "However, TNR of 0% reveals that in fact the detector just reports every single sequence as anomalous and thus the detection results are of no practical value." (p. 10)

> "Just because a data set is widely used in scientific publications does not necessarily mean that it is automatically a good choice." (p. 12)

> "Presenting only the results from the best run with fine-tuned parameters causes that detection capabilities appear better than they are." (p. 13)

> "In particular, the way anomalies manifest in the data should be verified and explained beforehand." (p. 13)

> "Use simple detection techniques fitting to the anomaly manifestations as baselines for comparison." (p. 13)

## Methodology weaknesses and things glossed over

- **No number for "share of anomalies that need sequence information".** The title claim is that most anomalies are not sequential, but the paper never reports a count or percentage of anomalies that need order to be found. The closest evidence is indirect: "more than half" for HDFS from a boxplot (p. 9), and order-free ECVC reaching 96.0. If we cite this paper, we must cite the baseline F1 values, not a share.
- **Thresholds are tuned on test labels.** The threshold that maximises F1 is picked per dataset using ground truth (p. 8). The authors admit this is not possible in practice (p. 10). So ECVC, N-gram, edit and timing scores are upper bounds. The Event and Length rules have no threshold, so their numbers are clean.
- **The comparison with deep models is not a controlled one.** Published F1 values are copied from papers with different splits and "often only report the best scores" (p. 9). No deep model was re-run (p. 2). "Competitive" is fair as a rough statement. A ranking would not be.
- **The claim about DeepLog relies on other papers.** That deep models' correct detections "implicitly" come from new events and padding (p. 12) is supported by citations [7] and [33], not by an experiment here.
- **Trivial "flag everything" scores are not reported as a baseline.** They are discussed only for Hadoop. My check shows that the same thing happens in other cells (HDFS 10-gram, BGL 3-gram and 10-gram, all Thunderbird N-grams). A reader who looks only at Table II would take 84.9 on Thunderbird as a real result.
- **Sequence-level labelling of BGL and Thunderbird is a choice that shapes the result.** Whole node-id sequences, some over 10,000 events long, become anomalous from one bad event (p. 5). This gives 45.4% and 73.6% anomalous sequences. The authors note it and keep it "for consistency".
- **Random sampling of training data.** Training normals are drawn at random from the whole timeline (p. 12). That lets the detector see event types from the future. Le and Zhang showed chronological splits give lower scores. The simple baselines would likely drop under a chronological split. Not tested.
- **Only mean and max are tabulated.** No standard deviation or interval in the text. Variance is only in Fig. 12.
- **ADFA is recommended on thin evidence.** The argument is "simple detectors fail, so it may need sequence information". The authors admit they cannot confirm this (p. 12). Low scores could also come from noisy labels or from normal and attack traces being truly mixed. The gap to the copied 94.9 is not discussed. I am not sure the 94.9 comes from a semi-supervised setting; if it is supervised, the comparison is not like for like.
- **ADFA is itself a testbed dataset from about 2013**, yet timeliness and realism are listed as quality criteria on page 1. The criteria from page 1 are never applied one by one to each dataset.
- **Only event types and timestamps are used.** Event parameters and message text are ignored (p. 13). A dataset called "unusable" here (Hadoop, OpenStack) could still carry signal in parameters or in lines without an identifier. For OpenStack 72.2% of lines were dropped (p. 5). For Hadoop they did check parameters by hand, but only for "common identical sequences" (p. 6).
- **Duplicates are counted in the scores.** With 95% duplicate sequences in HDFS, F1 is dominated by a few patterns. No score on de-duplicated data is given.
- **No threats-to-validity section** in this version. Parsing templates differ from the original (666 against 680 vectors, p. 3) and their effect is not studied.
- **Fig. 13 uses one run** (p. 10).
- **RQ answers are qualitative.** Table III lists manifestation types, not how many anomalies fall into each type.

## Open questions the paper leaves

- What share of anomalies in each dataset truly needs order information? Not measured. A per-anomaly attribution (which detector family finds it first) would answer it.
- Do the simple baselines hold up with a chronological split and a threshold chosen without test labels?
- Do ADFA anomalies really show as order changes? Left for future work (p. 12).
- Would parameter-based or text-based detectors rescue Hadoop and OpenStack? Left open (p. 13).
- How do supervised methods behave under the same analysis? Left for future work (p. 13).
- How should a dataset builder prove that an injected fault left a trace in the collected data? The paper says "verify and explain beforehand" (p. 13) but gives no procedure. Our work could propose one for incident telemetry: a manifestation check per injected fault.
- Does the same "too easy" pattern hold outside anomaly detection, for example in incident retrieval or triage benchmarks? Not covered. This is the direct opening for our framing (b).
- Nothing is said about logs as they appear in bug reports (pasted, partial, noisy). All data here are complete machine-collected log streams. Whether the easy signals (unseen template, length) survive in pasted fragments is open, and we could test it.

## How we can use it

- **Related-work sentence (draft):** "Landauer et al. showed that on the standard log anomaly detection benchmarks, rules as simple as flagging unseen event types or unusual sequence lengths reach F1 scores comparable to published deep learning models, and that two fault-injection datasets contain anomalous sequences that are identical to normal ones (Landauer et al., 2024). We ask the same question for incident retrieval and triage benchmarks." (Check year and venue first.)
- **Method to borrow:**
  - The paper structure: describe each dataset with a fixed set of properties (duplication, class overlap, label granularity, version differences), then run simple baselines, then one table that maps each dataset to "how the signal shows up" and "issues", then numbered recommendations.
  - The "overlap between classes" row of Table I. For our data: how many positive and negative windows or tickets are identical after the representation step. If overlap is high, the label cannot be learned from that view.
  - A ladder of baselines from trivial to simple, including a "flag everything" or "always predict majority" row. The paper misses this row. We should add it and print the trivial floor next to every metric.
  - 25 repeated random samples, with mean and max shown side by side to expose best-run reporting.
  - Always report TNR (or an equivalent) next to F1 on imbalanced data.
  - Check dataset versions against the original (Loghub and LogDeep copies differ from the source).
- **Compare with our results:** our WoL slice has the same failure as Hadoop here: a single-class set where the trivial predictor wins. We can cite the Hadoop F1 91.5% / TNR 0% case (p. 10) as the known precedent and show we report the trivial ceiling. For our synthetic fault-injection telemetry (Online Boutique, OTel Demo), run a per-fault manifestation check before any model result.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: precedent that a critical dataset review with simple baselines counts as a contribution at a top SE venue (if FSE is confirmed). Their three contributions (p. 2) are review, baseline evaluation, critical discussion. No new method.
  - R1.3: evidence that the split is not simply "real good, synthetic bad". The two real supercomputer datasets are trivially easy; the two lab fault-injection datasets have labels with no trace; the dataset the authors like best (ADFA) is also a testbed. What matters is whether the fault shows in the data and whether a trivial rule finds it. This lets us argue for checking manifestation instead of only apologising for synthetic data.
  - R2.4: gives the properties to compare between synthetic and real corpora (duplication rate, class overlap, share caught by trivial rules).
  - R3.13: recommendation 5 and section V-B are a checklist: publish code and data, state sampling, splits, parameters, report variance over repeated runs.
  - Also touches R3.1 and R3.12 (repeat runs, report variance, mean against max).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- ADFA-LD is a system call trace dataset. The authors argue system call traces are a better base for sequence benchmarks than application logs because they need no template parsing and keep a consistent order (pp. 7, 12, 13). This is the same kind of data that `strace`, LTTng syscall tracing or eBPF `raw_syscalls` tracepoints produce. It supports using kernel-level traces as ground truth with fewer preprocessing choices.
- The HDFS order noise (events logged at the same time land in random order, p. 4) is a warning for any trace or log analysis that treats order as signal. Kernel traces with per-CPU buffers have a similar issue when merged across CPUs with close timestamps.
- The event timing detector (min and max inter-arrival time per event pair, p. 9) is a very simple latency-anomaly baseline. Any LLM-agent result on performance regressions from traces should be compared with such a rule.
- OpenStack shows that an injected performance fault (a timeout) can leave no visible timing change in the logs: 5 of 198 sequences (p. 6). For fault-injection experiments on our side, check that the fault is visible in the trace before using the label.
- Nothing in the paper is about metrics, distributed traces or LLMs.

## To verify

- Venue, year, volume, issue, article number, pages and DOI. The text file has none of them. Search hint says Proc. ACM Softw. Eng. (FSE 2024), DOI 10.1145/3660768, arXiv 2309.02854. Confirm on the ACM page before citing, then fill the BibTeX (likely `@article`, journal Proc. ACM Softw. Eng.).
- Whether the ACM version differs from this preprint (page numbers will differ; check for an added threats-to-validity section, changed numbers in Table II, or explicit numbered RQs). All page numbers above are from the 14-page preprint.
- Table II: which cells are bold (highest mean per dataset). Bold is lost in the text. From the values, the highest means are 98.8 (HDFS LogDeep, Event + Length + ECVC), 97.1 (HDFS Xu, Event + Length + ECVC idf), 98.8 (BGL, Event), 95.2 (Thunderbird, Edit), 91.5 (Hadoop, many), 34.3 (ADFA, Edit).
- Table II: column placement of the copied published numbers (Le, Guo, Yang, Chen, Meng, Catillo, Sudqi Khater). Read from text spacing. Check against the PDF, especially which HDFS column each value sits in and the "96.64" for Guo et al. on Thunderbird.
- Table I: Hadoop "Number of parsed events" has a total (393,433) but no relative value in the extraction. One Thunderbird cell reads "73,6%" (comma), which looks like a typo in the source.
- Figures 2, 3, 5 to 14: plots are not recoverable from text. Any number from them (entropy values, Lempel-Ziv values, boxplot spreads, exact event-level F1 in Fig. 14, the exact "more than half" share for HDFS in Fig. 12) must be read from the PDF.
- Whether Sudqi Khater et al. (ADFA 94.9) is a supervised method. The paper lists it under semi-supervised benchmarks (p. 9). I am not sure.
- My own calculations (not from the paper): 13 HDFS event types never seen in normal data; top five short anomalous HDFS sequences sum to 6,175 (about 37%); "flag everything" F1 of 5.7, 62.7, 84.9, 91.5, 22.5. Recompute from the PDF's Table I or from the authors' scripts before using them in our paper.
