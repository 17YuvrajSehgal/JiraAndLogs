# ICA: mining root cause knowledge from past incident investigations (Salesforce)

## Citation

- **APA:** Saha, A., & Hoi, S. C. H. (2022). Mining root cause knowledge from cloud service incident investigations for AIOps. In *44th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP '22)*. ACM. https://doi.org/10.1145/3510457.3513030
- **In-text:** (Saha & Hoi, 2022)
- **PDF:** `referenced-research-papers/Saha_2022_MiningRootCauseKnowledge.pdf`
- **Version:** arXiv copy (arXiv 2204.11598, id taken from the task hint, not printed in the text). It uses the ACM layout and carries the ACM reference block, DOI and ISBN on p. 1. Page numbers in these notes are 1-10 of this file. The page range in the proceedings is not printed, so it may differ.
- **Cite key:** saha2022miningrootcause

```bibtex
@inproceedings{saha2022miningrootcause,
  author    = {Saha, Amrita and Hoi, Steven C. H.},
  title     = {Mining Root Cause Knowledge from Cloud Service Incident Investigations for AIOps},
  booktitle = {44th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP '22)},
  year      = {2022},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  doi       = {10.1145/3510457.3513030},
  isbn      = {978-1-4503-9226-6}
}
```

Notes on the citation block:
- Authors, title, venue, dates (May 21-29, 2022, Pittsburgh), DOI, ISBN and "10 pages" all come from the ACM reference block on p. 1.
- The paper prints "44nd International Conference" (a typo in the original). I wrote "44th".
- `pages` is empty on purpose. See "To verify".

## Why it matters for our paper (2-4 lines)

This is an incident-level system that does the same basic thing as ARISE: given a new incident symptom, retrieve past investigations and propose root causes from them. It is an industry paper (Salesforce) with a deployed pilot and an SRE-judged case study on 50 real incidents. It is useful for related work (R1.5), as an example of how weak the usual evaluation of "retrieved incidents help" is (R1.10, framing b), and for one honest admission we can build on: the approach only works for repeated incidents, and only a small share of incidents are repeats (N.1, framing a).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + industry experience report (tool with pilot deployment) |
| Data source | Private, in-house Salesforce "Problem Review Board" (PRB) records, i.e. written incident investigation reports. Not released. |
| Scope (country, system, domain) | Salesforce cloud services; Sev0/Sev1/Sev2 incidents (p. 2) |
| Period | "a few years" (p. 1, p. 10). Exact dates not given. |
| Sample size (N, unit) | 2000 PRB records (Table 1, p. 2). Abstract says "over 2K" (p. 1). Case study: 50 real post-deployment incidents (p. 8-9). |
| Main method | Unsupervised extraction with pretrained NLP models (keyphrase ensemble, SQuAD-tuned extractive QA, extractive summarizer); clustering into a Causal Knowledge Graph in Neo4j; RoBERTa + FAISS dense search; a GCN link predictor from symptom to root cause (p. 3-5) |
| Evaluation (metric, baseline) | (1) Human check of extraction quality. (2) Leave-one-out self-retrieval over the 2000 PRBs, scored by BLEU-4 and bag-of-words recall against the target PRB; baselines are symbolic search (Pyserini) and, for two rows only, random search. (3) 50 hand-made queries judged by domain experts. (4) 50 real incidents judged by SRE. |
| Main finding (one line, with number) | On 50 real incidents an SRE judged that a predicted root cause "closely matches" the true one in 28 of 50 cases, mean rank 3.07; the other 22 were judged novel (p. 9). |

## Section-by-section notes

### Abstract (p. 1)

- RCA usually uses logs and traces. The authors say a second source is ignored: the natural-language write-ups of past investigations, called Problem Review Board (PRB) data.
- Raw PRBs are unstructured, so the knowledge is not reusable by people or pipelines.
- They build an "Incident Causation Analysis (ICA)" engine. It extracts targeted information from PRBs and builds a Causal Knowledge Graph (CKG).
- On top of it they build "Retrieval based RCA": search and rank past incidents by symptom and output likely root causes.
- Built at Salesforce on "over 2K documented cloud service incident investigations collected over a few years" (p. 1).
- Evaluation is described as quantitative benchmarks, qualitative analysis, expert validation and real incident case studies after deployment.

### 1. Introduction (p. 1-2)

- Manual RCA has 5 steps, each written separately in the PRB (p. 1):
  1. Incident detection from KPIs (example: Average Page Time), monitored per host.
  2. Symptom detection: the main visible effect, for example "High App CPU".
  3. Investigation: many rounds of updates between SRE teams, to understand the incident and find the team that should own the RCA.
  4. Immediate resolution: a temporary fix, for example restart a node.
  5. Root cause investigation by the owning team.
