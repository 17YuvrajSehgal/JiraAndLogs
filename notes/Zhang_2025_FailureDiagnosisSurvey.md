# Failure Diagnosis in Microservice Systems: A Comprehensive Survey and Analysis (Zhang et al.)

## Citation

- **APA:** Zhang, S., Xia, S., Fan, W., Shi, B., Xiong, X., Zhong, Z., Ma, M., Sun, Y., & Pei, D. (year to verify). Failure diagnosis in microservice systems: A comprehensive survey and analysis. {venue, volume, issue, pages, DOI: to verify, see "To verify"}
- **In-text:** (Zhang et al., 2025) <!-- year is from the search hint, not from the file -->
- **PDF:** `referenced-research-papers/Zhang_2025_FailureDiagnosisSurvey.pdf`
- **Version:** Preprint. Every page footer says "Manuscript submitted to ACM" (p. 1-52). The file shows no venue, volume, DOI or arXiv id. Page numbers here are the preprint's 1-52 and will differ from the journal version.
- **Cite key:** zhang2025failurediagnosis

```bibtex
@article{zhang2025failurediagnosis,
  author  = {Zhang, Shenglin and Xia, Sibo and Fan, Wenzhao and Shi, Binpeng and Xiong, Xiao and Zhong, Zhenyu and Ma, Minghua and Sun, Yongqian and Pei, Dan},
  title   = {Failure Diagnosis in Microservice Systems: A Comprehensive Survey and Analysis},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Author order and names are from p. 1 (corresponding author: Yongqian Sun). Journal, year, volume, DOI are left empty on purpose. The search hint says: ACM TOSEM 2025, DOI 10.1145/3715005, arXiv 2407.01710. None of this is printed in the file.

## Why it matters for our paper (2-4 lines)

It is the broadest recent survey of telemetry-based failure diagnosis (98 papers). We can use it in the intro and related work to place incident-memory retrieval inside the field's taxonomy, and to support two statements: (1) only a small share of methods use a store of past failures (11 of 98 by the survey's own citation list, p. 37), and (2) open code is rare (21.43%, p. 42) and public data is limited to a short list (Table 7, p. 41). It does NOT give a count of private vs public data or of real vs injected faults, so for that claim we need another source or our own count.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Review (systematic literature survey, qualitative analysis) |
| Data source | 12 conferences + 5 journals searched by hand, plus 5 digital libraries by keyword (p. 5) |
| Scope (country, system, domain) | Failure diagnosis (root cause localization + failure classification) in microservice / cloud systems, using logs, metrics, traces, events, topology |
| Period | Search covers "2003 to the present" (p. 1, p. 5). Papers in Tables 3-6 are dated 2009-2024 |
| Sample size (N, unit) | 98 primary papers (p. 1, p. 6). Funnel: 2,548 -> 2,270 -> 400 -> 91 -> 98 (p. 5-6) |
| Main method | Kitchenham-style systematic review [14]; taxonomy by data modality; qualitative discussion on six dimensions |
| Evaluation (metric, baseline) | None. No quantitative re-evaluation or meta-analysis. It only lists metrics used by others (Section 6.2) |
| Main finding (one line, with number) | 98 papers sorted into logs (17), metrics (47), traces (20), multimodal (14) by my row count of Tables 3-6; only 21.43% have a public toolkit (p. 42) |

## Section-by-section notes

Note on quotes: the text extraction dropped many spaces between words. Quotes below have spaces put back; wording is unchanged.

### Abstract (p. 1)

- Reviews "98 scientific papers from 2003 to the present".
- Covers concepts, system architecture, problem statement, a qualitative analysis, and compiles public datasets, toolkits and evaluation metrics.

### 1. Introduction (p. 1-4)

- Motivation: outage cost. A 24-hour outage of AWS us-east-1 "can lead to a direct revenue loss of $3.4 billion", 48 hours "$7.8 billion" (p. 1-2, from a Parametrix report in footnote 1). This is an insurer estimate, not a measured loss.
- Four gaps in earlier surveys (p. 3): (1) root cause localization (RCL) and failure classification (FC) not separated clearly; (2) little on multimodal data; (3) no qualitative analysis from a practice view; (4) no consolidation of public datasets, toolkits, metrics.
- Table 1 (p. 3) compares eight earlier surveys (Oliner 2012, Wong 2016, Gao 2015, Sole 2017, He 2021, Li 2022, Notaro 2021, Soldani 2022) on objective, data, analysis dimensions and resources. The check marks are garbled in the extraction (see To verify).
- Fig. 1 (p. 2) gives counts over the 98 papers. As extracted: service-level 19, instance-level 38, component-level 44; logs 31, metrics 63, traces 31, events 6, topology 28; root cause localization 87, failure classification 19. A paper can be in several groups, so they do not sum to 98. RCL 87 + FC 19 = 106, so about 8 papers do both.
- Three contributions (p. 3-4): the survey + architecture + problem statement; the taxonomy with four tables; datasets, toolkits and metrics. Claims "none of the existing studies have offered such extensive evaluation support" (p. 4).

### 2. Methodology (p. 4-7)

Research questions (p. 4-5):
- RQ1: granularity of diagnosis and how to state the problem.
- RQ2: characteristics and methods of each technique; taxonomy; qualitative analysis.
- RQ3: public datasets and toolkits; evaluation metrics.

2.1 Study identification and selection (p. 5-6):
- Follows Kitchenham and Brereton [14].
- Manual search of 12 conferences (ASE, ICSE, ISSTA, FSE/ESEC, AAAI, ICML, IJCAI, CCS, NDSS, SIGKDD, ICDE, VLDB) and 5 journals (TOSEM, TSE, TDSC, TIFS, TKDE). This gave 73 relevant papers "published in the past decade" (p. 5).
- Keyword search in 5 repositories (IEEE Xplore, ACM DL, ScienceDirect, Web of Science, Scopus) gave 2,548 papers "spanning from 2003 to the present" (p. 5). Keywords are only in an online Google Doc (footnote 5).
- Exclusion criteria 1-2 (not English, not innovative): 2,270 left. Criteria 3-4 on title, authors, abstract: 400 papers in failure diagnosis (p. 5).
- Quality assessment: six criteria, each scored 0-3. Kept papers "with total scores exceeding 14 (80% of the maximum possible score)": 91 papers (p. 6).
- Forward and backward snowballing, then the same criteria again: final 98 (p. 6).
- Fig. 3 (p. 5) is a histogram of papers per year and topic. Its content is not in the text. The text only says the number "has steadily increased" (p. 6).

2.2 System architecture (p. 6-7): a generic picture. Nodes host containers, grouped in pods, behind services. Five data types are collected. Logs, metrics, traces are the "three foundational pillars of observability" (p. 6). Events and topology are "supplementary" and not enough alone (p. 6).

### 3. Terminologies (p. 7-11)

3.1 Multimodal data (p. 7-8): definitions of log, metric, trace, event, topology. Events are structured text records of significant situations (id, type, timestamp, source, description). Event papers: [23-28]. Topology papers: [1, 16, 19, 24, 29-44] (p. 8).

3.2 Problem statement (p. 8-9): two tasks.
- RCL is "a ranking problem": the root cause service, instance or component should rank above the others (p. 8).
- FC is "a classification problem": pick the failure type "from a predefined set of failure types" (p. 9).
- Meaning for us: the survey's problem statement has no place for "retrieve a similar past incident". Retrieval appears only as a technique inside RCL/FC.

3.3 Granularity (p. 9-11):
- Service-level [17, 22, 30, 34, 36, 45-58], instance-level [19-21, 24, 28, 29, 31-33, 35, 37-41, 50, 53, 59-77], component-level [1, 22, 23, 25-28, 34, 38, 40-44, 50, 53, 54, 65, 73, 78-96] (p. 9).
- Failure types (p. 9-11, Table 2 p. 10): hardware (resource scheduler failures, intensive workload, resource exhaustion), software (system bottleneck, poorly written query, poor physical design, code bugs, external operations), network (network exception, transmission stress). Table 2 gives examples and a mitigation per type.

### 4. Failure diagnosis (p. 11-36)

Split by data used. Row counts below are my own counts of the table rows; they sum to 98.

4.1 Logs (p. 11-15, Table 3 p. 14, 17 techniques):
- Statistics or rules: retrieval (LOGAN, LogDC, GLOBECOM'18), correlation analysis (LADRA), spectrum (SBLD).
- Machine learning: clustering (LogCluster, Log3C, Onion), classification (LogFaultFlagger), correlation (DISTALYZER, FDiagV3), graph (ICWS'17, HALO).
- Deep learning: Cloud'19, SwissLog, LogKG, LogM.
- Retrieval methods "build databases associating logs with failures and diagnose issues by retrieving from these databases" (p. 12). LogCluster compares failure sequences to cluster representatives by cosine similarity, "suggesting mitigation actions based on historical data", but "requires manual labeling of representative sequences" (p. 12). LogFaultFlagger uses K nearest neighbours: a log line is flagged if a neighbour "has triggered a bug report" (p. 13). LogM builds "a knowledge base of root causes and abnormal events" for Hadoop and matches by cosine similarity or a siamese LSTM (p. 14).
- Summary (p. 14-15): log RCL is mostly component-level (log lines, events); few are instance-level.

4.2 Metrics (p. 15-25, Table 4 p. 24, 47 techniques): direct analysis (9), walk-based (16), search-based (5), feature-based (8), other (9).
- Most causal-graph methods use the PC algorithm; random walk is "the most common technique" (p. 24).
- History-based ones: CloudPD compares "failure signatures with the existing ones in the database" (p. 17). Fingerprint matches crisis fingerprints by Euclidean distance (p. 21). iSQUAD clusters, lets operators label clusters, then matches online (p. 21). JSS'20 compares anomalous subgraphs with earlier graph patterns (p. 23). DejaVu targets recurring failures (Table 8, p. 42).
- Human feedback: MS-Rank, IPCCC'16, HRLHF, DBSherlock (p. 17-20).

4.3 Traces (p. 25-31, Table 5 p. 31, 20 techniques): feature extraction (7), anomaly detection (4), root cause analysis (9: similarity matching, spectrum, walk, causal analysis).
- FPDB stores processing flows and failure information in "a failure profile database" and returns KNN matches as "clues for manually inspecting the root cause" (p. 28). "These similarity-based matching methods [25, 74] require a pre-built failure database" and FPDB "also designs a failure injection tool" to cover more failures (p. 28).
- ModelCoder "requires a standard storage that covers as many failure types as possible, and for new failures that have never been encountered before, it may produce incorrect diagnostic results" (p. 26). This is the survey's clearest statement of when failure memory hurts.
- Sleuth: a pre-trained model "can be transferred to different microservice applications without any retraining or with few-shot fine-tuning" (p. 30).

4.4 Multimodal (p. 32-36, Table 6 p. 35, 14 techniques): result fusion (ICWS'20, PDiagnose), model fusion (Groot, TrinityRCL, MicroCBR, UniDiag), feature fusion (CloudRCA, Eadro, Medicine, MULAN, DiagFusion, Nezha, DeepHunt, ART).
- Definition: must use "at least two of these three types of data" (logs, metrics, traces) (p. 32).
- MicroCBR: case-based reasoning. Embeds an "existing knowledge base" in a fault knowledge graph, turns online anomalies into "fault fingerprints", uses "hierarchical case-based reasoning with historical data" and produces failure reports that also "update the knowledge base" (p. 33). Closest to our incident-memory idea among the 98.
- DiagFusion "uses historical failures to train an event extraction model" (p. 34).
- Result fusion techniques "do not possess clear advantages over single-modal" ones (p. 36).

### 5. Discussion (p. 36-40)

5.1 Trends (p. 36): from simple correlation and visualization to ML/DL, and from single-modal to multimodal (result -> model -> feature fusion).

5.2 Granularity and explainability (p. 37):
- "some techniques rely on a core component of interpretability, which is the historical failure repository [25, 59, 74, 76, 78, 79, 81, 92, 104, 107, 108]" (p. 37). That is 11 references, so 11 of 98.
- "By comparing the similarity between system failures, relevant historical failures along with their corresponding root causes and mitigation steps can be obtained. Referencing historical root cases often leads to more trustworthy diagnostic results." (p. 37). No evidence or study is cited for "more trustworthy".

5.3 Characteristics and portability (p. 37-38): logs and traces give context but are large and varied; metrics are cheap and real-time but lack context. "Logical graph" designs [16, 39, 50, 71, 130] port more easily (p. 38).

5.4 Accuracy and costs (p. 38-39):
- False positive / false negative trade-off, stated without numbers (p. 38).
- Human-in-the-loop training: [36, 37, 42, 92, 94, 98] (p. 38).
- "Unknown failure diagnosis is another important issue. For unknown failures, existing models may not be able to make accurate judgments or provide reliable results because they are trained and learned based on known failure cases." (p. 38).
- Labeling cost for supervised methods is "an unavoidable and important consideration" (p. 39). Suggests "using large language models to obtain feedback is also a good option" (p. 39), with no evidence.

5.5 Best current practices and future directions (p. 39-40):
- Best practices named: DejaVu and Nezha for interpretability; logic-graph methods for portability; epsilon-diagnosis for accuracy vs cost (p. 39).
- Future directions (p. 39-40): (1) interpretability and user-friendliness for non-experts; (2) robustness to "unstable data quality, noise, or missing data", and coarse data granularity; (3) better use of human feedback.
- LLMs: "State-of-the-art LLMs have proven effective in addressing failure diagnosis problems [149-151]" (p. 40). But "LLMs alone struggle to provide topological explanations for real-time monitoring data" (p. 40). Proposes combining knowledge graphs with LLMs. The three LLM incident papers [149-151] (Ahmed et al. 2023, Chen et al. 2024, Zhang et al. 2024) are NOT among the 98 and are not analyzed.

### 6. Datasets and metrics (p. 40-44)

6.1 Datasets and toolkits (p. 40-42):
- "the academic community often lacks access to real-world data ... This poses challenges for empirical studies in microservice system failure diagnosis, as they often lack high-quality datasets and appropriate toolkits" (p. 40).
- Calls for industry to "provide production-level multimodal data", for academia to annotate, and for "unified evaluation criteria" (p. 40).
- AIOps Challenge datasets, used by [21, 55, 57, 58, 73, 74, 76, 147, 148] (9 papers), described as collected "from production environments such as large wireless service providers, commercial banks, and e-commerce systems" (p. 40).
- GAIA, used by [19, 138, 145]: from the MicroSS "microservice simulation system"; it "simulates failures that may occur in real systems and provides records of all failure injections"; "over 6,500 metrics spanning two weeks, 7 million log entries, and detailed traces" (p. 40).
- TrainTicket: papers [51, 92, 96] "mimic application failures using failure injection tools" (p. 41). TrainTicket has "24 microservices" (p. 42).
- Non-microservice data: Loghub ("over 77 GB"), SWaT, WADI, SMAP, MSL; used by [32, 33] among the surveyed papers (p. 41).
- Testbeds and which surveyed papers use them (p. 41-42): OpenStack [59, 78, 81]; Hadoop [60, 88, 104, 108, 153]; Spark [80, 84]; RUBBoS [88]; IBM Cloud Testbed [46, 47, 61, 78, 88]; Hipster-shop [20, 21, 93]; Sock Shop [17, 35, 69]; TrainTicket [22, 51, 92, 96, 100, 105, 136].
- Toolkits: "Up until now, there was a scarcity of research on publicly available toolkits, accounting for only 21.43% of the total. This hindered the reproducibility and improvement of subsequent research work." (p. 42). Table 8 lists 21 toolkits; 21/98 = 21.43%.
- "Eadro [51] and Nezha [96] have open-sourced both their toolkits and the datasets used" (p. 42).

6.2 Evaluation metrics (p. 42-44):
- RCL: Accuracy@k (A@k), Avg@K, Precision@K (PR@K), MAP@K, MRR, ranking percentile (RP), exam score (ES = average number of wrong candidates an operator must discard before reaching the true root cause) (p. 42-43).
- "In practice, operators usually examine the top-5 results." (p. 43). No source is cited for this.
- FC: precision, recall, F1 with micro, macro and weighted averaging (p. 43-44). Clustering-based methods also use clustering accuracy (AC) and NMI (p. 44).
- The formulas are garbled in the extraction. The survey does not count how many papers use each metric.

### 7. Related work (p. 44-45)

- Earlier surveys focus on one task or one modality. Notaro et al. [12] and Soldani and Brogi [9] are the closest.
- Empirical studies named: Zhou et al. [102] (industrial survey + TrainTicket), Arya et al. [170] (Granger causal methods on TrainTicket), Garg et al. [171] (11 deep models on 7 multivariate time-series datasets) (p. 45). These "complement our qualitative comparison" with quantitative results but "lack comparisons of failure diagnosis techniques based on multimodal data" (p. 45).

### 8. Conclusions (p. 45)

- "While surveyed papers often measure diagnostic accuracy and compare solutions, we recognize that other factors like training data scale, efficiency, storage, and invocation overhead are also crucial." (p. 45).
- Funding: Advanced Research Project of China, NSFC (p. 45).

### References (p. 46-52)

171 references. No appendix in the file. Search keywords, inclusion/exclusion criteria and quality criteria are only in an external Google Doc (footnote 5, p. 5).

## Tables and figures explained

- **Fig. 1 (p. 2).** Architecture picture with paper counts on it. Values as extracted: 19 / 38 / 44 papers for service / instance / component level; 31 / 63 / 31 / 6 / 28 for log / metric / trace / event / topology; 87 RCL, 19 FC. Meaning: metrics are used by about two thirds of the papers (63/98); events, the modality closest to incident text, by only 6/98. RCL dominates (87/98). The figure layout is scrambled in the text, so the label-to-number mapping needs a check against the PDF. My count of the citation lists on p. 9 gives 19 / 36 / 38, which does not match 38 and 44.
- **Table 1 (p. 3).** Earlier surveys vs this one. Only the row labels are reliable in the extraction.
- **Table 2 (p. 10).** Ten failure types with examples and mitigation. Useful as a fault taxonomy for labeling our injected faults. It is built from literature, not from incident data, and gives no frequencies.
- **Table 3 (p. 14), logs, 17 rows.** Columns: category, technique, year, data, principle (R/ML/DL), supervision, core method, target. Two cells are garbled (LogCluster / Log3C core method). Most targets are C (component, meaning log lines or events); 3 do failure type (LogCluster, Cloud'19, LogKG).
- **Table 4 (p. 24), metrics, 47 rows.** Almost half of all surveyed papers. Most are unsupervised; I count 9 rows marked Sup (CETS, HRLHF, IPCCC'16, ISSRE'16, PatternMatcher, Arvalus, DejaVu, FacGraph, Grano). Meaning: the field mostly avoids labeled history, which is the opposite of what an incident-memory system needs.
- **Table 5 (p. 31), traces, 20 rows.**
- **Table 6 (p. 35), multimodal, 14 rows.** 9 of 14 are dated 2023-2024, so multimodal work is recent.
- **Table 7 (p. 41), public datasets, 10 rows.** Columns are only Name, Data, Details. There are no columns for size, number of faults, fault types, real vs injected, or label quality.

| Dataset | Modalities | What the survey says (p. 40-41) | Surveyed papers using it (Table 9, p. 43) |
| --- | --- | --- | --- |
| AIOps Challenge 2020 | M, T | China Mobile Zhejiang, "real-world production microservice system" | [21, 55, 58, 73, 74, 76] = 6 |
| AIOps Challenge 2021 | L, M, T, TP | Tsinghua, "two large commercial banking systems" | [73, 147, 148] = 3 |
| AIOps Challenge 2022 | L, M, T, TP | Tsinghua, from Hipster Shop | [57, 147, 148] = 3 |
| GAIA | L, M, T, E, TP | MicroSS simulation system (Cloud Wisdom); injected failures recorded | [19, 138, 145] = 3 |
| TrainTicket-DejaVu | M, TP | TrainTicket testbed | [92] |
| TrainTicket-Eadro | L, M, T | TrainTicket testbed | [51] |
| TrainTicket-Nezha | L, M, T | TrainTicket testbed | [96] |
| Loghub | L | Many systems, over 77 GB, not microservice-specific | none listed |
| SWaT, WADI | M | Water treatment / distribution testbeds | [32, 33] |
| SMAP, MSL | M | Spacecraft telemetry | none listed |

  Meaning: by my count, the union of surveyed papers that Table 9 links to any listed public dataset is 17 distinct papers of 98 (9 AIOps Challenge + 3 GAIA + 3 TrainTicket + 2 SWaT/WADI). This is my derivation, not a number the survey states, and it is a lower bound on public-data use because other papers may use public data not listed. The survey does not say whether the AIOps Challenge faults are real or injected. None of the ten datasets contains incident tickets or reports.
- **Table 8 (p. 42), toolkits, 21 rows.** 5 log, 6 metric, 2 trace, 8 multimodal. So 8 of the 14 multimodal papers (57%) have public code, against 13 of the 84 single-modal papers (15%). (Derived from row counts.) Meaning: code release is a recent habit; older baselines are mostly not runnable.
- **Table 9 (p. 43).** Links for datasets and toolkits and which papers used each. The LogKG link is an anonymous 4open.science URL, which may be dead.
- **Fig. 2 (p. 4)** paper outline. **Fig. 3 (p. 5)** per-year histogram, content not recoverable. **Fig. 4-7** are category trees for each modality (p. 11, 15, 25, 32).

## Key findings to cite (with page numbers)

- The survey reviews 98 papers on failure diagnosis in microservice systems, searched from 2003 on (p. 1, p. 5-6).
- Selection funnel: 2,548 keyword hits -> 2,270 -> 400 -> 91 after quality scoring -> 98 after snowballing (p. 5-6). Venues searched by hand: 12 conferences and 5 journals, giving 73 papers (p. 5).
- 87 papers do root cause localization and 19 do failure classification (Fig. 1, p. 2; to verify against the PDF figure).
- Only 6 papers use events, against 63 using metrics (Fig. 1, p. 2; event papers [23-28], p. 8).
- A "historical failure repository" is a core component in 11 cited techniques [25, 59, 74, 76, 78, 79, 81, 92, 104, 107, 108] (p. 37). 11 of 98 = 11%.
- Similarity-matching methods "require a pre-built failure database" (p. 28), and can "produce incorrect diagnostic results" for failures never seen before (p. 26).
- Public toolkits exist for "only 21.43% of the total" (p. 42); so about 77 of 98 have no public toolkit (derived).
- Academia "often lacks access to real-world data" (p. 40).
- The survey lists 10 public dataset entries (Table 7, p. 41). GAIA and the three TrainTicket datasets come from simulated or injected failures (p. 40-41).
- Operators "usually examine the top-5 results" (p. 43).
- **Not given by the survey:** a count of papers using private vs public data; a count of real vs injected faults; a count per evaluation metric; a count of methods using incident reports or tickets; how history-based methods were evaluated.

## Quotable sentences

> "Up until now, there was a scarcity of research on publicly available toolkits, accounting for only 21.43% of the total. This hindered the reproducibility and improvement of subsequent research work." (p. 42)

> "the academic community often lacks access to real-world data and market-driven factors, resulting in incomplete or unobtainable content and a lack of practical applications in industry." (p. 40)

> "some techniques rely on a core component of interpretability, which is the historical failure repository [25, 59, 74, 76, 78, 79, 81, 92, 104, 107, 108]." (p. 37)

> "Referencing historical root cases often leads to more trustworthy diagnostic results." (p. 37)

> "These similarity-based matching methods [25, 74] require a pre-built failure database." (p. 28)

> "For unknown failures, existing models may not be able to make accurate judgments or provide reliable results because they are trained and learned based on known failure cases." (p. 38)

> "While surveyed papers often measure diagnostic accuracy and compare solutions, we recognize that other factors like training data scale, efficiency, storage, and invocation overhead are also crucial." (p. 45)

> "In practice, operators usually examine the top-5 results." (p. 43)

## Methodology weaknesses and things glossed over

- No quantitative analysis of evaluation practice. The survey lists datasets and metrics but never counts how many papers use private data, injected faults, or each metric. For a paper that claims to support evaluation, this is the main gap, and it is the gap our framing (b) would fill.
- Search keywords, inclusion/exclusion criteria and the six quality criteria are only in an external Google Doc (p. 5). The review cannot be repeated from the paper alone.
- The quality threshold is inconsistent. Six criteria scored 0-3 give a maximum of 18. A score "exceeding 14" is not "80%" (14/18 = 78%, 15/18 = 83%) (p. 6).
- No report of who screened, how many raters, or agreement between raters. No threats-to-validity section.
- The funnel is unclear. It does not say how the 73 hand-picked papers relate to the 2,548 keyword hits, or how many papers snowballing added versus removed (91 -> 98).
- "2003 to the present" is loose. Table rows are dated 2009-2024. Pinpoint [99] is dated 2002 in the reference list and is discussed in the text (p. 25) but is not in any table.
- Counts do not match each other. Fig. 1 says 38 instance-level and 44 component-level papers; the citation lists on p. 9 give 36 and 38 by my count.
- Internal citation errors: Onion is [83] in the text (p. 12) but [84] in Table 3; IPCCC'16 is [25] in the text (p. 19-20) but [28] in Table 4; ISSRE'16 is described as a random forest (p. 20) but later listed under "CNN [101]" (p. 24). The sentence on Li et al. [13] in Related Work contradicts itself (p. 44).
- Possible selection bias: many surveyed papers and three of the public toolkits come from the authors' own groups (Nankai, Tsinghua NetMan). Not discussed.
- LLM-based diagnosis is outside the 98. Only three LLM papers are cited, in one paragraph of future work (p. 40), with the strong claim that they "have proven effective".
- Claims without evidence: history lookups give "more trustworthy" results (p. 37); operators look at top-5 (p. 43).
- The dataset table has no properties (size, fault count, fault types, label source). It mixes production-derived data, simulators and non-microservice data without marking which is which. The AIOps Challenge data is called production data in the text (p. 40), while the 2022 edition is from the Hipster Shop demo (Table 7, p. 41); fault origin is not stated.
- Cost is discussed only in words. No numbers on run time, data volume or labeling effort.

## Open questions the paper leaves

- What share of failure-diagnosis papers evaluate only on private data or only on injected faults? — Not answered. We could answer it with a coded table over these 98 papers plus newer ones (framing b).
- When does a store of past failures help and when does it hurt? The survey says it helps trust (p. 37) and fails on new failures (p. 26, p. 38), but shows no measurement. — This is our framing (a).
- How were the 11 history-repository methods evaluated, and on what data? — Not covered. We would need to read those 11 papers.
- Do methods that use incident tickets or reports as input exist in this literature? — The survey has no such category; "events" (6 papers) is the nearest. Our Jira-based retrieval sits outside its taxonomy.
- Are results comparable across papers given different datasets and metrics? — Raised as a need for "unified evaluation criteria" (p. 40) but not studied.
- How do LLM-based methods fit the taxonomy? — Left as future work.

## How we can use it

- **Related-work sentence (draft):** "A recent survey of 98 failure-diagnosis papers groups methods by telemetry type (logs, metrics, traces, multimodal) and reports that only 21.43% release a toolkit (Zhang et al., 2025). In its own analysis, a repository of historical failures is a core component in only 11 of the 98 techniques, and these are known to fail on failures not seen before."
- **Second draft sentence:** "The survey lists ten public datasets, most built from simulated or injected failures, and none contains incident tickets; it gives no count of how many papers evaluate on private data (Zhang et al., 2025)."
- **Method to borrow:** the selection funnel (keyword search -> criteria -> quality score -> snowballing) as a template if we do a measurement study, but with the criteria printed in the paper and with two raters. Also the fault-type taxonomy in Table 2 to label our injected faults.
- **Compare with our results:** no numbers to compare. The top-5 remark (p. 43) supports reporting Hit@5. The metric list (A@k, MRR, exam score) is the standard set for a downstream RCA evaluation.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: shows incident-memory retrieval is a small corner (11/98) with no study of when it helps; supports framing (a). The missing counts on evaluation practice support framing (b).
  - R1.3, R2.8: supports "injected-fault benchmarks are the norm for public data" (GAIA, TrainTicket datasets, p. 40-41) and "academia lacks real data" (p. 40). It does not give an N-of-M for private or injected data.
  - R1.5: names the incident-level and history-based systems we should position against: MicroCBR [16], FPDB [25], ModelCoder [74], LogCluster [104], LogM [108], LogKG [107], DejaVu [92], iSQUAD [98], Fingerprint [103], and the LLM incident papers [149-151].
  - R3.13: the 21.43% figure motivates releasing code and data.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The taxonomy by telemetry type (logs, metrics, traces, multimodal fusion) is a ready map for placing any logs/metrics/traces analysis agent.
- Many failure types in Table 2 are performance problems (CPU and I/O saturation, lock contention, memory leak, network delay) (p. 10). These are exactly what kernel tracing can see directly, yet no surveyed method uses kernel-level data. The survey's "multimodal" means application logs, metrics and distributed traces only (p. 32). Kernel traces as an extra modality is an open gap.
- LLMs appear only as future work (p. 40), with the remark that LLMs alone struggle to explain real-time monitoring data in terms of topology. LLM agents over telemetry are not covered.
- The call for robustness to noisy, missing and coarse data (p. 39) applies to trace-based agents too.

## To verify

- Venue, year, volume, issue, pages, DOI: not in the file. Hint to check: ACM TOSEM 2025, DOI 10.1145/3715005, arXiv 2407.01710.
- Fig. 1 counts (19 / 38 / 44; 31 / 63 / 31 / 6 / 28; 87 / 19): the figure text is scrambled; check the label-to-number mapping in the PDF. Also check the mismatch with the p. 9 citation lists (my count: 19 / 36 / 38).
- Table 1 check marks: unreadable in the extraction.
- Fig. 3 (papers per year per topic): content not recoverable from text.
- Table 3: core-method cells for LogCluster and Log3C are garbled.
- Section 6.2 formulas: garbled; metric names are readable, definitions should be taken from the PDF.
- Row counts of Tables 3-6 (17 + 47 + 20 + 14 = 98) and Table 8 (21) are my counts; they match 98 and 21.43%, but confirm in the PDF before citing the per-modality split.
- "17 of 98 papers use a listed public dataset" and "77 of 98 have no toolkit" and "8 of 14 multimodal papers have code" are my derivations from Tables 8-9, not statements in the survey.
- "11 of 98 use a historical failure repository": 11 is the length of the citation list on p. 37; check that all 11 are among the 98 (they all appear in Tables 3-5).
- Whether AIOps Challenge faults are injected or real: the survey does not say; check the dataset pages.
- The journal version may differ from this preprint (paper count, tables, page numbers). Check before quoting page numbers.
- Content of the online appendix (keywords, inclusion/exclusion and quality criteria): https://docs.google.com/document/d/1O1Mrb-XdVQQXiPX4PSi0l08a0e_KbLPY88_IdpqUo3I/ (p. 5), not read.
