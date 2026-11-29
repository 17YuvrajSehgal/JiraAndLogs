# DiLink: Dependency Aware Incident Linking in Large Cloud Systems

## Citation

- **APA:** Ghosh, S., Grover, K., Wong, J., Bansal, C., Namineni, R., Verma, M., & Rajmohan, S. (2024). Dependency aware incident linking in large cloud systems. {venue, pages and DOI not printed in the file we read. See "To verify".}
- **In-text:** (Ghosh et al., 2024)
- **PDF:** `referenced-research-papers/Ghosh_2024_DiLink.pdf`
- **Version:** preprint (arXiv version, 11 pages). The file has no venue header, no DOI and no arXiv stamp in the extracted text. Page numbers below are those of this 11-page file and will differ from the published version.
- **Cite key:** ghosh2024dilink

```bibtex
@inproceedings{ghosh2024dilink,
  author    = {Ghosh, Supriyo and Grover, Karish and Wong, Jimmy and Bansal, Chetan and Namineni, Rakesh and Verma, Mohit and Rajmohan, Saravan},
  title     = {Dependency Aware Incident Linking in Large Cloud Systems},
  booktitle = {},
  year      = {2024},
  pages     = {},
  doi       = {}
}
```

Fields left empty on purpose. The search hint says: WWW 2024 Companion, DOI 10.1145/3589335.3648311, arXiv 2403.18639. None of these three is printed in the text we read, so they are not confirmed. The year 2024 also comes from the hint and the file name, not from the text (the newest reference in the paper is dated 2024, p. 10, which fits).

## Why it matters for our paper (2-4 lines)