- Each phase is a long free-text field with evidence from logs, traces, emails or chats (p. 1-2).
- Claim: no existing AIOps pipeline uses this source (p. 2). This is a 2022 claim and it ignores some earlier work that they cite themselves (for example [8] Ding et al. 2014, "Mining Historical Issue Repositories", is in the reference list on p. 10 but is only cited in a group on p. 1 and never discussed).
- Research question (p. 2): can AI help an ongoing incident by mining RCA information from past investigations and reusing it "to quickly resolve repeating incidents"? Note the scope is repeating incidents from the start.
- Contributions (p. 2): (a) neural information extraction from each PRB; (b) knowledge mining that merges document-level information into a domain-specific causal knowledge graph; (c) neural search over past incidents; (d) retrieval-based RCA that outputs likely root causes and resolutions for a symptom.
- Extra claimed benefits (p. 2): post-mortem analysis of recurring issues, onboarding of new SREs, and a base for a future multimodal RCA pipeline over logs, traces and metrics. None of these three is evaluated.

### 2. Problem setting and motivation (p. 2-3)

- Dataset: "collected over 2000 investigations of cloud service incidents having Sev0/1/2 severity levels", meaning Catastrophic, Critical, High Impact (p. 2).
- Motivation 1, prior work (p. 2): closest works are [27] Shetty et al. (named-entity tagging on incident descriptions), [12] Jiang et al. (troubleshooting guide recommendation, supervised), [10] Hu et al. (bug triage, non-neural). The authors say these are simpler tasks or have training data. They also say their causal graph is different from causal graphs built from call traces and dependency graphs. This related-work discussion is one paragraph long. There is no separate related-work section.
- Motivation 2, PRB as oracle (p. 2): finding root-cause signal in logs, traces and KPI series is slow. PRBs already contain the expert's link from symptom to root cause to resolution.
- Motivation 3, repeated incidents (p. 3). This is the part most useful to us.
  - Definition: a repeated incident has a similar symptom, root cause and resolution to some past incident.
  - Measure: "the maximum obtainable Word-Overlap of the concatenation of these three fields, when compared with all past incidents" (p. 3). So the measure looks backward in time only.
  - Fig. 2(a): quarterly counts of all incidents and of repeated incidents at several overlap levels. Text says repeats persist through the whole period.
  - Fig. 2(b): severity mix is about the same for repeated and non-repeated incidents.
  - Fig. 2(c): resolution time (and its mean) is about the same for repeated and non-repeated incidents. The authors read this as "nobody reuses past knowledge today". That is one reading. Another reading is that a repeat by word overlap is not easier to fix. They do not test either.
  - The figure itself is not in the text extraction, so I cannot give the plotted values.
- Challenge 1 (p. 3): long, noisy documents. Table 1 gives lengths.
- Challenge 2 (p. 3): no labels, so everything must be unsupervised or use generic pretrained models.
- Why not write PRBs in a structured form from the start? The authors say it is "impossible" because fields are pasted from emails and chats across teams (p. 3). This is asserted, not shown.

### 3. Our approach (p. 3-6)

A raw PRB has: (i) Incident Subject, a title with the main symptom; (ii) timestamp and host details; (iii) a sequence of investigation updates; (iv) Immediate Resolution; (v) Root Cause Investigation (p. 3). This answers "what does an investigation document contain".

**3.1 Neural information extraction (p. 3-4)**

- Symptom: rule-based. Take the PRB Subject and strip host-specific details, leaving a generic symptom such as "connpool". At inference time the symptom of a new incident "is observed from the KPI metrics and provided as input" (p. 3). So the system itself never reads telemetry. Something else must produce a short text symptom.
- Key topics: an ensemble of unsupervised keyphrase models (TextRank, SingleRank, TopicRank, TopicalPageRank, PositionRank, MultipartiteRank, YAKE, SIFRank with ELMo). Scores are aggregated into a distribution (p. 3).
- Root cause and resolution spans: extractive question answering. An ensemble of DistilBERT, BERT-base, BERT-large, RoBERTa and SpanBERT, each fine-tuned on SQuAD, with no tuning on incident data. Hand-written questions such as "What was the root cause of SYMPTOM?" and "What was done to remedy the SYMPTOM?" (p. 3). Spans come with a probability, are de-duplicated lexically, and there can be many spans per document (p. 4).
- Summary: a RoBERTa extractive summarizer fine-tuned on CNN-DailyMail (p. 4).

**3.2 Neural knowledge mining: building the Causal Knowledge Graph (p. 4)**

- Stored in Neo4j.
- Per document: one node each for the extracted symptom, root causes and resolutions. Edges symptom to root cause and symptom to resolution. Each node gets a vector: average of GloVe token embeddings weighted by normalized term frequency.
- Merging across documents by clustering the node vectors:
  - Step 1: hierarchical agglomerative clustering of symptoms into "symptomType" nodes (Ward-style, minimizing within-cluster squared distance). Number of clusters chosen by elbow and silhouette.
  - Step 2: Affinity Propagation on root causes and on resolutions. "Global" means over all PRBs. "Local" means only among root causes that belong to one symptom cluster.
  - Step 3: cluster labels from collocation extraction: the longest n-grams (n <= 3) with highest pointwise mutual information, re-ranked by term frequency.
