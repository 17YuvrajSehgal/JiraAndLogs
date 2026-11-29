# ESRO: Experience Assisted Service Reliability against Outages

## Citation

- **APA:** Chakraborty, S., Agarwal, S., Garg, S., Sethia, A., Pandey, U. N., Aggarwal, V., & Saini, S. (2023). ESRO: Experience assisted service reliability against outages. *{venue to verify, search metadata says ASE 2023}*, {pages to verify}. {DOI to verify, search metadata says https://doi.org/10.1109/ase56229.2023.00131}
- **In-text:** (Chakraborty et al., 2023)
- **PDF:** `referenced-research-papers/Chakraborty_2023_ESRO.pdf`
- **Version:** preprint (arXiv version, search metadata says arXiv 2309.07230). 13 pages. Page numbers in these notes are pages of this arXiv file, not of the published proceedings. The venue name, DOI and arXiv id do not appear in the extracted text. They come from the search metadata only.
- **Cite key:** chakraborty2023esro

```bibtex
@inproceedings{chakraborty2023esro,
  author    = {Chakraborty, Sarthak and Agarwal, Shubham and Garg, Shaddy and Sethia, Abhimanyu and Pandey, Udit Narayan and Aggarwal, Videh and Saini, Shiv},
  title     = {ESRO: Experience Assisted Service Reliability against Outages},
  booktitle = {},
  year      = {2023},
  pages     = {},
  doi       = {}
}
```

Fields left empty on purpose: `booktitle`, `pages`, `doi`. See "To verify". Author names and order are from p. 1 of the file.

## Why it matters for our paper (2–4 lines)

ESRO is a 2023 incident-level system that already does what our paper does at a high level: it links live telemetry (alerts) to a memory of past outage reports and retrieves similar past outages to suggest root cause and remediation. It is a direct prior work for the related-work section and for R1.5. It also shows the gap we can fill: the paper never tests a "no memory" condition, never checks time order of the memory, and never reports a case where a past outage misleads. Its evaluation (ROUGE, best of top-5, leave-one-out) is a good example for a measurement-validity framing.

## At a glance

| Item | Detail |
| --- | --- |
| Type | method (with empirical evaluation on one company's data) |
| Data source | Private. Alerts and outage reports from "a large SaaS company" (p. 8). "Data is proprietary and cannot be shared" (p. 7, footnote 3). Code is public: https://github.com/sarthak-chakraborty/ESRO (p. 7) |
| Scope (country, system, domain) | One production service with "over 40 microservices deployed via Kubernetes" (p. 8). Authors are from Adobe Research, UIUC, IIT Kanpur (p. 1) |
| Period | October 2020 to June 2022, "almost two years" (p. 8) |
| Sample size (N, unit) | 182 outage reports; about 44,000 alerts from 13 monitors; about 940 unique alerts, 330 after filtering; about 85 unique symptoms and 95 unique root causes (p. 8). Evaluation on 50 randomly chosen outages (p. 8) |
| Main method | Causal graph over alerts (PC algorithm) + knowledge graph over outage reports (BART summaries, BERT embeddings, clustering), merged by time overlap into a "CK graph". Random Forest predicts the outage cluster from fired alerts. Retrieval inside top-3 clusters by cosine similarity |
| Evaluation (metric, baseline) | ROUGE-1 and ROUGE-L between summarized predicted text and summarized ground truth, maximum over top-5 results, leave-one-out. Baselines: Incident Search (RoBERTa + FAISS) and GCN, both from Saha & Hoi [19], re-implemented by the authors (p. 8) |
| Main finding (one line, with number) | Root cause ROUGE-1 0.242 for ESRO vs 0.207 (Incident Search) and 0.176 (GCN); reported as 27.2% average gain (p. 10, Table II) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: SREs use alerts, error logs and past experience to find root causes. Past experience is written as text in outage reports. Using these reports in a systematic way is slow.
- ESRO builds a causal graph from alerts and a knowledge graph from outage reports, and merges them "in a novel way" into one graph at training time (p. 1).
- At inference it uses only the alerts fired during the outage to search the graph and rank likely root causes and remediations.
- It also weights each alert by how well it predicts an "outage group".
- Claim: evaluated on outages of a large SaaS enterprise over about 2 years, "an average improvement of 27% in rouge scores" over baselines (p. 1).
- Note: the 27% is a relative gain averaged over two baselines, not an absolute gain. See Table II notes.

### I. Introduction (pp. 1-2)

- Motivation with outage costs: 37 minutes of YouTube downtime estimated at US$1.7 million in ad revenue; one hour of Amazon downtime could cost US$100 million on big shopping days (p. 1).
- The outage workflow has five steps: detect, triage, find root cause, resolve, write the report (p. 1).
- Argument against alerts alone: too many alerts, redundant and low-severity alerts, and some alerts fire only on affected services, not on the root cause service (p. 2).
- Argument against metrics: the authors "argue that a larger set of data points will be needed since metrics capture normal and less critical system behaviour as well" (p. 2). This is an opinion. No experiment supports it.
- Argument against report-only methods [19], [20]: they compare symptom text of the new outage with past reports, so they "just map a recent incident to a past one, without considering any details regarding the pattern of the incident observed through alerts" (p. 2).
- Key practical point: detailed symptom text "may not be available until some time has elapsed since the fault occurred" (p. 2). Alerts are available in real time. So ESRO queries with alerts, not with symptom text.
- The link between the two graphs is made "through a temporal overlap of the outages with the alerts" (p. 2).
- Claims in the intro: "at least 16% improvement in accuracy in recommending potential root causes" (p. 2). In the contribution list: "16% improvement in predicting root causes and 38% improvement in predicting mitigation steps" (p. 2).
- The paper gives three different headline numbers for root cause: 27% (abstract), 16% (intro), "more than a 26%" (conclusion, p. 11). They are different readings of the same Table II. See below.
- Extraction oddity on p. 1: the sentence "Several research studies, such as We use 'ancestral alert' instead of 'root cause alert' [15] [15], [18]" looks like footnote text mixed into the body. It may be a text-extraction error or an error in the arXiv file.

### II. Related Work (pp. 2-3)

- Metric-based RCA builds causal graphs over KPI metrics and walks them at inference [16], [21], [23], [26], [27]. Qiu et al. [29] add a knowledge graph of domain knowledge to improve the causal graph (p. 2).
- Alert-based work: AirAlert [14], eWarn [18], Fog of War [15]. Weakness named by the authors: the root cause service may fire no alert, or its alert may fall outside the time window (p. 2).
- Report-based work: Saha and Hoi [19] build a knowledge graph from incident reports and infer root cause. Ahmed et al. [20] use LLMs on outage reports and find reports "very useful in outage diagnosis" (p. 3). Triage work [17], [30], [33]. Liu et al. [34] link alerts with support tickets but with different goals.
- Claimed gap: "none of the above methods use any structured data available during a fault along with outage reports to recommend root cause and mitigation steps" (p. 3). The reports are written after mitigation, so they are not available at inference time. Prior work does not handle this.

### III. Data Description (p. 3)

- Alerts: fired when a monitored metric crosses a fixed threshold. Each alert has a description, trigger condition, severity, affected service and timestamp. Available in real time.
- Outage reports: written by SREs after the outage is resolved. They contain symptoms, impact, root cause, remediation, and start and resolution timestamps.
- Figure 1 shows example alert data and an example report (p. 3). The figure content is not in the extracted text.

### IV. Solution Overview (pp. 3-4)

- Two phases (Figure 2, p. 4): graph construction (training) and inference.
- Causal graph (CG): nodes are alerts, edges are causal relations between alerts.
- Knowledge graph (KG): summarizes the outage reports.
- The merge of CG and KG and its use at inference is called "a key novelty of ESRO" (p. 3).

### V. Graph Construction Phase (pp. 4-6)

**A. Information extraction (p. 4)**

- Alerts are grouped into time windows of t = 15 minutes. This gives a binary table: rows are time windows, columns are unique alerts, cell is 1 if the alert fired in that window.
- Filter 1: drop alert columns that fired fewer than 10 times "in the entire time period of over 1.5 years", but only if the alert never fired during an outage (p. 4).
- Filter 2: "remove 95% of time period rows where no alerts fired when there was an outage" (p. 4). The wording is unclear. The following sentence says this covers cases where the data does not show the relevant alerts. I read it as dropping most empty rows, but I am not sure.
- Reports are parsed into JSON with three fields: symptoms, root cause, remediation. Each field is shortened with a pre-trained BART-large abstractive summarizer [35] (p. 4). Reason given: the original text has too much internal jargon.
- The list of reasons says "two reasons" and then gives three (p. 4). Small editing error.

**B. Causal graph construction (pp. 4-5)**

- The binary alert table goes into the standard PC algorithm [28] with chi-square conditional independence tests, because the data is discrete (p. 4).
- Output is a CPDAG. Some edges are directed, others stay bidirectional when the algorithm cannot decide the direction (p. 5).
- "Ancestral alert" is the alert recorded first because of the fault. The authors say the service that fires the ancestral alert "might not be the root cause service" (p. 5).
- The confidence threshold alpha for the PC algorithm is not reported.

**C. Knowledge graph construction (p. 5)**

- This is how past outage reports are stored. Each report becomes three nodes: symptom, root cause, remediation. Edges: `has-root-cause` and `has-remediation` from the symptom node to the other two.
- Without more work each report is its own separate small component. So the authors cluster similar outages.
- Embedding: tokenize the summary, take pre-trained BERT [37] token embeddings, average them. They do not use Sentence-BERT because the summaries may lack "structural and semantic flow" (p. 5). No experiment supports this choice.
- Clustering: Agglomerative Hierarchical Clustering, done separately for symptoms, root causes and remediations. The number of clusters is the smallest K whose Silhouette score is within 5% of the maximum (p. 5).
- Merge rule (Equation 1, p. 5): two outages are in the same final cluster if they share a symptom cluster OR a root cause cluster OR a remediation cluster.
- The paper does not say if this OR rule is applied transitively (A with B by symptom, B with C by remediation, so A with C). The final count of 53 clusters is lower than each of the three inputs (63, 100, 112; p. 9), which suggests a chained merge. To verify in the code.

**D. Merged graph construction (p. 5)**

- This is how reports are combined with alerts. A report does not name the alerts that fired. So the link is made by time.
- For each outage, take start time and resolution time from the report. Take every alert that fired at least once during the outage or in the hour before the start. Add a `caused-outage` edge from each such alert to the outage's symptom node (p. 5).
- The one-hour lead is justified in a footnote: "empirically we observed that most catastrophic issues happen within 1 hour after the root cause" (p. 5, footnote 2). No data shown.
- The result is the "CK graph" (Figure 3, p. 6).
- Meaning: the link is pure co-occurrence in time. An unrelated alert that fired in the same window also gets an edge. The authors admit this in the next subsection.

**E. Outage cluster predictor (p. 6)**

- Problem stated by the authors: "some alerts may have been fired that were not related to the outage that was occurring at the time" (p. 6). So predicting a single past outage from alerts is noisy.
- Fix: predict the outage cluster instead. A Random Forest (max depth 25, 50 estimators) takes the binary vector of alerts fired during the outage and the hour before, and predicts the cluster label from Section V-C (p. 6).
- The cluster labels are made from the reports' symptom, root cause and remediation text. So the label of an outage depends on its own post-mortem text.

### VI. Inference Phase (pp. 6-7)

Three inference methods. The first two act as internal baselines. Only alerts are available at inference.

**A. Path-based inference, "Path" (p. 6)**

- Start from the fired alert nodes. Walk the causal graph. Collect symptom nodes reachable in k or fewer hops. Their root causes are the candidates.
- Score (Equation 2, p. 6): sum over paths of 1 / path length. More paths and shorter paths give a higher score.
- Figure 4 example (p. 7): Alert 1 reaches RC1 by a 2-length path and a 4-length path, so score 1/2 + 1/4 = 0.75. RC2 has one 2-length path, score 0.5.
- The paper says Path "utilizes only the information present in the structured data" (p. 6). This is not fully true. The candidates are root cause nodes taken from the outage reports. The authors say so later (p. 10).

**B. Similarity-based inference, "Sim" (pp. 6-7)**

- Take the title text of each fired alert. Embed with BERT (average of token embeddings). Average over all fired alerts to get one query vector.
- Compare by cosine similarity with every past symptom embedding (Equation 3, p. 7). Return the root cause of the most similar symptoms.
- Uses no causal graph and no time-overlap edges. It is text retrieval with alert titles as the query.

**C. Cluster-based inference, "Clust" (p. 7). This is ESRO.**

- Step 1: walk the graph from fired alerts up to k hops to reach symptom nodes. Count which clusters these symptoms belong to. This gives cluster ranking 1.
- Step 2: run the Random Forest on the fired-alert vector. Its class probabilities give cluster ranking 2.
- Step 3: add the two weights per cluster. Keep the top-L clusters.
- Step 4: inside these clusters, rank symptoms by the Sim cosine score. Return their root causes and remediations.
- Inconsistency: the text says "The weight given to each cluster is the inverse of the number of times the cluster was reached" (p. 7). Algorithm 1 (p. 7, line 6) adds +1 each time the cluster is reached and then normalizes. These two are opposite. The code would settle it.

### VII. Experimental Setup (pp. 7-9)

- Python, causal-learn library, Hugging Face models. Hardware: "Intel Xeon 8124M 3.0GHz CPU with 72 cores" (p. 7). No GPU mentioned. No run time or latency reported.

**A. Data (p. 8)**

- One production service, over 40 microservices on Kubernetes, "serving millions of users daily".
- Alerts: about 44,000 alerts from 13 monitors. About 940 unique alerts. After filtering, 330 unique alerts remain.
- Reports: 182 outage reports. About 85 unique symptoms and 95 unique root causes. Footnote 5 says several instances "may point towards analogous issues" (p. 8).
- Meaning: 182 outages over about 21 months is a small memory. With about 95 unique root causes in 182 reports, many root causes appear only once or twice. For those, no past outage has the same root cause, so retrieval cannot return a correct answer.

**B. Evaluation methodology (p. 8)**

- Leave-one-out, following [19]. For the test outage, its report and the alerts fired during it are left out of the CK graph.
- The system does not generate a new root cause. It returns the root causes and remediations of the most similar past outages.
- Score: "the evaluation metric's maximum value over top-k (here, k=5) predictions" (p. 8). So an outage's score is the best of 5 retrieved items.
- Results are an average over 50 randomly selected outages (p. 8). Not all 182. No seed, no reason for 50.

**C. Evaluation metrics (p. 8)**

- This is how correctness is scored. ROUGE-1 (unigram overlap) and ROUGE-L (longest common subsequence) between the predicted root cause text and the ground truth text. Same for remediation.
- Both sides are the BART summaries, not the original report text (p. 8). Reason given: the full text has production jargon.
- The authors reject hit@k because the retrieved text "might not match with the ground truth root cause exactly" (p. 8).
- The paper does not say if ROUGE is recall, precision or F1.
- For the cluster predictor: "top-K precision", counted correct if the true cluster is in the top-K predictions (p. 8). This is what is usually called top-K accuracy.

**D. Baselines (pp. 8-9)**

- Both baselines come from Saha and Hoi [19]. No public code, so the authors "implemented them to the best of our understanding" (p. 8).
- Incident Search (IS): the query is the symptom text from the test outage's own report. RoBERTa embeddings, FAISS search over all other symptoms, top-5 returned.
- GCN: nodes for symptoms, root causes, remediations with average GloVe features. 2-layer GCN, 16-dimension hidden layer, contrastive loss with 10 random false root causes (Equation 4, p. 8). Inference by cosine similarity of the symptom representation.
- Both baselines use only the knowledge graph. Both get the true symptom text as the query. ESRO gets only alerts.
- Alert-only baselines [14], [47] are excluded. Reason: they return a root cause alert, not a root cause text, so "it is neither useful nor can it be evaluated with ground truth" (p. 9).

**E. Design choices and hyperparameters (p. 9)**

- K_symp = 63, K_root-cause = 100, K_rem = 112, final K = 53.
- k = 9 hops from alert nodes to symptom nodes.
- L = 3 top clusters.
- No sensitivity study for k or L. It is not stated how k = 9 and L = 3 were chosen, or on which data.

### VIII. Evaluation Results (pp. 9-11)

**A.1 Number of clusters (p. 9)**

- Figure 5 (a)-(c) plots Silhouette score vs number of clusters for the three node types. Figure 5 (d) is a t-SNE plot of symptom embeddings for the 6 largest clusters. These 6 clusters hold about 38% of all outages (p. 9).
- The plots are not in the extracted text. Only captions and the surrounding text were read.

**A.2 Inference method, Table I (p. 10)**

- Clust beats Path and Sim on all four rows. See the table section below.
- The authors state that the causal graph "cannot be evaluated individually" because the root cause text only exists in the reports (p. 10).

**B. Baseline comparison, Table II (p. 10)**

- Clust beats IS and GCN on all four rows, on the same 50 outages.
- The authors stress that the baselines had the symptom description as input, "a level of detail typically available only after post-mortem reports" (p. 10).
- GCN is worse than plain text similarity (IS) for root cause. Explanation offered: the data covers many different outage types, so each report is its own connected component and the graph model has little structure to learn from (p. 10). This is a guess by the authors, not tested.

**C. Outage cluster predictor (pp. 10-11)**

- All 182 outages split 70%/30% into train and test. 53 clusters in total, but only 43 appear in the train set. A stratified split was not possible because some clusters have 1 outage (p. 10).
- Top-K result: 72.7% at K=5, over 78% at K=6, about 62% at K=1 (p. 11, Figure 6).
- Cluster sizes are very skewed: 25% of outages are in 3 clusters and 50% are in 11 clusters (p. 11, Figure 7).
- The authors call the model "highly powerful" (p. 11). No majority-class baseline is given.

**D. Illustration on production outages (p. 11)**

- Three examples "flagged by the SREs". Footnote 7 says they were chosen as "qualitative examples where a high Rouge score corresponds to a strong alignment" (p. 11). So they are picked successes.
- Example 1: email template microservice, deployment without configuration validation, about 4 hours. ESRO ranked second a past outage from a year earlier on the same service, caused by a platform migration that changed configuration. The authors admit "there was no past outage with the same root cause among the outage reports" (p. 11).
- Example 2: service unavailable for about 1.5 hours, root cause an inefficient MySQL query plan. ESRO ranked in top-3 an outage from 9 months before on the same service, caused by resource contention at the database tier (p. 11).
- Example 3: service unreachable after a deployment caused a version mismatch, fixed by rollback after an hour. ESRO ranked top-1 a past outage "two years ago" with a version mismatch on the same service (p. 11).
- The text calls this "a formal evaluation of ESRO though manual validation" (p. 11). It is three hand-picked cases described by the authors. No SRE ratings, no rubric, no counts.

### IX. Conclusion and future work (p. 11)

- Restates the method. Claims "more than a 26% enhancement in root cause prediction and over 37% improvement in remediation step prediction compared to baseline methods" (p. 11).
- Future work: a broader comparison with modified state-of-the-art methods and more metrics; hierarchical models to predict root cause at several levels; LLMs for question answering over the CK graph (p. 11).
- There is no threats-to-validity section and no limitations section. There are no appendices. Pages 12-13 are references only (47 entries).

## Tables and figures explained

**Table I (p. 10): inference methods, average over 50 outages, best of top-5**

| Target | Metric | Path | Sim | Clust |
| --- | --- | --- | --- | --- |
| Root cause | ROUGE-1 | 0.202 | 0.211 | 0.242 |
| Root cause | ROUGE-L | 0.188 | 0.194 | 0.227 |
| Remediation | ROUGE-1 | 0.158 | 0.177 | 0.219 |
| Remediation | ROUGE-L | 0.136 | 0.157 | 0.205 |

- What it means: all three methods return text from past outage reports. So this table does not compare "with memory" against "without memory". It compares three ways to pick which past report to return.
- The cleanest contrast is Sim vs Clust. Sim uses only alert-title text against past symptom text. Clust adds the time-overlap edges, the causal graph walk and the cluster predictor. The gain is 0.211 to 0.242 on root cause ROUGE-1, an absolute gain of 0.031 (my calculation: about 15% relative). For remediation ROUGE-1 it is 0.177 to 0.219, absolute 0.042 (my calculation: about 24% relative).
- Path vs Sim: 0.202 vs 0.211 on root cause ROUGE-1. Walking the alert causal graph alone is slightly worse than plain text similarity.
- The absolute level is low. A ROUGE-1 of 0.242 means that, for the best of five retrieved summaries, about a quarter of the unigrams overlap with the ground truth summary. That is far from "the root cause was found".
- No standard deviations, no confidence intervals, no significance test. With 50 outages a difference of 0.03 may or may not be stable.
- The table does not separate the parts of Clust. There is no row for "Clust without the Random Forest" or "Clust without the graph walk". So we cannot tell which part gives the gain.

**Table II (p. 10): ESRO (Clust) vs baselines, same 50 outages**

| Target | Metric | IS | GCN | Clust | % Gain |
| --- | --- | --- | --- | --- | --- |
| Root cause | ROUGE-1 | 0.207 | 0.176 | 0.242 | 27.2% |
| Root cause | ROUGE-L | 0.197 | 0.165 | 0.227 | 26.4% |
| Remediation | ROUGE-1 | 0.157 | 0.162 | 0.219 | 37.3% |
| Remediation | ROUGE-L | 0.143 | 0.147 | 0.205 | 41.4% |

- "% Gain indicates the average improvement over the two baselines" (p. 10, caption). So 27.2% is the mean of the relative gain over IS and the relative gain over GCN.
- My calculation for root cause ROUGE-1: over IS it is 0.242 / 0.207 = about 16.9%. Over GCN it is 0.242 / 0.176 = about 37.5%. The mean is 27.2%, which matches the table.
- So the headline "27%" is lifted by the weak GCN baseline. Against the stronger baseline (IS) the gain is about 16%, which is the number the introduction uses (p. 2). In absolute terms it is 0.035 ROUGE-1 points.
- For remediation ROUGE-1 my calculation gives about 39.5% over IS and 35.2% over GCN. The text says "around 38% higher" over IS (p. 10). Small mismatch with my 39.5%, possibly rounding of the table values.
- Sim (Table I, 0.211) and IS (Table II, 0.207) are nearly equal on root cause ROUGE-1. Sim queries with alert titles. IS queries with the real symptom text written after the outage. This suggests alert titles carry about as much retrieval signal as the post-mortem symptom text in this data. But the two use different encoders (BERT vs RoBERTa), so the comparison is confounded.
- The comparison is not like for like: different query input (alerts vs symptom text), different encoders, and baselines re-implemented without the original code.

**Figure 6 (p. 10-11): cluster predictor top-K accuracy**

- About 62% at K=1, 72.7% at K=5, over 78% at K=6 (p. 11). The curve itself is not in the extracted text.
- The test set is 30% of 182 outages. That is about 55 outages by my calculation. The paper does not print the number.
- 10 of the 53 clusters are missing from the train set (53 total, 43 in train; p. 10). A test outage from one of these clusters can never be predicted correctly. The paper does not say how many test outages are affected.
- Because clusters are skewed (25% of outages in 3 clusters; p. 11), a model that always predicts the biggest clusters would already score well at K=5. No such baseline is reported, so 72.7% cannot be judged.
- ESRO uses L = 3 (p. 9). The paper reports K=1, K=5 and K=6 in the text but not K=3. To read from Figure 6 in the PDF.

**Figure 7 (p. 11): outages per cluster**

- Highly skewed. 25% of outages in 3 clusters, 50% in 11 clusters. Several clusters have a single outage (p. 10).
- Meaning for retrieval: for a singleton cluster, leave-one-out removes its only member. The memory then has nothing similar for that test outage.

**Figures 1-5:** Figure 1 (data examples, p. 3), Figure 2 (pipeline, p. 4), Figure 3 (CK graph, p. 6), Figure 4 (path score example, p. 7), Figure 5 (Silhouette curves and t-SNE, p. 9). Only captions were recoverable.

## Key findings to cite (with page numbers)

- Data: 182 outage reports, about 44,000 alerts from 13 monitors, about 940 unique alerts (330 after filtering), October 2020 to June 2022, one service with over 40 microservices (p. 8).
- Data is proprietary and not shared; code is public (p. 7, footnote 3).
- ESRO root cause ROUGE-1 is 0.242 vs 0.207 for Incident Search and 0.176 for GCN (p. 10, Table II).
- ESRO remediation ROUGE-1 is 0.219 vs 0.157 (IS) and 0.162 (GCN) (p. 10, Table II).
- Using both graphs (Clust, 0.242) beats alert-title text similarity alone (Sim, 0.211) and causal-graph path walking (Path, 0.202) on root cause ROUGE-1 (p. 10, Table I).
- Scores are the maximum over top-5 retrieved items, averaged over 50 randomly selected outages, with leave-one-out (p. 8).
- Outage cluster predictor: about 62% top-1, 72.7% top-5, over 78% top-6 across 53 clusters (p. 11).
- Cluster skew: 25% of outages in 3 clusters, 50% in 11 clusters (p. 11).
- Alert-to-report link: alerts fired during the outage or within one hour before its start get an edge to the outage's symptom node (p. 5).
- The authors accept that some linked alerts are unrelated to the outage (p. 6).
- In qualitative example 1 the retrieved outage did not have the same root cause, and it is still presented as a success (p. 11).

## Quotable sentences

> "These works try to compute the similarity between the symptoms of the current outage and those described in previous outage reports. However, such a methodology will just map a recent incident to a past one, without considering any details regarding the pattern of the incident observed through alerts." (p. 2)

> "Thus, semi-structured data is unavailable during inference and hence we need to use structured alerts data which flows in real-time. The prior works do not address this issue." (p. 3)

> "Since an outage report is not indicative of the exact set of alerts nomenclature that caused the outage, we use the timestamp of the outage and the alerts fired to link the causal and the merged graphs." (p. 5)

> "However, some alerts may have been fired that were not related to the outage that was occurring at the time." (p. 6)

> "It needs to be noted that we do not suggest a new root cause or a remediation step, but retrieve most relevant root causes and remediation steps for past incidents." (p. 8; spaces restored, the extracted text runs some words together)

> "Thus, the causal graph cannot be evaluated individually, and hence we do not evaluate any baselines that uses only alerts to predict the root cause." (p. 10)

> "Thus, even though there was no past outage with the same root cause among the outage reports, ESRO was able to find a fault that happened on the same email service due to a deployment issue." (p. 11; spaces restored)

## Methodology weaknesses and things glossed over

- No "without memory" condition: every method and every baseline returns text from past outage reports. The paper never measures what past reports add over a diagnosis without them. The authors say the alert-only side "cannot be evaluated individually" (p. 10). So the value of the memory itself is assumed, not tested.
- Time order is not respected: leave-one-out (p. 8) leaves out only the test outage. The memory for an outage from 2020 contains reports written in 2021 and 2022. In real use only earlier outages exist. This can make the scores too high. The paper does not discuss it.
- Possible leakage through clustering: the cluster labels come from symptom, root cause and remediation text of all reports (p. 5). The paper does not say that clustering, the cluster count (K = 53), the causal graph, or the Random Forest are rebuilt for each left-out outage. The Random Forest is evaluated on a separate 70/30 split (p. 10), and it is unclear which trained model is used inside the leave-one-out runs.
- Weak correctness metric: ROUGE on BART summaries (p. 8). Word overlap does not show that the root cause is right. Two summaries can share service names and still describe different causes. Example 1 shows this: high ROUGE, different root cause (p. 11).
- Both sides of the metric are model outputs: the prediction and the ground truth are both BART summaries (p. 8). The summarizer's own style can raise overlap. No check of summary quality or of facts lost in summarization.
- Best-of-5 scoring: the reported value is the maximum over 5 results (p. 8). This is an upper bound that assumes the engineer picks the best one. Top-1 scores are not reported.
- Small and partly unexplained sample: 50 of 182 outages, chosen at random, no seed, no reason (p. 8). No variance, no confidence interval, no significance test, no repeated runs.
- Uneven baselines: baselines are re-implemented without original code (p. 8), use different encoders (RoBERTa, GloVe vs BERT), and query with post-mortem symptom text while ESRO queries with alerts. The differences cannot be assigned to one cause.
- Headline number mixes baselines: 27% is an average over a strong and a weak baseline (p. 10). Against the stronger one the gain is about 16% relative, 0.035 absolute.
- No component ablation of Clust: no result for Clust without the Random Forest, without the graph walk, or without the causal edges. The value of the PC causal graph itself is not shown. Path, which leans most on it, is the weakest method (0.202, p. 10).
- Hyperparameters not justified: k = 9, L = 3, t = 15 minutes, 1-hour lead, 5% Silhouette rule (pp. 4-5, 9). No sensitivity results. Not clear if they were tuned on the same 50 outages.
- Text and algorithm disagree: cluster weight is "the inverse of the number of times the cluster was reached" in the text but a plain count in Algorithm 1 (p. 7).
- Cluster predictor is judged without a simple baseline: with 25% of outages in 3 clusters (p. 11), a frequency baseline is needed to read 62% and 72.7%.
- Only successes shown: the three examples were chosen for high ROUGE (p. 11, footnote 7). There is no failure case, no case where a retrieved past outage pointed to the wrong cause, and no analysis of the low-scoring outages.
- No human judgment: SREs "flagged" the three outages, but no SRE rated the outputs. The "manual validation" is the authors' own description (p. 11).
- No cost numbers: only the CPU model is given (p. 7). No build time, no inference time, no memory use.
- No deployment evidence: the abstract calls ESRO a "diagnostic service" (p. 1), but the paper reports only an offline study on historical data.
- One company, one service: 182 reports from a single service (p. 8). No public data. Results cannot be reproduced or checked on another system.
- Alert filtering uses outage labels: an infrequent alert is kept if it fired during an outage (p. 4). This uses outage timing over the full period, which may include the test outage. Not discussed.
- No threats-to-validity or limitations section.

## Open questions the paper leaves

- Does the memory help compared with no memory at all? Not tested. Our framing (a) asks this directly, with fault ground truth instead of ROUGE.
- When does a retrieved past outage mislead? Example 1 returns a different root cause on the same service (p. 11). How often does this happen, and does it send the engineer the wrong way? Our work can measure this.
- What happens with a strict time order (only outages before the test outage in memory)? How much does the score fall, and how does it grow as the memory fills? Our depth-curve idea can answer it.
- What happens for novel outages with no similar past case, for example singleton clusters (p. 10)? The paper reports no score split by "has a similar past case" vs "has none". We can split this way.
- Does the PC causal graph add anything beyond the time-overlap edges and text similarity? No ablation. Possibly answerable from their public code, not from our data.
- Would the result hold with a correctness measure such as exact root cause category, hit@k, or engineer ratings? The authors rejected hit@k (p. 8). Our fault-injection labels allow hit@k.
- How sensitive are results to the 1-hour lead window and to noisy alert links? Not tested.
- Would the method work with richer telemetry (logs, traces, metrics) in place of threshold alerts? The paper uses alerts only. Our datasets have logs, traces and metrics.
- What is the run-time cost during an outage? Not reported. We can report ours.
- Future work named by the authors: broader comparison, more metrics, hierarchical root cause prediction, LLM question answering over the CK graph (p. 11).

## How we can use it

- **Related-work sentence (draft):** ESRO links real-time alerts to a knowledge graph of past outage reports through time overlap and retrieves similar past outages to suggest root causes and remediations (Chakraborty et al., 2023). Its evaluation uses ROUGE overlap on one private dataset of 182 reports with leave-one-out, so it does not test a no-memory condition, does not keep the memory in time order, and does not report cases where a past outage misleads.
- **Method to borrow:**
  - Query the memory with what is available at incident time (alerts, telemetry), not with post-mortem symptom text. The paper's argument for this is on p. 3 and p. 10.
  - Linking telemetry to past reports by time window (outage duration plus one hour before; p. 5) is a simple way to attach telemetry signatures to tickets.
  - Predicting a group of similar past incidents first, then ranking inside the group (p. 7), is a two-stage retrieval design close to our cascade.
- **Compare with our results:** No direct numeric comparison is possible. Their data is private and their metric is ROUGE on summaries. We can compare design and evaluation protocol only. If we want a number, their public code could be run on our data, but that needs alert streams, which our datasets may not have in their format.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): ESRO shows that "combine live telemetry with past incident memory" is already published. Our novelty cannot be the combination. It can be the questions ESRO leaves open: with vs without memory, time-ordered memory, and when memory hurts.
  - R1.5 (comparison with incident-level systems): ESRO is an incident-level system to cite and position against. Its baselines, Incident Search and GCN from Saha and Hoi [19], are also candidates for our comparison table. Incident Search (dense symptom-text retrieval) is easy to reproduce.
  - R2.7 (cost): ESRO reports only the CPU model (p. 7) and no time or cost. This supports the point that cost is often missing in this line of work, and that our cost measurement adds something.
  - Framing (b) (measurement validity): this paper is a concrete example of four evaluation problems: ROUGE as correctness, best-of-5 scoring, leave-one-out that breaks time order, and success-only case studies.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only. ESRO uses threshold alerts, not logs, traces, metrics or kernel data. The authors set metrics aside without an experiment (p. 2). It uses no LLM; BART and BERT are used only for summaries and embeddings, and LLM question answering over the graph is listed as future work (p. 11). The one idea that transfers is the time-overlap link: a trace or metric anomaly signature from an incident window could be attached to the incident's report in the same way, so an agent can look up past incidents from live telemetry.

## To verify

- Venue, pages and DOI. The extracted text does not name the venue. Search metadata says ASE 2023, DOI 10.1109/ase56229.2023.00131, arXiv 2309.07230. Check against the IEEE page before citing, and fill `booktitle`, `pages`, `doi` in the BibTeX.
- Whether the published ASE version differs from this arXiv version (numbers, a threats section, page numbers).
- Figures 1-7 were not readable from the text. Check in the PDF: Figure 6 top-K curve, mainly the value at K=3 (the L used by ESRO), and Figure 7 cluster sizes, mainly the size of the largest cluster and the number of singleton clusters.
- Table I and Table II values were read from extracted text that came out clean. Still confirm them against the PDF, since the columns were laid out across two page columns.
- The garbled sentence on p. 1 ("Several research studies, such as We use 'ancestral alert' ...") and the many joined words in the extracted text. Check the PDF before quoting. Quotes above with "spaces restored" need a check against the PDF.
- The percentages marked "my calculation" (16.9%, 37.5%, 39.5%, 35.2%, the Sim vs Clust gains, the test set size of about 55) are not in the paper.
- Whether the OR merge in Equation 1 is transitive, and whether clustering, the causal graph and the Random Forest are rebuilt per left-out outage. Check in the code at https://github.com/sarthak-chakraborty/ESRO.
- Whether cluster weight in Clust is a count or an inverse count (text vs Algorithm 1, p. 7). Check in the code.
- Whether ROUGE is reported as recall, precision or F1. Not stated in the paper.
- Meaning of the second alert filter ("remove 95% of time period rows where no alerts fired when there was an outage", p. 4).