DiLink is an incident-level system from Microsoft that decides if two incidents are linked. It is one of the "incident-level systems" a reviewer asked us to compare with (R1.5). It is also a clear example of how this line of work is evaluated: pairwise classification on a balanced set with random negatives, on private data, with no measure of whether the links help engineers. That makes it useful for the literature section and for framing (b), the evaluation-validity study. It does not do what ARISE does (retrieve old resolved incidents from a long history), which helps the novelty argument (N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method paper with an industrial (near-)deployment description |
| Data source | Microsoft internal incident management portal (IcM). Private. Not released, and the trained model is not released either (p. 8, footnote 1) |
| Scope (country, system, domain) | 5 Microsoft workloads: Exchange, EOP, Outlook, Skype-Teams, IC3. 610 services (pp. 2, 6) |
| Period | Incidents: Jan 1, 2022 to Jan 1, 2023 (p. 3). Train: Jan 1 to Sep 30, 2022. Test: last 3 months of 2022 (p. 6). Dependency graph uses incident links from Jan 1, 2021 to Sep 30, 2022 (p. 6) |
| Sample size (N, unit) | More than 1 million training triplets (p. 2). 5 test sets of about 40,000 incident pairs each (p. 7). Number of incidents and number of true links: not reported |
| Main method | Siamese network with triplet loss. Text branch (TF-IDF then LSTM) plus graph branch (node2vec then GCN / GAT / GraphSAGE on a 3-hop service sub-graph). Text embeddings are rotated into the graph space with Orthogonal Procrustes, then concatenated (pp. 4-6) |
| Evaluation (metric, baseline) | Precision, recall, F1, accuracy on pair classification. Baselines: text-only, plain concatenation, LiDAR (re-implemented) (pp. 6-7) |
| Main finding (one line, with number) | DiLink-GAT F1 0.963 ± 0.006 vs text-only baseline 0.825 and LiDAR 0.834 (p. 7, Table 2) |

## Section-by-section notes

Note on the source: the text extraction dropped many spaces between words and dropped all figures. Quotes below have the spaces put back; the words are unchanged.

### Abstract (p. 1)

- Problem: one incident can cause more failures in dependent services (cascades). Engineers look at these related incidents "in silos", which costs manual work and raises time-to-mitigate.
- Claim: existing linking methods use only text and context fields (title, description, severity, impacted components) and ignore the dependencies between services.
- Proposal: DiLink uses text plus a service dependency graph, and aligns the two embeddings with Orthogonal Procrustes.
- Headline: F1 of 0.96, "14% gain over current state-of-the-art methods", on real incidents from 5 Microsoft workloads.
- Deployment status is stated carefully: they are "in the process of deploying" across 610 services. So it is not yet deployed when the paper was written.

### 1. Introduction (pp. 1-2)

- Motivation is cost of downtime (one hour of Amazon downtime on a major shopping day is about US$100 million, cited from a news article, p. 1) and "alert storms", where many alerts from different services arrive in a short time because of cascades.
- Two separate cases are named: related incidents that should be grouped, and independent faults that happen at the same time and must be handled separately. The model has to tell them apart.
- They also claim linking can give engineers "relevant clues and evidence to check the root causes of the incidents quickly" (p. 1). This is a claim only. Nothing in the paper measures it.
- They separate two tasks (p. 1): incident aggregation clusters incidents caused by the same failure; incident linking decides if two incidents are similar, where similar means "related, duplicate or responsible".
- Prior work named: LinkCM (Gu et al., links customer incidents to monitor incidents with transfer learning) and LiDAR (Chen et al., computes text similarity and component-graph similarity separately and mixes them with a convex combination).
- Four research questions (p. 1): (1) does adding dependency graph data to text improve linking accuracy; (2) how to combine the two kinds of data well; (3) how accuracy differs for within-service, cross-service and cross-workload pairs; (4) how the completeness of the dependency graph affects accuracy.
- Setup summary (p. 2): graph of 610 nodes and more than 5,500 edges; each service gets a sub-graph of its 3-hop neighbours; more than 1 million triplets built from 9 months of 2022 data; test on the last 3 months of 2022.
- Three contributions listed (p. 2): the study of graph plus text, the Procrustes alignment, and the F1 above 0.96 result with a deployment in progress.

### 2. Background (pp. 2-4)

**2.1 Incident management (p. 2).** All Microsoft production incidents are recorded in IcM. Four stages: detection, triaging, diagnosis, mitigation. Monitor-reported incidents (MRIs) come from automated watchdogs. Customer-reported incidents (CRIs) come from customers. The study looks mainly at links between MRIs. Important detail for ground truth: in the diagnosis stage, "When required, the OCEs manually identify similar incidents based on diagnosis information and log the linking information in IcM" (p. 2). So links are created by hand, during diagnosis, only when an engineer thinks it is needed.

**2.2 Incidents considered (pp. 2-3).** Five workloads: Exchange (more than 400 million users), EOP (spam and malware filtering for Exchange), Outlook (front end of Exchange), Skype-Teams (more than 250 million users), IC3 (back end of Skype-Teams). So the five workloads are strongly coupled in two groups. Only MRIs are used, which are 97.7% of all reported incidents (p. 3). Period: Jan 1, 2022 to Jan 1, 2023. Severity runs from 1 to 4; severity 4 is removed because those incidents are "usually noisy and transient" (p. 3). Figure 2 shows the severity distribution, but its content is lost in the extraction.

**2.3 Incident linking (pp. 3-4).** This is the task definition. Link types, all created manually by on-call engineers (OCEs):
- Duplicate: two incidents come from the same failure of the same component. Often several monitors watch the same health metric and each files an incident. The "parent" is the one reported and investigated earlier (p. 3).
- Related: the two incidents look different but are triggered by a common fault. Neither is a duplicate and neither causes the other (p. 3).
- Responsible: one incident causes the other through a cascade across dependent services. Example: a database problem in one region causes anomalies in the products that use that database (p. 3). These are said to be the hardest, because the text of the two incidents can look unrelated.
- A second axis is where the pair comes from: same team, different teams in the same workload ("cross-team"), or different workloads ("cross-workload") (p. 3). The paper cares most about the cross cases, because text similarity is low there.
- Table 1 (p. 4) gives one example pair for each.
- Figure 3 (p. 3): median time-to-mitigate (TTM) for linked MRIs vs all incidents, per workload and severity, normalized so the median TTM of all incidents is 1. The text says TTM for linked incidents is "typically higher" (p. 4). The authors explain this by the time needed to link by hand and by siloed investigation. The exact values are not recoverable from the extraction.
- Important: the three link types are defined here but never used again. The model predicts one binary label (linked or not). Results are not split by link type.

### 3. Methodology (pp. 4-6)

**3.1 Overview (p. 4).** Inputs per incident: text (title, topology), categorical fields (monitor ID, failure type, owning team ID), and the dependency sub-graph of the owning service. Two modules make two embeddings. Text embeddings are projected into the graph space, concatenated with the graph embedding, and passed through linear layers with ReLU. The final embedding is used to score similarity between two incidents.

**3.2 Text (p. 4).** Title and topology (region, machine name, datacenter, device group, deployment ring, impacted service) go through a TF-IDF vectorizer, then an LSTM layer, then dropout. The three categorical features go through TF-IDF and a fully connected layer. The outputs are concatenated and projected by a linear layer. Note that no pretrained language model is used. Note also that the incident description, discussion and resolution text are not used; only title and structured fields.

**3.3 Dependency graph (pp. 4-5).**
- Construction: start from Microsoft's dependency tracking system (DTS), which holds shared subscriptions, shared resources and DNS logs of service communication. This gives a partial graph. Then add edges from historical incident links: for each related link, add an edge from the owning service of the parent incident to the owning service of the child incident (p. 5). Final graph: 610 nodes, more than 5,500 edges.
- Encoding: for each owning service, take the sub-graph of nodes within 3 hops (incoming and outgoing edges). Encode with node2vec (walk length 20, 100 walks), then a graph network: GCN, GAT or GraphSAGE (p. 5).
- What this means: the graph feature is a function of the owning service only. Two incidents from the same service get exactly the same graph embedding. And part of the graph is built from the same kind of label the model must predict.

**3.4 Alignment (p. 6).** Let S be the text embeddings and G the graph embeddings for a batch. Compute M = SᵀG, find the nearest orthogonal matrix R by SVD, and use SR as the projected text embedding. Then concatenate with G. In simple terms: rotate the text space so it lines up with the graph space before joining them. The authors say plain concatenation works badly because the two spaces are "misaligned".

**3.5 Training (p. 6).** Siamese network, triplet loss: max(d(anchor, positive) - d(anchor, negative) + margin, 0). Triplets are anchor, a linked incident, and a not-linked incident.

**3.6 Online prediction (p. 6).** When a new incident arrives, fetch all incidents from a lookback window Δt, score each pair, and call a pair linked if the score passes a tuned threshold. The text here says "if the similarity score is less than a pre-defined tuned threshold value, then we classify it as a linked incidents" (p. 6); Section 5 says the same thing in terms of "embedding distances" (p. 8). So the score is a distance.

### 4. Empirical analysis (pp. 6-8)

**4.1.1 Dataset (p. 6).**
- All incidents and links of 2022 from the 5 workloads, 610 services.
- Split is by time: "based on the reporting time of incident links". Train is Jan 1 to Sep 30, 2022. Test is the remaining 3 months.
- Most linked pairs are within one service. So they downsample same-service positive pairs and prioritize cross-service and cross-workload pairs. The sampling rates are not given. So the test set does not follow the real mix of link kinds.
- Negatives: for each positive pair, one negative is generated, an incident not linked to the anchor and reported within a 4-hour lookback window. So the data is balanced 1 positive to 1 negative. The threats section says the negatives are picked randomly from that 4-hour pool (p. 10).
- The dependency graph uses all incident links from Jan 1, 2021 to Sep 30, 2022. It stops at the end of the training period, so test-period links are not put in the graph.

**4.1.2 Parameters (p. 6).** 3-hop sub-graphs; node2vec dimension 32, walk length 20, 100 walks; batch size 200; 20 epochs; 2 LSTM layers with 16 hidden nodes; dropout 0.3; grid search on learning rate and embedding sizes. Hardware: Azure cluster, 4 nodes, each with a 24-core Xeon E5-2690 v3, 224 GB memory, one NVIDIA Tesla K80. About 27 hours for 20 epochs. It is not said which data the grid search was tuned on (no validation split is described).

**4.1.3 Methods (pp. 6-7).**
- Baseline: text and categorical embeddings only.
- Concatenation: text plus graph embeddings joined with no alignment.
- LiDAR: the authors' own version. Two Siamese networks (text, sub-graph), scores combined with a convex combination, "e.g., equal weights on both scores" (pp. 6-7). It is not the original LiDAR code and the weight is not tuned as far as the text says.
- DiLink-GCN, DiLink-GAT, DiLink-GSAGE: Procrustes alignment with one of three graph networks.

**4.2 Results (pp. 7-8).**
- Metrics: precision, recall, F1, accuracy for binary pair classification (p. 7).
- Uncertainty: "we generated 5 test dataset each having around 40,000 incident pairs" and report mean and standard deviation over them (p. 7). How the 5 sets differ is not explained. The ± values measure variation between test samples, not between training runs.
- RQ1 (p. 7): Concatenation is worse than text-only (F1 down 2 points, accuracy down more than 3 points). LiDAR is only a little better than text-only. DiLink-GCN is 12 points F1 and 13 points accuracy above the baseline. DiLink-GAT is best overall: about 20, 6, 14 and 15 points better in precision, recall, F1 and accuracy than the baseline.
- RQ3 (pp. 7-8): DiLink beats all baselines in every group. Within service, DiLink-GAT is best. Cross service, GSAGE has 2 points higher accuracy than GAT but GAT has the best F1. Cross workload, GSAGE is best, about 1 point F1 above GAT.
- RQ4 (p. 8, Figure 5a): they keep a random P% of edges. At P = 0% the sub-graph is one isolated node and F1 is "at par with baseline". At P = 100% F1 is 0.96. In between, performance drops as edges are removed. Values for the middle points are not recoverable from the extraction.

**4.2.1 Parameter sensitivity (p. 8).** Embedding size varied from 8 to 64; 32 is best (Figure 5b). Number of hops N varied from 0 to 5; N = 3 is the chosen trade-off (Figure 5c). With N = 0 the sub-graph is one node; with large N the sub-graph approaches the whole graph and local information is lost. Exact values not recoverable.

### 5. Real-world deployment (pp. 8-9)

- Status: "we are currently in the final stage of deploying the DiLink model across 610 services from 5 workloads" (p. 8). No online numbers are reported.
- They state that no public dataset with incident metadata and a service dependency graph exists, and that they cannot release their data or model (p. 8 and footnote 1).
- Pipeline: model served as an Azure Machine Learning endpoint on AKS. For each new incident, get text from IcM, send it with the owning team's sub-graph to the endpoint, store the embedding, and run a Kusto query to compute distances to all incidents created in the last Δt (p. 8).
- Δt is set to the 90th percentile of the creation-time difference between historically linked pairs, "which is 4 hours" (p. 8). So 90% of linked pairs are created within 4 hours of each other.
- Three IcM workflows (p. 9): collect incident data on creation; build the payload; call the endpoint and send suggestions.
- Suggestions reach engineers through the IcM discussion section, email and a Teams chatbot. Each suggestion shows title, owning team, creation-time difference and model confidence, with accept and reject buttons. Accept stores the link and counts as a true positive. Reject counts as a false positive and asks for a short reason, to improve the model later (p. 9).
- No accept or reject counts, no acceptance rate and no TTM change are reported. Figures 6 and 7 (pipeline, example suggestion) are lost in the extraction.

### 6. Lessons learned and threats (pp. 9-10)

- Lessons: text and dependency structure both carry information; the graph from service metadata is incomplete and adding edges from historical incident links "greatly improve the performance" (p. 9); the number of hops matters; alignment is needed before concatenation.
- Threats they admit:
  - Positive labels are given by OCEs and may be noisy. They argue the risk is small because OCEs have domain knowledge and links "are usually validated by multiple OCEs" (pp. 9-10). No agreement figure or audit is given.
  - Missing links: busy OCEs may not add all links, "so our negative samples could be noisy as well". Their answer is to pick negatives randomly from incidents within a 4-hour window (p. 10).
  - Only 5 workloads; results may not hold for other Microsoft services or other clouds (p. 10).
  - Only monitor-reported incidents; results may not hold for customer-reported incidents (p. 10).

### 7. Related work (p. 10)

- 7.1 Incident management: triage (mis-triage can delay mitigation up to 10X, citing Chen et al. 2019; DeepTriage), diagnosis, LLM-based root-cause work. They say linking "would help accelerate all the phases of the incident life-cycle" (p. 10), for example by helping find the right team. Again a claim with no test.
- Linking work: they say "There has been limited work" on incident linking and cite three papers, LinkCM and LiDAR among them (p. 10).
- 7.2 Duplicate bug detection: they call it the closest prior work (Sun et al., Hindle and Onuczko, Zhou and Zhang) and say their notion of a link is "more abstract and context dependent" than a duplicate bug report (p. 10).

### 8. Conclusion (p. 10)

Restates the result. Two future-work items: (1) test DiLink for links between customer-reported and monitor-reported incidents; (2) extend the model to other tasks "such as triaging and root causing of incidents".

### Appendices

None. Page 11 is references only.

## Tables and figures explained

**Table 1 (p. 4). Example linked pairs.** One pair per kind: within-team duplicate (endpoint anomaly and connectivity degradation for the same workload and location), cross-team related (CPU or memory overload and a routing problem in the same country and region), cross-workload responsible (calendar view in Workload-4 unhealthy, directory availability in Workload-1 dropped). It shows that only titles are compared, and that the cross-workload titles share almost no words.

**Table 2 (p. 7). Main results.** Mean ± standard deviation over 5 test sets of about 40,000 pairs.

| Group | Model | Precision | Recall | F1 | Accuracy |
| --- | --- | --- | --- | --- | --- |
| Overall | Baseline | 0.765 ± 0.001 | 0.896 ± 0.0002 | 0.825 ± 0.0007 | 0.81 ± 0.0008 |
| Overall | Concatenation | 0.72 ± 0.002 | 0.908 ± 0.0002 | 0.803 ± 0.001 | 0.777 ± 0.002 |
| Overall | LiDAR | 0.737 ± 0.001 | 0.961 ± 0.0001 | 0.834 ± 0.001 | 0.81 ± 0.001 |
| Overall | DiLink-GCN | 0.93 ± 0.007 | 0.95 ± 0.008 | 0.94 ± 0.006 | 0.94 ± 0.007 |
| Overall | DiLink-GSAGE | 0.94 ± 0.023 | 0.956 ± 0.001 | 0.948 ± 0.01 | 0.947 ± 0.013 |
| Overall | DiLink-GAT | 0.968 ± 0.013 | 0.959 ± 0.002 | 0.963 ± 0.006 | 0.963 ± 0.006 |
| Within service | Baseline | 0.59 ± 0.004 | 0.98 ± 0.0002 | 0.736 ± 0.003 | 0.615 ± 0.005 |
| Within service | Concatenation | 0.595 ± 0.006 | 0.94 ± 0.0004 | 0.728 ± 0.005 | 0.617 ± 0.005 |
| Within service | LiDAR | 0.574 ± 0.008 | 0.973 ± 0.0005 | 0.722 ± 0.006 | 0.588 ± 0.007 |
| Within service | DiLink-GCN | 0.96 ± 0.008 | 0.978 ± 0.01 | 0.97 ± 0.01 | 0.967 ± 0.01 |
| Within service | DiLink-GSAGE | 0.93 ± 0.034 | 0.998 ± 0.001 | 0.962 ± 0.019 | 0.956 ± 0.02 |
| Within service | DiLink-GAT | 0.978 ± 0.012 | 0.978 ± 0.004 | 0.978 ± 0.005 | 0.976 ± 0.005 |
| Cross service | Baseline | 0.793 ± 0.001 | 0.91 ± 0.0003 | 0.847 ± 0.0006 | 0.836 ± 0.0005 |
| Cross service | Concatenation | 0.732 ± 0.002 | 0.927 ± 0.0002 | 0.818 ± 0.001 | 0.794 ± 0.002 |
| Cross service | LiDAR | 0.76 ± 0.001 | 0.976 ± 0.0001 | 0.854 ± 0.0006 | 0.834 ± 0.0006 |
| Cross service | DiLink-GCN | 0.927 ± 0.007 | 0.944 ± 0.007 | 0.935 ± 0.006 | 0.935 ± 0.006 |
| Cross service | DiLink-GSAGE | 0.94 ± 0.022 | 0.949 ± 0.001 | 0.945 ± 0.012 | 0.945 ± 0.012 |
| Cross service | DiLink-GAT | 0.97 ± 0.013 | 0.956 ± 0.002 | 0.963 ± 0.006 | 0.927 ± 0.007 |
| Cross workload | Baseline | 0.834 ± 0.013 | 0.672 ± 0.0005 | 0.745 ± 0.005 | 0.787 ± 0.003 |
| Cross workload | Concatenation | 0.83 ± 0.001 | 0.697 ± 0.001 | 0.757 ± 0.004 | 0.795 ± 0.003 |
| Cross workload | LiDAR | 0.796 ± 0.007 | 0.809 ± 0.0008 | 0.803 ± 0.003 | 0.819 ± 0.004 |
| Cross workload | DiLink-GCN | 0.93 ± 0.01 | 0.967 ± 0.01 | 0.947 ± 0.01 | 0.95 ± 0.01 |
| Cross workload | DiLink-GSAGE | 0.939 ± 0.02 | 0.97 ± 0.003 | 0.955 ± 0.012 | 0.958 ± 0.011 |
| Cross workload | DiLink-GAT | 0.937 ± 0.016 | 0.955 ± 0.001 | 0.946 ± 0.008 | 0.95 ± 0.008 |

What the numbers mean:
- The "14% gain" is in absolute points over the text-only Baseline: 0.963 minus 0.825 is 0.138. Against LiDAR, which is the real prior method, the gap is 0.963 minus 0.834, about 0.13. So "14% over state-of-the-art" (abstract) is a little loose: it is 14 points over their own text-only model and 13 points over their own LiDAR version.
- The data is balanced (one negative per positive), so a model that always says "linked" gets 0.50 accuracy and 0.50 precision. Within service, the text-only Baseline has precision 0.59 and recall 0.98, accuracy 0.615. That is close to saying "linked" for almost everything. It means that text alone cannot separate a linked pair from a random same-window incident for same-service anchors, which is surprising if negatives come from other services. This is a sign that the text model is weak or that negative sampling has some property we are not told about.
- The gain comes mostly from precision (0.765 to 0.968 overall), not recall. The graph feature removes false positives.
- Within service is where DiLink gains the most (F1 0.736 to 0.978, 24 points). But the graph embedding depends only on the owning service, so two incidents of the same service have the same graph embedding. The graph cannot tell two same-service incidents apart. A gain this large can then only come from the negative: if the random negative comes from another service, the model can learn "same sub-graph means linked". The paper does not say which service the negatives come from.
- Cross workload is where the text baseline has the lowest recall (0.672). It misses about one third of true links because the texts look different. DiLink raises recall to 0.955-0.97. This is the paper's most believable gain and matches its motivation.
- One odd cell: DiLink-GAT cross service has F1 0.963 but accuracy 0.927. On a balanced set with precision 0.97 and recall 0.956, accuracy should be about 0.96. Either the cross-service set is not balanced or the cell is a typo. The text repeats it (GSAGE beats GAT by 2 points accuracy, p. 8), so the authors did read it as real.
- The ± values are very small for the baselines (for example 0.0002 on recall) and 10 to 100 times larger for DiLink (up to 0.034). If all models were scored on the same 5 test sets, this difference is hard to explain. It suggests the DiLink spread includes something else, perhaps training runs. Not explained.
- No significance test. With gaps of 13 points and spreads below 0.03 the ranking DiLink above baselines is safe. The ranking among the three DiLink variants is not: their differences (about 1 to 2 points) are inside the reported spread.

**Figure 2 (p. 3).** Severity distribution of incidents. Content not recoverable.

**Figure 3 (p. 3).** Normalized median TTM, linked vs all incidents, per workload and severity, log scale. The text says linked incidents typically take longer (p. 4). Values not recoverable. Note this is a correlation: linked incidents are likely larger outages, which take longer anyway. It does not show that linking by hand causes the delay, and it does not show that automatic linking would cut it.

**Figure 4 (p. 5).** Architecture diagram. Not recoverable, but Section 3 describes it fully.

**Figure 5 (p. 8).** (a) metrics vs share of graph edges kept, P = 0% to 100%; (b) metrics vs graph embedding size, 8 to 64; (c) metrics vs hops, 0 to 5. Only the end points are stated in text: P = 0% gives F1 equal to the text baseline, P = 100% gives 0.96, size 32 and N = 3 are best. Figure 5a is a useful sanity check: with no graph, DiLink falls back to the baseline, so the whole gain is from the graph.

**Figures 6 and 7 (p. 9).** Inference pipeline and an example of link suggestions in IcM. Not recoverable.

## Key findings to cite (with page numbers)

- Incident links in Microsoft's IcM are created manually by on-call engineers and are of three types: duplicate, related, responsible (p. 3).
- Only monitor-reported incidents are studied; they are 97.7% of all reported incidents (p. 3).
- The dependency graph has 610 service nodes and more than 5,500 edges, built from service metadata plus historical incident links (pp. 2, 5).
- Training uses more than 1 million triplets from the first 9 months of 2022; testing uses the last 3 months (p. 2, p. 6).
- One negative per positive, chosen from incidents reported within a 4-hour lookback window (p. 6), picked randomly (p. 10).
- Most linked incidents come from the same service; same-service positives are downsampled (p. 6).
- DiLink-GAT overall: precision 0.968, recall 0.959, F1 0.963, accuracy 0.963 (p. 7, Table 2).
- Text-only baseline overall F1 0.825; LiDAR 0.834; plain concatenation 0.803, which is worse than text only (p. 7, Table 2).
- Cross-workload recall of the text-only baseline is 0.672, against 0.955 to 0.97 for DiLink (p. 7, Table 2).
- With all graph edges removed, DiLink's F1 is at par with the text-only baseline (p. 8).
- The 90th percentile of the creation-time gap between historically linked incidents is 4 hours (p. 8).
- Median TTM of linked incidents is typically higher than that of all incidents (p. 4, Figure 3; values not readable).
- Training takes about 27 hours for 20 epochs on a 4-node cluster with Tesla K80 GPUs (p. 6).
- No public dataset with incident metadata and a service dependency graph exists, and the authors release neither data nor model (p. 8, footnote 1).
- The system was in the "final stage of deploying" at writing time; no online results are given (p. 8).

## Quotable sentences

Spaces between words were restored; the extraction had removed them.

> "While the goal for incident aggregation is to cluster incidents caused by the same failure, incident linking determines whether two incidents are similar (related, duplicate or responsible)." (p. 1)

> "When required, the OCEs manually identify similar incidents based on diagnosis information and log the linking information in IcM." (p. 2)

> "For each of the positive pair of related incidents, we generate a negative sample (not related to anchor incident) that has reported within 4 hours of lookback time-window." (p. 6)

> "To the best of our knowledge, due to the sensitivity of the problem, no open-source dataset is publicly available with incident metadata and service dependency graph that can be used as benchmark for performance evaluation." (p. 8)

> "We set the value of lookback period Δt to the 90th percentile value of create time difference between pairs of historically linked incidents, which is 4 hours." (p. 8)

> "Due to limited time and high priority incidents, OCEs might miss to add all the positive links, so our negative samples could be noisy as well." (p. 10)

> "As the labels used as ground truth are mostly provided by OCEs, there is a potential risk of positive related links are noisy." (p. 9)

## Methodology weaknesses and things glossed over

- **Balanced test set, unbalanced real use.** The test has one negative per positive. In deployment each new incident is compared with all incidents of the last 4 hours across 610 services (p. 8), where true links are a small share. Precision 0.968 at a 1:1 ratio says little about precision in real use. No ranking metric and no realistic candidate set is reported.
- **Random negatives are easy negatives.** Negatives are random incidents from the same 4-hour window. There are no hard negatives (same service, similar title, not linked) and no engineer-judged negatives. A random incident among 610 services will usually come from an unrelated service.
- **The graph feature may be a shortcut.** The graph embedding depends only on the owning service. The graph includes edges made from past incident links between services. So the model can learn "these two services had linked incidents before" and "same service", which separates positives from random negatives without reading the incident. The huge within-service gain (F1 0.736 to 0.978) fits this reading. The paper has no test that rules it out, for example negatives drawn from the same or a neighbouring service.
- **Graph edges come from the labels.** Incident links from Jan 2021 to Sep 2022 make edges, and the same 2022 links are training positives. The cut at Sep 30 avoids direct test leakage, which is good. But the paper never shows results with the metadata-only graph, so we do not know how much the label-derived edges contribute. Figure 5a removes edges at random, which does not answer this.
- **Positives are also resampled.** Same-service positives are downsampled and cross-service ones prioritized, with no rates given (p. 6). The "Overall" row is then a mix chosen by the authors, not the natural mix.
- **Ground truth quality is asserted, not measured.** Links are added by hand, "when required". The authors admit missing links and noisy positives (pp. 9-10) but give no audit, no agreement number and no estimate of the missing-link rate. Random negative sampling is offered as the fix, but it lowers the chance of a false negative only by making negatives easy.
- **Baselines are weak and home-made.** Text encoder is TF-IDF plus LSTM with 16 hidden nodes; no pretrained language model. LiDAR is re-implemented with equal weights given only as an example. LinkCM is cited but not compared. Only titles and structured fields are used as text.
- **Unclear uncertainty.** Five test sets of about 40,000 pairs, construction not explained. Spread for DiLink is far larger than for baselines with no explanation. No multiple training seeds are mentioned. No significance tests.
- **No validation split described.** Grid search and the decision threshold are tuned, but on which data is not said. If tuned on the test months, results are optimistic.
- **Link types disappear.** Duplicate, related and responsible are defined but results are never split by type. We cannot tell if the model finds cascades or mostly duplicates. The share of each type is not given.
- **Dataset size is not reported.** No count of incidents, of links, or of pairs per group.
- **No usefulness measure.** The claims that linking speeds up root-cause analysis and cuts TTM are not tested. Accept and reject buttons exist but no feedback data is reported. Figure 3 is a correlation only.
- **Not deployed yet.** "Final stage of deploying" (p. 8). No latency, cost or online accuracy.
- **Odd cell in Table 2.** DiLink-GAT cross-service accuracy 0.927 does not fit its precision and recall on a balanced set.
- **Not replicable.** No data, no model, no code mentioned (p. 8).

## Open questions the paper leaves

- How often does a new incident have an earlier linked incident at all? The paper gives no base rate. It only says most links are same-service (p. 6) and 90% of linked pairs are created within 4 hours (p. 8). — We can measure this on our Jira corpus (share of tickets with an earlier linked or duplicate ticket) and report it, which this paper does not.
- Do suggested links help engineers resolve incidents faster or find root cause more often? — This is exactly framing (a): we can test if retrieved incidents help or hurt downstream RCA on public benchmarks with fault ground truth.
- How does the model do with hard negatives or a realistic candidate set? — Framing (b): we can show how much scores drop when negatives are sampled realistically.
- How well does it find links outside the 4-hour window, that is, a similar incident from weeks or months ago? — Out of scope here by design. ARISE covers that long-history case.
- How reliable are engineer-made links as ground truth? — Open. We can at least report agreement or audit numbers on our own labels.
- Which link type is easiest to predict, and does the graph help mainly for cascades ("responsible")? — Not answerable from the paper.
- Would a pretrained text encoder close the gap without any graph? — Not tested. We could show text-only results with modern encoders on our data.
- Does the method work when no service dependency graph exists, or when it must be learned from traces? — Not tested; only random edge removal.

## How we can use it

- **Related-work sentence (draft):** Incident linking work decides whether two concurrent incidents are duplicates, related, or cascade-linked, using incident text and, more recently, service dependency graphs (Ghosh et al., 2024). These systems are evaluated as pair classifiers on private data with randomly sampled negatives inside a short time window, and they do not measure whether a suggested link helps the engineer diagnose the incident.
- **Method to borrow:** (1) The lookback window set from a percentile of the time gap between truly linked pairs. We can report the same statistic for our corpus. (2) Splitting results by "distance" of the pair (within service, cross service, cross workload). (3) The edge-removal ablation as a sanity check that the extra signal is what gives the gain. (4) The accept/reject feedback design as a model for collecting engineer judgments.
- **Compare with our results:** A direct run is not possible. Data, model and code are private, and the method needs a service dependency graph and owning-service labels. The numbers are also not comparable: DiLink is binary pair classification at a 1:1 ratio within 4 hours; ARISE is ranked retrieval over a long history (Hit@k). The closest shared point is their text-only "Baseline", which is a weak one. We should say this plainly and not put their F1 next to our Hit@5.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows that the incident-level linking line of work stops at link accuracy, uses a 4-hour window, and never tests downstream use. Both of our framings sit in that gap.
  - R1.5 (incident-level systems): DiLink is one such system. We can cite it, explain the task difference, and explain why a head-to-head run is not possible (private data, needs a dependency graph).
  - R2.3 (hard negatives judged by engineers): DiLink uses random negatives and admits its negatives may be wrong because engineers miss links (p. 10). This supports the point that negative quality is an open problem in the field, and that engineer-judged or hard negatives are stricter than the common practice.
  - Also relevant to R1.1 / R1.10 (usefulness): even a Microsoft paper with a feedback button reports no usefulness data.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The model uses incident titles, structured ticket fields and a service dependency graph. It uses no logs, metrics, traces or kernel data, and no LLM. Two small points of contact: the dependency graph is partly built from DNS logs of service-to-service communication (p. 4), which is the kind of graph one could also build from distributed traces; and the incidents include "performance degradation" cases (p. 1), but performance is not analysed.

## To verify

- Venue, pages and DOI. The hint says WWW 2024 Companion, DOI 10.1145/3589335.3648311, arXiv 2403.18639. None of this is printed in the extracted text. Check against the publisher page before citing, and fill the BibTeX `booktitle`, `pages`, `doi`.
- Year 2024: taken from the hint and file name, not from the text.
- Figures 2, 3, 4, 5, 6, 7 are lost in the text extraction. In particular, the values in Figure 3 (TTM, linked vs all) and Figure 5 (edge share, embedding size, hops) should be read from the PDF if we want to cite them.
- Table 2 was readable and is copied in full above, but check the cell "DiLink-GAT, Cross service, Accuracy 0.927 ± 0.007" in the PDF, since it does not fit the other cells in its row. Also check which cells are bold (the extraction lost bold marks).
- Quotes had their word spacing restored by hand. Check exact wording against the PDF before using them in the paper.
- Whether the published version reports deployment results that the arXiv version does not.