- What "causal" means here: an edge exists when a symptom and a root cause were written in the same PRB. It is co-occurrence in a document as stated by an engineer. There is no causal inference in the statistical sense.

**3.3 Using the CKG for RCA (p. 4-5)**

- Three uses: global visual analysis, incident-specific sub-graph browsing, and root cause / resolution prediction from a symptom.
- Prediction is framed as link prediction on a bipartite graph.
  - V_S, V_R: symptom and root cause nodes. E_S, E_R: edges between nodes in the same cluster. E_SR: symptom to root cause edges from the same incident (p. 4).
  - Assumption: the cluster graphs (V_S, V_R, E_S, E_R) are fully known at training and inference time. Only the E_SR edges are hidden for some incidents (p. 5).
  - Data augmentation: "noisy" edges E_nSR connect a symptom and a root cause when their one-hop cluster neighbours are linked by a true edge. True edges are only 5% of all edges (p. 5).
  - Two training setups: "All Edge Sampling" (sample x% of true plus noisy edges) and "Noisy Edge Sampling" (sample x% of noisy edges only), with x in {1, 2, 5, 10, 20}% (p. 5).
  - Model: GCN layers over the symptom cluster graph and over the root cause cluster graph, on GloVe inputs, then dot-product similarity, trained with a softmax loss against n random negative root causes (p. 5).
  - Inference: score the symptom against every root cause node in the CKG and return the best ones (p. 5).
- Claim: training with symptom to root cause links from only 1% of incidents already gives "appreciable" link prediction (p. 5).

**3.4 Incident search and retrieval-based RCA (p. 5-6)**

- Search index: every sentence or topic from the raw Subject, raw Investigation, and all extracted fields is embedded as the average of pretrained RoBERTa token embeddings and indexed in FAISS. The query is embedded the same way (p. 5).
- Ranking: sentence-level similarity (for example dot product), max-pooled to a document score for the top-K results (p. 5).
- Display: retrieved PRBs are shown in structured form (Subject, Topics, Summary, Root Cause, Resolution) plus the query-specific CKG sub-graph (p. 5).
- Retrieval-based RCA, two variants:
  - Search only: for each hit, merge its extracted root cause spans, multiply span score by search relevance, de-duplicate, normalize. Output a distribution over top-k root causes (p. 5).
  - Search + CKG: take the symptom of each top-k hit, run the GCN to predict top-k root causes for each symptom, multiply by the search relevance, sum repeats, L1-normalize (p. 6).
- No hyperparameters, embedding model sizes, K values (other than top-10 in evaluation), or training details are given.

### 4. Evaluation and analysis (p. 6-9)

The authors state the aim is "to validate the feasibility" of generic NLP models on PRB data (p. 6). It is a feasibility study, not a comparison against other systems.

**4.1 Extraction quality, human-validated (p. 6, Table 2)**

- Judges: "domain experts and target end-users" in a survey (p. 6). The number of annotators is not given. No inter-annotator agreement is reported. It is not stated whether each item had one judge or several.
- Topics: 1320 topics sampled uniformly from the score distribution. Binary labels: well-formed, informative, clear, too generic, extra words. "around 76%" informative (p. 6). Table 2 counts: well-formed 1276, informative 1009, uninteresting 248, unclear 60, extra words 15.
- Summaries: 525 PRBs. "around 83%" informative. Table 2: informative 435, too specific 46, too generic 43.
- Root cause and resolution spans: 320 root cause documents and 175 resolution documents, random sample. The annotator sees the model's span highlighted and may edit, delete or add spans. 79% of root cause spans and 70% of resolution spans were "exactly correct"; micro-F1 around 88% and 81% (p. 6).
- Qualitative (Fig. 5, p. 7): examples of extracted spans. Authors claim no position bias in span choice. This is from examples, not measured.

**4.2 Knowledge mining (p. 6-7)**

- Unique node texts: 1072 symptoms, 1915 root causes, 2250 resolutions (p. 6).
- 60 symptom clusters, shown in a t-SNE plot said to be "well-separated" (p. 6). No cluster quality number is given (no silhouette value, no purity, no human check).
- Fig. 6 left lists the top clusters with share of incidents (p. 7). The cluster labels are word salad in places (for example "connection pool, high, active requests"), which is the honest result of the greedy n-gram labeling.
- The CKG itself is never evaluated for correctness. Only its effect on the downstream BLEU score is shown.

**4.3 Incident search and retrieval-based RCA (p. 6-8)**

- Setup: take one PRB as the "ongoing" incident. Only its symptom is known. "assuming all the remaining PRB documents are available to search" (p. 6). This is leave-one-out over the whole corpus. It is not time-ordered: PRBs written after the target incident are in the pool.
- Q1: does search return PRBs that overlap with the target PRB? Q2: does the predicted root cause / resolution match the one extracted from the target PRB? (p. 6)
- "There being no gold standard of search result set, our metrics are precision-based" (p. 7). In practice the metrics are text overlap, not precision in the retrieval sense:
  - BLEU-4 between the target's sentences and the retrieved document's sentences (for each target sentence take the best-matching retrieved sentence, then average).
  - For topics: exact-match F1 and "BOW", which is recall of the target's non-stopwords in the retrieved text.
  - For root cause / resolution: BLEU-4 and BOW recall against the target's extracted span.
  - Reported as the average or the maximum over the top-10 results (p. 7).
- Important: the "truth" for root cause is the span the QA model extracted from the target PRB, which was only 79% exactly right in the human check (p. 6). So the benchmark compares model output with model output.
- Models (p. 7): Neural search; Symbolic search (Pyserini over raw Subject, Investigation, Root Cause, Resolution); Neural + CKG. The authors say the search method is "not our contribution".
- CKG training for this benchmark (p. 7-8): sampled edges are split 70:30 train/validation. Test is the remaining true edges. In the Noisy Edge setup the test set "is the entire set of 2000 PRB records" for any x. Fig. 7(a) uses Noisy Edge with x = 1%.

Observations (4.3.1, p. 8):

- Raw-document overlap is a meaningless metric. A random search baseline gets average BLEU 41.0 on the raw document and 3.94 on the Subject (p. 8). PRBs share templates and generic wording, so any two documents look similar.
- Symbolic search is "1-2 points weaker in some metrics and upto 3-7 points in others" (p. 8).
- Neural search results that symbolic search did not return are about as good: removing overlapping hits costs only 0.93% (Avg) and 1.6% (Max) on average across metrics (p. 8).
- Adding the CKG "far supercedes" search alone for root cause and resolution. Even trained on 1% of noisy edges only, it adds "15% (in Max BLEU) in Root Cause and 11% in Resolution" (p. 8). From the table these are BLEU points, not relative percent.
- With more training edges the trend is "mostly positive, but not drastic" (p. 8).
- **"Only Meaningful for Repeated Incidents"** (p. 8): only repeated incidents can score. "around only 6% of incidents have atleast 50% word overlap in terms of Symptom, Root Cause and Resolution (from Fig. 2) and 4% incidents are almost identical repeats."

**4.4 Human validation and case studies (p. 8-9)**

- Search, human check: 50 hand-made queries judged by domain experts. 32% had 1 clause, 56% had 2, 12% had 3. "all top-10 results matched atleast 1 query clause, and 53% and 40% results respectively matched 2 and 3 query clauses" (p. 8). Number of experts and agreement not given. The denominators for the 53% and 40% are not stated.
- Deployment: ICA "was recently deployed in production for a pilot study with our Site-Reliability Engineers" (p. 8). No numbers on usage, number of users, duration or latency.
- Flow in production (p. 8-9): anomaly detection triggers hand-made workflows that produce the symptom text (example "Connpool issues"). That text is the query to ICA. The SRE sees three things (Fig. 8): structured search results, a query-specific CKG sub-graph, and a distribution of top root causes and resolutions.
- Example (p. 9): true root cause "Performance tests being run by a vaccine cloud customer"; top prediction "Customer opened vaccine appointment causing DB contention"; suggested resolution was to throttle the URI.
- 50 real post-deployment incidents (p. 9): "the SRE compared the true root cause detected through their manual investigation with the top-K root causes predicted by ICA and judged whether any of the predictions 'match' the true."
  - 28 of 50: a prediction "closely matches" the true root cause. Mean rank of the closest match 3.07.
  - 22 of 50: "The SRE judged that the remaining 22 incidents were indeed novel with previously unknown root causes."
  - Table 3 lists 11 of the 28 with symptom, true root cause, closest prediction and rank.
- Speed-up is only a hope: "In future this can help in speeding up the investigation" (p. 9). No time-to-mitigate or time-to-root-cause measurement.
- Usability to other companies (p. 9): they argue the pipeline is generic because it assumes only free-text symptom / investigation / root cause / resolution fields and uses open-source pretrained models with default hyperparameters. Not tested on any other data.
- Threats to validity (p. 9), three short points:
  - Unsupervised setting, so evaluation relies on qualitative checks on subsets, proxy benchmarks (symptom as query) and 50 real incidents. These "cannot exhaustively explore the nature of complications that may arise in real incidents."
  - Knowledge drift: old knowledge can become obsolete. Their only handling is to notify the user when a result or prediction comes from "a substantially old incident". No age threshold is given and the effect is not measured. They call it open future work.

### 5. Conclusion (p. 10)

- Restates: PRBs are a rich source; ICA is "quite effective for improving incident management at least for repeated incidents" (p. 10). The "at least for repeated incidents" qualifier is theirs.
- Future: a "more holistic multimodal multi-source RCA engine" (p. 10).
- No appendix. References [1]-[32] on p. 10. Note [1] and [2] are the same DeCaf paper listed twice.

## Tables and figures explained

**Table 1 (p. 2): dataset statistics, 2000 PRB records.** Lengths are counts of non-stopwords, mean ± std.

| Field | Length |
| --- | --- |
| PRB Subject | 5.2 ± 2.9 |
| Full Investigation doc | 309.7 ± 732.2 |
| Resolution doc | 18.3 ± 24.8 |
| RCA doc | 110.1 ± 159 |
| Extracted symptom | 4.1 ± 2.8 |
| Extracted topics | 3.1 ± 1.0 |
| Extracted summary | 41.6 ± 31.9 |
| Extracted root cause | 5.9 ± 4.1 |
| Extracted resolution | 5.0 ± 3.3 |

| By severity | Sev0 | Sev1 | Sev2 |
| --- | --- | --- | --- |
| Share of incidents | 3.61% | 31.23% | 65.15% |
| Investigation doc length | 1479 ± 2680 | 419 ± 707 | 193 ± 300 |
| Resolution doc length | 28 ± 32 | 21 ± 29 | 17 ± 21.5 |
| RCA doc length | 189 ± 163 | 152 ± 150.6 | 86 ± 157 |

What it means:
- The query side is tiny. A symptom is about 4 content words. The whole retrieval problem is "match 4 words against a corpus". That explains why many different root causes share one symptom (the top symptom cluster covers 20.65% of incidents, Fig. 6, p. 7).
- The target side is also tiny. An extracted root cause is about 6 content words. BLEU-4 on 6-word strings is very unstable: one different word changes the score a lot.
- Standard deviations are larger than the means for most lengths, so the distribution is heavily skewed. A few very long documents dominate. Sev0 documents are about 7.7 times longer than Sev2 ones on average (1479 vs 193).
- Two thirds of the corpus is Sev2.

**Table 2 (p. 6): human validation of extraction.**

| Item | N | Result |
| --- | --- | --- |
| Topics | 1320 | well-formed 1276; informative 1009; uninteresting 248; unclear 60; extra words 15 |
| Summary | 525 | informative 435; too specific 46; too generic 43 |
| Root cause | 320 | exact match 79.07%; F1 non-stopwords 87.97%; F1 all words 88.44% |
| Resolution | 175 | exact match 70.34%; F1 non-stopwords 81.57%; F1 all words 81.69% |

What it means:
- 1009/1320 = 76% of topics informative and 435/525 = 83% of summaries informative, matching the text.
- About 1 in 5 extracted root causes and about 3 in 10 extracted resolutions needed an edit by the annotator. These extracted spans are then used as the ground truth in the Fig. 7 benchmark, so that benchmark has a noisy target.
- The setup is biased toward agreement: annotators saw the model's span already highlighted and only corrected it. People tend to accept a shown answer. An independent annotation first, then comparison, would be stricter.
- The summary counts add to 524, not 525. Small thing, not explained.

**Fig. 7(a) (p. 8): leave-one-out benchmark over 2000 PRBs.** Scores are 0-100. "Avg" and "Max" are over the top-10 results. Values as recovered from the text extraction (see "To verify").

| Overlap with target | Metric | Symbolic Avg | Symbolic Max | Neural Avg | Neural Max | Neural+CKG Avg | Neural+CKG Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Document | BLEU | 52.1 | 71.01 | 54.69 | 73.71 | same as Neural | same |
| Subject | BLEU | 24.79 | 51.59 | 32.31 | 58.34 | same | same |
| Topics | F1 | 4.13 | 14.0 | 6.79 | 16.7 | same | same |
| Topics | BOW | 19.34 | 34.84 | 21.82 | 37.48 | same | same |
| Topics | BLEU | 30.2 | 47.61 | 32.65 | 49.91 | same | same |
| Summary | BLEU | 32.65 | 52.24 | 35.15 | 54.75 | same | same |
| Root cause | BOW | 6.43 | 21.41 | 6.87 | 22.21 | 22.34 | 35.21 |
| Root cause | BLEU | 9.69 | 28.52 | 10.31 | 29.11 | 17.67 | 45.14 |
| Resolution | BOW | 5.82 | 23.23 | 6.87 | 24.2 | 21.42 | 31.8 |
| Resolution | BLEU | 9.17 | 29.38 | 10.06 | 29.63 | 16.52 | 41.27 |

What it means:
- Document BLEU is not informative. Random search already gets 41.0 average (p. 8), so 52-55 is only about 11-14 points over random. The authors say this themselves.
- Subject BLEU is the cleanest search result: neural 32.31 vs random 3.94 (p. 8). But the query is the symptom, and the symptom was extracted from the Subject. So this mostly shows that search finds documents whose title looks like the query. That is expected and says little about root cause.
- Neural vs symbolic search: the gap is small on most rows (about 2-3 points) and largest on Subject (7.5 points average). For root cause and resolution, the two search methods are almost the same (Max BLEU 29.11 vs 28.52). So dense retrieval gives almost no gain where it matters.
- Search alone is poor at root cause. The average root cause bag-of-words recall over the top-10 is 6.87. In plain words: a typical retrieved incident shares about 7% of the content words of the true root cause. The best of ten shares about 22%.
- The CKG is where the gain is: root cause Max BLEU goes from 29.11 to 45.14 (+16.0 points) and resolution from 29.63 to 41.27 (+11.6 points). Average BOW recall triples (6.87 to 22.34). The text calls this "15%" and "11%" (p. 8); these are points.
- No confidence intervals, no significance tests, no variance over runs or seeds, although the GCN is trained with random negative sampling and random edge samples.
- No Hit@k / MRR. Nothing here tells us "in what share of incidents is a correct root cause in the top 10". Max BLEU of 45 does not translate into such a number.

**Fig. 7(b), 7(c) (p. 8):** plots of Max BLEU-4 for root cause and resolution as x (share of edges for training) varies, for search alone and search + CKG, in both sampling setups. Plots are not in the extracted text. From the text only: search alone is flat, CKG is above it everywhere, and rises slightly with x.

**Table 3 (p. 9): 11 of the 28 "matched" real incidents.** Ranks of the closest matching prediction in the top-10: 3, 2, 3, 1, 4, 4, 3, 4, 3, 4, 1.
- Mean of these 11 ranks is 2.9 (my calculation), close to the reported 3.07 for all 28.
- 4 of the 11 are at rank 4, so the text's "one of the top-3 results is usually very relevant" (p. 9) is generous. In this sample it holds for 7 of 11.
- How strict is "closely matches"? Some rows are clear matches ("due to index rebuild" vs "An index started being rebuilt which caused the impact", rank 1). Others are loose:
  - true "2 of 3 brokers were down and rebooted" vs predicted "mq mgmt broker call timeout issue, resolved by bounced mq broker" (rank 3). Same component, different cause.
  - true "network switch crosslink failure" vs predicted "high latency event in app-to-db network traffic due to network inbound limit issue" (rank 4). Same area (network), different fault.
  - true "Service disruption due to db tier" vs predicted "service disruption due to Process gap in PSU patching .. DB Vendor bug" (rank 4). The "true" root cause here is itself vague.
- So the 28/50 number is "the SRE found something in the right area in the top-10", not "the system named the root cause". The 11 shown rows are chosen by the authors; the other 17 are not shown.

**Fig. 1 (p. 1):** raw PRB document vs the structured form after extraction. Content not recoverable from text.

**Fig. 2 (p. 2):** repeated incidents over time, severity mix, resolution time. Content not recoverable. Only the text claims on p. 3 and the 6% / 4% numbers on p. 8 are available.

**Fig. 3 (p. 3):** pipeline diagram. **Fig. 4 (p. 4):** snippet of the CKG. **Fig. 5 (p. 7):** extraction examples. **Fig. 8 (p. 9):** ICA output for the "Connpool issues" incident. None recoverable from text.

**Fig. 6 left (p. 7):** top clusters by share of incidents.
- Symptom clusters: 20.65%, 6.56%, 5.89%, 5.5%, 5.16%, 4.15%.
- Root cause clusters: 4.7%, 3.31%, 3.18%, 3.05%, 3.05%, 2.73%.
- Resolution clusters: 7.41%, 7.08%, 5.09%, 4.89%, 4.7%, 4.1%.
- Meaning: symptoms are concentrated (one cluster, about connection pool / active requests, is a fifth of all incidents) while root causes are spread thin (largest cluster under 5%). One symptom maps to many root causes. This is exactly the situation where symptom-only retrieval returns plausible but wrong past incidents.

## Key findings to cite (with page numbers)

- Dataset is 2000 PRB records, Sev0 3.61%, Sev1 31.23%, Sev2 65.15% (Table 1, p. 2).
- A repeated incident is defined by maximum word overlap of symptom + root cause + resolution against all past incidents (p. 3).
- Only around 6% of incidents have at least 50% word overlap with a past incident on symptom, root cause and resolution; 4% are almost identical repeats (p. 8).
- Retrieval-based evaluation is "Only Meaningful for Repeated Incidents" (section heading, p. 8).
- Resolution time distribution is similar for repeated and non-repeated incidents (Fig. 2(c), described on p. 3).
- Random search reaches average BLEU 41.0 against raw PRB documents, so raw-document overlap is "meaningless" as a metric (p. 8).
- Extracted root cause spans are exactly correct 79% of the time and resolution spans 70% (p. 6; Table 2 gives 79.07% and 70.34%).
- Search alone: root cause Max BLEU 29.11, average BOW recall 6.87. With the CKG: 45.14 and 22.34 (Fig. 7(a), p. 8).
- On 50 real post-deployment incidents, the SRE judged a close match in 28 (mean rank 3.07) and judged the remaining 22 as novel with previously unknown root causes (p. 9).
- 50 hand-made queries: all top-10 results matched at least one clause (p. 8).
- Knowledge drift is handled only by notifying users when a result comes from a substantially old incident; left as future work (p. 9).
- Deployed in production as a pilot study with SREs (p. 8).

## Quotable sentences

> "A repeated incident is one with similar symptom, root cause and resolution as any past incident. We quantitatively define extent of repeatedness as the maximum obtainable Word-Overlap of the concatenation of these three fields, when compared with all past incidents." (p. 3)

> "The performance is hence limited by the fact that around only 6% of incidents have atleast 50% word overlap in terms of Symptom, Root Cause and Resolution (from Fig. 2) and 4% incidents are almost identical repeats." (p. 8)

> "There being no gold standard of search result set, our metrics are precision-based." (p. 7)

> "This shows that evaluation over raw PRB investigation documents is meaningless as most of them often contain identical or near-identical template of wordings and common generic details" (p. 8)

> "in 28 out of 50 instances, the root cause predicted by the Retrieval based RCA pipeline of ICA closely matches the true root cause, with the mean rank of the closest matching root-cause being 3.07." (p. 9)

> "The SRE judged that the remaining 22 incidents were indeed novel with previously unknown root causes." (p. 9)

> "Also since historical knowledge can potentially suffer from knowledge drift and become obsolete." (p. 9)

> "our ICA engine is in fact quite effective for improving incident management at least for repeated incidents." (p. 10)

Spacing in these quotes is restored by me; the extracted text has many words run together. Check against the PDF before pasting into the paper.

## Methodology weaknesses and things glossed over

- **No time order in the benchmark.** Leave-one-out over all 2000 PRBs (p. 6). Incidents that happened after the target are in the search pool and in the graph. A real system only sees the past. The benchmark numbers are therefore optimistic. Only the 50-incident case study is naturally time-ordered.
- **Likely leakage in the CKG result (my reading, not stated by the authors).** Three things point the same way: (1) the cluster graph over all symptoms and root causes is "completely known" at inference (p. 5), so the target incident's own true root cause is a node the model can pick; (2) the noisy training edges are built from true symptom to root cause edges through one-hop neighbours (p. 5), so they carry information about held-out true edges; (3) in the Noisy Edge setup the test set is all 2000 PRBs (p. 7). The +16 BLEU from the CKG may partly be the model finding its way back to the target's own root cause text. The paper does not test this (for example by removing the target's nodes from the graph).
- **Ground truth is model output.** The "true" root cause in Fig. 7 is the QA model's extracted span, which humans found exactly right only 79% of the time (p. 6).
- **Metrics do not measure correctness.** BLEU-4 and bag-of-words recall on spans of about 6 words (Table 1) reward shared vocabulary. Two different root causes on the same component share words. No Hit@k, MRR or any "is it right" judgment on the benchmark.
- **No baseline that isolates the value of past investigations.** There is no "SRE without the tool" arm, no time-to-resolve measurement, no RCA from telemetry alone to compare with. Random search is reported for only two rows (document and subject) and not for root cause or resolution. A simple "most frequent root cause for this symptom cluster" baseline is missing, and with one symptom cluster covering 20.65% of incidents (p. 7) it could be strong.
- **Human evaluation is thin.** Number of annotators, how they were chosen, whether items were double-judged, and agreement are all missing (p. 6, p. 8, p. 9). The case-study text says "the SRE", which may mean one person. The match criterion is "closely matches" with no rubric, and Table 3 shows loose matches. The SRE doing the judging may be the one who used the tool. No blinding.
- **The two recurrence numbers do not fit together and this is not discussed.** By word overlap, about 6% of incidents are repeats (p. 8). In the case study, 28 of 50 = 56% had a close match and only 44% were novel (p. 9). Either word overlap badly under-counts real repeats, or the SRE's "match" is much looser than a repeat, or the 50 incidents were not a random sample. How the 50 were selected is not stated.
- **No analysis of harm.** For the 22 novel incidents the system still showed a top-10 list of root causes. Nothing is said about whether these wrong suggestions cost SRE time or pointed them the wrong way. There is no abstain option and no confidence threshold. For the 28 matches, the other 9 suggestions per incident were also wrong by definition.
- **Symptom is assumed given.** The system needs a short text symptom produced by separate hand-made workflows from KPIs (p. 3, p. 8). Quality of that step is not evaluated, and the whole pipeline depends on it.
- **"Causal" is a label, not a method.** Edges are document co-occurrence of extracted spans.
- **Clustering quality is not measured.** 60 symptom clusters "well-separated" by eye in t-SNE (p. 6). Elbow and silhouette are named but no values are given.
- **No reproducibility.** Private data, no code, no hyperparameters, no seeds, no variance. The "x%" sweep is shown only as plots.
- **Deployment is a claim without numbers.** No users, duration, adoption, latency or cost.
- **Weak related work.** One paragraph. Earlier similar-incident work that is in their own reference list ([8] Ding et al. 2014) is not compared with.
- **Generality asserted only.** One company, one document format.

## Open questions the paper leaves

- How often does a new incident really have a useful earlier one: 6% (word overlap) or 56% (SRE judgment)? What definition of "repeat" predicts that retrieval helps? We could measure this on public benchmarks with fault ground truth, where "same fault type on same service" is known exactly.
- What happens on the novel incidents (44% in their case study)? Do retrieved root causes mislead the engineer or a downstream RCA model? This is exactly our framing (a). The paper gives no data.
- Does showing past investigations reduce time to root cause? They say "in future". Nobody measured it here.
- How much do results drop under a strict time split (only earlier incidents visible)? We can answer this directly, and we should report both splits to show the size of the gap.
- How much of the CKG gain survives when the target incident's own nodes are removed from the graph? Only the authors can answer for their data, but we can run the same check on any graph-style memory of ours.
- When does old knowledge become wrong (knowledge drift)? They only show an age warning. A study of retrieval usefulness against the age of the retrieved incident is open. Feasible for us if our Jira corpus has dates.
- Would the result hold if the query were telemetry (logs, metrics, traces) and not a hand-made symptom phrase? The paper leaves the multimodal case as future work (p. 2, p. 10). Our synthetic telemetry datasets address this.
- Are BLEU and word overlap valid for judging retrieved incidents at all? Their own random baseline (41.0 on documents, p. 8) says no for whole documents. This supports a benchmark-validity study (framing b).

## How we can use it

- **Related-work sentence (draft):** "Saha and Hoi (2022) mine 2000 private incident investigation reports at Salesforce into a symptom to root cause knowledge graph and retrieve from it for new incidents; in a pilot on 50 real incidents an SRE judged a retrieved root cause to match in 28 cases, while the remaining 22 were novel. The authors note that such retrieval is only meaningful for repeated incidents, which by their word-overlap measure are around 6% of the corpus, and they do not study what the retrieved knowledge does on the novel cases."
- **Method to borrow:**
  - Their repeatedness measure (max overlap of symptom + root cause + resolution against earlier incidents, p. 3) is a simple, explainable recurrence statistic. We can report the same curve for our corpora, next to a ground-truth-based one.
  - The random-retrieval baseline as a floor for every text-overlap metric (p. 8). It showed that their document-level metric was meaningless. We should print a random floor next to each of our metrics.
  - The "residual set" check (remove hits also found by the other retriever, then rescore, p. 8) is a cheap way to show two retrievers find different useful items.
  - Splitting case-study results into "matched" and "novel" (p. 9). We can do the same split but also score what happens downstream in each group.
- **Compare with our results:** No number is directly comparable. Their data is private and their metrics are BLEU / word recall, not Hit@k. The only like-for-like item is the case-study rate: a match in the top-10 for 28 of 50 incidents (56%), judged leniently by an SRE. State clearly that this is not Hit@10 against a fixed ground truth.
- **Weakness or reviewer comment of ours it helps fix:**
  - **N.1 (novelty):** this paper shows the retrieve-past-incidents idea was already deployed in 2022, so plain retrieval is not new. It also shows the gap: nobody measured when the retrieved knowledge helps and when it hurts, and the authors admit it only works for repeats. That gap supports framing (a).
  - **R1.5 (incident-level systems):** a concrete incident-level system to cite and position against. Honest statement for the paper: we cannot run it (no code, no data), so the comparison is at design level: symptom-only text query, co-occurrence graph, no telemetry, no time split.
  - **R1.10 (usefulness, human judgment):** an example of the common standard in this area: one unstated number of SREs, no rubric, no agreement, 50 incidents, lenient matching. We can cite it to argue that human "usefulness" judgments in prior work are weak, and that an outcome-based test (does downstream RCA accuracy change, against fault ground truth) is a stronger design. It also supports framing (b).
  - Also touches **R1.1** for the same reason, and **R3.1 / R3.12** as a negative example (single run, no variance reported).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only. The system does not read logs, metrics or traces. The symptom is a short phrase produced by separate KPI workflows (p. 3, p. 8), and the investigations it mines only quote telemetry evidence as text (p. 1-2). The authors name a multimodal RCA engine over logs, traces and time series as future work (p. 2, p. 10). Two small points of interest for the thesis: many of the real root causes in Table 3 are performance problems (IO waits, disk IOPS limits, high latency from concurrent requests, p. 9), so past-incident text is a possible source of hypotheses for a tracing agent to confirm or reject with real measurements; and the paper predates LLM agents, so none of it is agentic.

## To verify

- Page range in the ICSE-SEIP '22 proceedings. Not printed in this file; left empty in BibTeX.
- arXiv id 2204.11598 comes from the task hint. It is not printed in the extracted text.
- Fig. 7(a) values were recovered from extracted text where columns can shift. Check each cell against the PDF, in particular the row "Summary BLEU" (symbolic average 32.65 is the same value as Topics BLEU neural average 32.65, which may be a coincidence or an extraction slip).
- Fig. 2 (recurrence timeline, severity, resolution time), Fig. 7(b) and 7(c) (performance vs training share) are plots that the text extraction dropped. Read the plotted values from the PDF if we want to cite them. Check in particular the overlap thresholds used in Fig. 2(a) and whether the 6% / 4% figures can be read off it.
- Figs. 1, 3, 4, 5, 8 are not recoverable from text.
- Table 3 text is run together in the extraction (words without spaces). The ranks are clear; check wording of the true and predicted root causes before quoting.
- All quotes: spacing was restored by hand. Confirm wording in the PDF.
- Whether "the SRE" in the case study means one person or several (p. 9). The text does not say.
- Table 2 summary counts add to 524 of 525. Check the PDF for a missed cell.
