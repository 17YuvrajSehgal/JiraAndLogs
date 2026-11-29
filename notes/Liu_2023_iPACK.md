# iPACK: Incident-aware Duplicate Ticket Aggregation for Cloud Systems

## Citation

- **APA:** Liu, J., He, S., Chen, Z., Li, L., Kang, Y., Zhang, X., He, P., Zhang, H., Lin, Q., Xu, Z., Rajmohan, S., Zhang, D., & Lyu, M. R. ({year: to verify}). Incident-aware duplicate ticket aggregation for cloud systems. {venue, pages, DOI: to verify, see "To verify"}.
- **In-text:** (Liu et al., {year to verify; search metadata says 2023})
- **PDF:** `referenced-research-papers/Liu_2023_iPACK.pdf`
- **Version:** preprint (arXiv version, per the task metadata). The text we read has no venue line, no year, no DOI and no proceedings page numbers. All page numbers in these notes are pages of this 13-page file (p. 1-13). They will differ from the ICSE proceedings pages.
- **Cite key:** liu2023ipack

```bibtex
@inproceedings{liu2023ipack,
  author    = {Liu, Jinyang and He, Shilin and Chen, Zhuangbin and Li, Liqun and Kang, Yu and Zhang, Xu and He, Pinjia and Zhang, Hongyu and Lin, Qingwei and Xu, Zhangwei and Rajmohan, Saravan and Zhang, Dongmei and Lyu, Michael R.},
  title     = {Incident-aware Duplicate Ticket Aggregation for Cloud Systems},
  booktitle = {},
  year      = {},
  pages     = {},
  doi       = {}
}
% Hint from search metadata, NOT confirmed by the text we read:
% booktitle = ICSE 2023, year = 2023, doi = 10.1109/icse48619.2023.00193, arXiv 2302.09520
```

## Why it matters for our paper (2–4 lines)

iPACK is an incident-level system from Microsoft Azure that groups customer support tickets by the cloud incident that caused them. It is a useful contrast for related work (R1.5): it works on concurrent tickets inside a 4-hour window and needs live alerts, while we retrieve past resolved incidents. Its main argument, that ticket text alone is not enough to find tickets with the same cause, is a direct challenge to a text-only corpus like our Jira data. Its evaluation also has several gaps (hidden data sizes, random negatives, no variance) that are examples for a benchmark-validity framing.

## At a glance

| Item | Detail |
| --- | --- |
| Type | method (with industrial deployment report) |
| Data source | Private. Production alerts, incidents and customer support tickets from Microsoft Azure (p. 7). Not released because of PII. Code plus "some synthetic data samples" on GitHub (p. 11). |
| Scope (country, system, domain) | Azure cloud platform, three physically isolated regions A, B, C, 81 services (p. 7) |
| Period | 2020/01/01 to 2022/06/01. Train before 2022/01/01, evaluate after (p. 7) |
| Sample size (N, unit) | Hidden. Only "tens of services", "hundreds of incidents", "hundreds of thousands of alerts", "tens of to hundreds of" tickets per incident, per dataset (p. 7). Exact numbers withheld for confidentiality. |
| Main method | 3 steps: (1) parse alert titles into templates ("events") with a modified Drain; (2) GIP: link events that co-occur often (PMI over 4-hour windows), prune noisy events, take connected components as incidents; (3) AIN: neural model that links each ticket to one event. Tickets linked to events in the same graph form one cluster. |
| Evaluation (metric, baseline) | RQ1: pairwise precision / recall / F1 of clusters vs Categorization, iFeedback, LWE, BERT+clustering, LinkCM, LinkCM w/ GIP. RQ2: Acc@1/2/3 of ticket-to-event linking vs LR, SVM, RF, LightGBM, LinkCM. RQ3: ablation of GIP. |
| Main finding (one line, with number) | F1 0.935 / 0.871 / 0.894 on datasets A / B / C, reported as 31.2% / 12.4% / 18.4% above the "second-best" method (p. 8). The gain over the strongest baseline in the table (LinkCM w/ GIP) is smaller: about 20% / 7% / 5% (my calculation from Table III, p. 9). |

## Section-by-section notes

### Abstract (p. 1)

- Problem: customers hit by a cloud incident each file a support ticket. Many tickets are duplicates because they are filed "in a distributed and uncoordinated manner".
- Claim: older work uses text similarity, but duplicate tickets in a cloud can have very different text because of service dependencies.
- Proposal: iPACK joins customer-side data (tickets) with cloud-side data (alerts / incidents).
- Result: F1 0.871 to 0.935 on three Azure datasets, 12.4% to 31.2% above "state-of-the-art methods".

### I. Introduction (p. 1-2)

- What is aggregated: **customer support tickets**, not incidents. A ticket is a text description plus attributes (date, product name). "Duplicate" means "caused by the same incident" (p. 1). This is a wider definition than in bug-report work, where duplicates describe the same symptom.
- Why text similarity fails here (p. 1): (1) customers of the same service see different symptoms depending on their use (VM create vs upgrade vs delete); (2) one incident spreads to other services, so customers of different services write unrelated text.
- Idea: use alerts from monitors. Two relations (p. 2):
  - alert-alert: alerts from the same incident fire close in time. "the correlated alerts caused by most (93%) incidents are fired within four hours" (p. 2).
  - ticket-alert: a ticket can be tied to one responsible alert. "for 92% of customer tickets; the alert system has already fired responsible alerts that cause these tickets before the tickets are submitted" (p. 2).
- Problem is framed as two-stage linking: alert-alert, then ticket-alert. Tickets whose alerts are linked go into one cluster.
- Two challenges (p. 2): alerts are many and noisy; features have very many unique values (high cardinality).
- Contributions (p. 2): first to use alerts for duplicate ticket aggregation; evaluation on three Azure datasets; industrial experience.

### II. Background and Motivating Example (p. 2-4)

- **Alert** (p. 2): fired by a monitor. Fields: alert ID, title (from a template written by engineers), creation time, region, owning service, owning component, severity (low / medium / high), monitor ID.
- **Support ticket** (p. 2): ticket ID, creation time, summary (free text from the customer), region, product name, category (picked by the customer, coarse to fine), plus a long description.
- They use only fields that AWS, GCP and Azure all have, as an argument for generality (p. 2-3). This is an argument only. It is not tested.
- **Alert-alert relation** (p. 3): during diagnosis, on-call engineers "manually mark these alerts" as belonging to an incident. From the 2020/01/01 to 2022/06/01 history: "70% of high-severity incidents affect more than one service" (p. 3), and "the max alert duration of 93% of incidents is within four hours" (p. 3). This 4-hour number is the basis for the window size used later.
- **Ticket-alert relation** (p. 3): "if a ticket is related to a cloud-side issue, the support engineers are required to annotate the responsible alert ID after diagnosis." This is where the labels come from. "around 92% of tickets have responsible alerts fired before customers submit the tickets" (p. 3). Meaning: for most labelled tickets an alert already exists at the time the ticket arrives, so online linking is possible. Note the 92% is computed over tickets that got an alert ID annotated, so tickets with no alert at all are not in the base.
- Table I (p. 3) defines alert, ticket, incident and the two relations.
- **Motivating example** (p. 3-4): July 2021 incident, DiskRP (disk control plane) lost availability at 05:08 UTC. VM, Databricks and Kubernetes were hit. The CSS team got "around four times the number of tickets than usual" and assigned "twice the number of support engineers" (p. 3). Table II lists six tickets and four alerts with unrelated wording.
- Note: the text mentions tickets "t1∼t8" (p. 3) but Table II shows t1 to t6 (p. 4). Small inconsistency.
- Challenge numbers (p. 4): "hundreds, even thousands of high-severity alerts reported in Azure per day"; ticket category "has more than 3,000 options"; alert component and monitor ID "more than 2,000 and 10,000 options".
- Regular alerts (routine, e.g. CPU above 90%) vs indicative alerts (caused by a real problem) (p. 4).

### III. Methodology (p. 4-7)

**A. Overview (p. 4).** Three steps: alert parsing, incident profiling, ticket-event correlation. Output goes to the CSS team for batch notices to customers and to on-call engineers for impact assessment.

**B. Alert parsing (p. 4-5).** Alert titles are treated like log lines. They use Drain (a log parser) to turn titles into templates, e.g. "VMStart Failures exceed * times". Change to Drain: first split alerts by monitor ID and owning component, then run Drain in each partition. Each alert becomes an event (template + event ID = hash of the template). Inside one time window, only the latest event per template is kept.

**C. Incident profiling, GIP (p. 5-6).** Unsupervised. No topology and no manual labels needed.
- Static step: slide a 4-hour window with 1-hour step over the event history. Count co-occurrences. Compute PMI for each event pair (Eq. 1, p. 5). Positive PMI means two events appear together more than by chance.
- Dynamic step (Algorithm 1, p. 6): take the events of the latest 4-hour window, connect every pair with positive PMI, then for each node find a knee point γ of its sorted edge weights (Kneedle algorithm). A small γ means the node co-occurs strongly with many others, so it is likely a regular (noisy) event. Remove the node if γ < µ. µ = 0.8, set "empirically" (p. 6). Connected components of what is left are the incidents.
- The text says the knee value γ is compared with µ in [0,1], but PMI is not bounded to [0,1]. How γ is normalised is not explained (p. 6).

**D. Ticket-event correlation, AIN (p. 6-7).** Supervised binary classifier on (ticket, event) pairs.
- Embedding layer: BERT for ticket summary and event template. Other categorical features get random trainable vectors of size k. The long ticket description is dropped because it "potentially introduces noises" (p. 6).
- Attentive interaction layer: for every ticket-feature and event-feature pair, take the element-wise product of the two embeddings, then a learned attention weight per pair (Eq. 2-4, p. 6). Idea borrowed from factorization machines. It avoids one-hot encoding of feature combinations.
- Prediction layer: sigmoid, binary cross-entropy loss, Adam (p. 6-7).
- **Training labels (p. 7):** positives are "collected by extracting the responsible alert ID of a ticket from its resolution text written by support engineers". So labels are a by-product of normal work, with no extra labelling effort. Negatives: "We then randomly sample the same number of negative pairs" (p. 7). No hard negatives.
- Features (p. 7): event template, event ID, severity, monitor ID, owning service, owning component (event side); product name, category, summary (ticket side).

**E. Deployment (p. 7).**
- Offline: alert parsing, PMI computation (stored in Redis), AIN training. Re-run "periodically (e.g., once every month)".
- Online: runs "periodically (e.g., every five minutes)" and pushes results to the CSS team. Engineers can also trigger it by hand. Runs per region. Tickets and alerts in the same 4-hour window and region form a "chunk".
- For each ticket AIN ranks events. If the top probability is below θ = 0.8 the ticket is dropped, as "more likely caused by a customer-side issue" (p. 7).

### IV. Experiments (p. 7-10)

**A.1 Dataset (p. 7).** Azure production, 2020/01/01 to 2022/06/01. Three regions A, B, C, 81 services in total. "we hide the specific figures of the dataset statistics due to the confidential policy of Azure" (p. 7). Split by time: before 2022/01/01 for PMI and AIN training (24 months), after for evaluation (5 months). This is a proper time-ordered split.

**A.2 Baselines (p. 7-8).**
- Categorization: same ticket category = same cluster.
- iFeedback (WeChat): frequent word combinations.
- LWE: LDA plus word embeddings.
- BERT embeddings plus agglomerative clustering.
- LinkCM: links a customer report to a cloud alert using titles only. Two tickets linked to the same event are grouped.
- LinkCM w/ GIP: LinkCM plus the authors' own GIP step, called "a strong baseline" (p. 8).

**A.3 Implementation (p. 8).** About 3000 lines of Python, packaged as a serverless function. CentOS server, 60 GB RAM, i7-5930K, one GTX TITAN X GPU. k = 128, r = 256. Early stopping after ten epochs without loss decrease. Baselines are "not open-sourced", so all were re-implemented by the authors.

**B. Metrics (p. 8).**
- RQ1 / RQ3: each ticket gets a cluster ID ("incident-number") or "non-incident". They cite the Rand Index but report pairwise precision, recall and F1: a true positive is a pair of duplicate tickets put in the same cluster.
- RQ2: Acc@K for K = 1, 2, 3, plus their average. A ticket is a hit if its true event is in the top K.

**C.1 RQ1 (p. 8-9).** See Table III below. iPACK has the best F1 on all three datasets. Categorization has the highest precision but very low recall. Text methods sit in the middle. LinkCM w/ GIP is the closest competitor.

**C.2 RQ2 (p. 9).** See Table IV below. AIN Acc@1 = 0.817. The experiment uses "all pairs of ticket-event data from datasets A, B and C" (p. 9). It is not stated clearly whether this is only the post-2022/01/01 part.

**C.3 RQ3 (p. 9-10).** GIP keeps "only 2% of nodes and 0.2% of edges" (p. 10). With GIP, F1 rises "by 18.9%, from 0.743 to 0.884" on the union of the three datasets (p. 10). Precision drops a little, recall rises a lot. Exact precision and recall values are only in Fig. 7, which the text extraction lost.

### V. Industrial Experience (p. 10)

- **Success case:** September 2021. A datacenter maintenance action shut down a water tower pump, storage hardware was shut down to avoid overheating, and SQL DB and Workflow App were hit. iPACK linked the storage alert to the SQL DB and Workflow App alerts and grouped the tickets. Engineers sent batch messages to customers. No numbers are given (no time saved, no ticket counts).
- **Failure case:** August 2021. Several tickets about HTTP 503 on Web Services. iPACK linked none of them because no alert existed. "Only around five hours after the first ticket had been received, a related alert was fired" (p. 10). Root cause: bad configuration of a canary release for a few tenants, and the monitor watched all tenants as a whole. The authors say such cases are "rare in Azure" (p. 10), based on the 92% number.
- Both cases are from 2021, which is inside the period used for training (before 2022/01/01). They are presented as deployment stories, not as test-set results.

### VI. Related Work (p. 11)

- Incident analysis: empirical studies of cloud incidents; alert correlation work that needs manual labels or exact topology. GIP needs neither.
- Issue report analysis: duplicate bug report detection, emerging issue detection, bug reproduction, summarisation. Most use only text. Some use text plus images. This paper adds cloud-side alerts.
- Relevant references for us: [51] LinkCM, "Efficient customer incident triage via linking with system incidents" (ESEC/FSE 2020, p. 13); [32] "Identifying linked incidents in large-scale online service systems" (ESEC/FSE 2020, p. 12); [19] "Graph-based incident aggregation for large-scale online service systems" (ASE 2021, p. 12); [23] "Towards intelligent incident management" (ESEC/FSE 2020, p. 12).

### VII. Threats to Validity (p. 11)

- External: only Azure. Their defence: "there is no publicly available dataset containing customer tickets and a large number of alerts" (p. 11), Azure is large, and the features are common to other clouds.
- Internal: baselines re-implemented by the authors; "we tuned all methods through grid-search and chose the best results" (p. 11). It does not say on which data the tuning was done.
- Not discussed at all: label quality, label coverage, the metric choice, randomness of training.

### VIII. Conclusion and future work (p. 11)

- Repeats the headline numbers.
- Future work: "deploy iPACK to more services in Azure and conduct rigorous user studies among the support engineers to understand the usefulness in accelerating support tickets", and "extend iPACK with the ability to conduct root cause analysis based on the correlated alerts" (p. 11).
- So usefulness to engineers was not measured in this paper.

### IX. Data Availability (p. 11)

Ticket data is confidential and has PII, so it is not released. Source code and "some synthetic data samples" at https://github.com/OpsPAI/iPACK.git (p. 11). The results cannot be reproduced by outsiders.

### X. Acknowledgement, References (p. 11-13)

Funding from Hong Kong RGC and Australian Research Council (p. 11). 72 references (p. 12-13). No appendix.

## Tables and figures explained

**Table I (p. 3).** Definitions only.

**Table II (p. 4).** Example: six tickets across VM, Databricks, K8S and four alerts (a1-a3 indicative, a4 a routine CPU alert). Shows that tickets from one incident share almost no words.

**Table III (p. 9). Aggregation quality. Values are pairwise precision / recall / F1, range 0 to 1.**

| Method | A: P / R / F1 | B: P / R / F1 | C: P / R / F1 |
| --- | --- | --- | --- |
| Categorization | 0.930 / 0.205 / 0.336 | 0.943 / 0.373 / 0.535 | 0.925 / 0.207 / 0.338 |
| iFeedback | 0.901 / 0.590 / 0.713 | 0.876 / 0.473 / 0.614 | 0.886 / 0.626 / 0.733 |
| LWE | 0.862 / 0.453 / 0.594 | 0.824 / 0.515 / 0.634 | 0.861 / 0.672 / 0.755 |
| BERT | 0.884 / 0.587 / 0.705 | 0.854 / 0.710 / 0.775 | 0.843 / 0.629 / 0.720 |
| LinkCM | 0.931 / 0.507 / 0.657 | 0.892 / 0.538 / 0.671 | 0.901 / 0.628 / 0.740 |
| LinkCM w/ GIP | 0.900 / 0.685 / 0.778 | 0.886 / 0.756 / 0.816 | 0.899 / 0.809 / 0.852 |
| iPACK | 0.912 / 0.960 / 0.935 | 0.882 / 0.861 / 0.871 | 0.899 / 0.888 / 0.894 |

What it means:
- Precision is about the same for every method (0.82 to 0.94). The whole difference is recall. Text methods find only 45% to 71% of the duplicate pairs. iPACK finds 86% to 96%. So the claim "alerts let us group tickets that look different" is what the table supports.
- The headline "31.2%, 12.4% and 18.4%" (p. 8) is a relative F1 gain, and I checked what it is relative to: 0.935 / 0.713 = 1.31 (iFeedback), 0.871 / 0.775 = 1.12 (BERT), 0.894 / 0.755 = 1.18 (LWE). So "second-best" leaves out LinkCM w/ GIP, even though it is in the table and has a higher F1 than those three. Against LinkCM w/ GIP the gain is 0.935 vs 0.778 (+20.2%), 0.871 vs 0.816 (+6.7%), 0.894 vs 0.852 (+4.9%) (my calculation). On B and C the real margin over the best alternative is small, and there are no error bars.
- Leaving out LinkCM w/ GIP can be defended (it uses the authors' GIP), but the paper does not say it does this.
- No standard deviation, confidence interval, or repeated runs anywhere.

**Table IV (p. 9). Ticket-to-event linking. Acc@K, range 0 to 1.**

| Model | Acc@1 | Acc@2 | Acc@3 | Average |
| --- | --- | --- | --- | --- |
| LR | 0.519 | 0.657 | 0.733 | 0.636 |
| SVM | 0.332 | 0.409 | 0.493 | 0.411 |
| RF | 0.563 | 0.684 | 0.761 | 0.669 |
| LightGBM | 0.658 | 0.723 | 0.832 | 0.712 |
| LinkCM | 0.743 | 0.769 | 0.882 | 0.798 |
| AIN w/o atten. | 0.673 | 0.762 | 0.824 | 0.753 |
| AIN | 0.817 | 0.907 | 0.936 | 0.887 |
| Δ(%) | +21.4% | +19.0% | +13.6% | +17.8% |

What it means:
- AIN picks the right event first for 81.7% of tickets, so about 1 in 5 tickets is linked to the wrong event at top-1. The final clustering survives this because a wrong event in the same event graph still gives the right cluster.
- The Δ row is AIN vs "AIN w/o atten." (0.817 / 0.673 = 1.214), not AIN vs the best baseline. Against LinkCM the Acc@1 gain is 0.743 to 0.817, about +10% relative (my calculation). The "Answer to RQ2" box says AIN beats baselines "by a large margin" (p. 9) without giving that number.
- The LightGBM average does not match its row: (0.658 + 0.723 + 0.832) / 3 = 0.738, but the table says 0.712. All other rows check out. Either a typo in the paper or an extraction error.
- The number of candidate events per ticket is not given. Acc@1 of 0.817 over 5 candidates means something very different from over 500.

**Fig. 1 (p. 2).** Example alert and ticket. Content not recoverable from text.

**Fig. 2 (p. 3).** (a) services affected per incident by severity; (b) distribution of max alert duration. Only the two numbers quoted in the text are known: 70% and 93% (p. 3).

**Fig. 3 (p. 3).** Time gap between alert and ticket. Only the 92% number is known (p. 3). The distribution shape (how long before) is not recoverable.

**Fig. 4 (p. 3).** Ticket count over time for three services during the July 2021 incident. Not recoverable.

**Fig. 5 (p. 5), Fig. 6 (p. 7).** Architecture diagrams. Not recoverable, but the text describes them.

**Fig. 7 (p. 10).** Left: share of nodes / edges left after GIP: 2% and 0.2%. Right: P / R / F1 with and without GIP: only F1 0.743 to 0.884 is in the text. 0.884 / 0.743 = 1.19, so "18.9%" is a relative gain; in absolute terms it is 14.1 points.

**Fig. 8 (p. 10).** Success-case output graph. Not recoverable.

## Key findings to cite (with page numbers)

- iPACK reaches F1 0.935, 0.871, 0.894 on three Azure regional datasets (p. 8, Table III p. 9).
- Text-only methods reach recall of only 0.453 to 0.710 on the same task, at similar precision (Table III, p. 9).
- For 92% of (annotated) customer tickets, the responsible alert fired before the ticket was submitted (p. 2, p. 3).
- For 93% of incidents, all related alerts fire within four hours (p. 2, p. 3).
- 70% of high-severity incidents affect more than one service (p. 3).
- Ticket-to-alert ground truth comes from support engineers who "are required to annotate the responsible alert ID after diagnosis" (p. 3); it is taken from the ticket's resolution text (p. 7).
- GIP keeps 2% of nodes and 0.2% of edges and lifts F1 from 0.743 to 0.884 (p. 10).
- Failure mode: no alert, no aggregation. In one case the alert came about five hours after the first ticket (p. 10).
- No public dataset with customer tickets and alerts exists, by the authors' own statement (p. 11).
- User study of usefulness is left to future work (p. 11).

## Quotable sentences

> "duplicate tickets in a cloud system could carry semantically different descriptions due to the complex service dependency of the cloud system." (p. 1)

> "it is insufficient to tackle this problem by solely utilizing textual descriptions of tickets." (p. 1-2)

> "In Azure, if a ticket is related to a cloud-side issue, the support engineers are required to annotate the responsible alert ID after diagnosis." (p. 3)

> "Note that we hide the specific figures of the dataset statistics due to the confidential policy of Azure." (p. 7)

> "there is no publicly available dataset containing customer tickets and a large number of alerts." (p. 11)

> "For future work, we will deploy iPACK to more services in Azure and conduct rigorous user studies among the support engineers to understand the usefulness in accelerating support tickets." (p. 11)

## Methodology weaknesses and things glossed over

- **Dataset size hidden** — no counts of tickets, incidents, alerts or clusters, and no test-set size (p. 7). We cannot judge how stable an F1 of 0.87 vs 0.82 is.
- **No uncertainty** — single run, no seeds, no confidence intervals, no significance test, although AIN is a trained neural model with random init and randomly sampled negatives.
- **Headline gain skips the strongest baseline** — "second-best" excludes LinkCM w/ GIP without saying so. Real margin on B and C is about 5 to 7% relative (Table III, p. 9).
- **Δ in Table IV is against the authors' own ablation**, not the best external baseline (p. 9).
- **How the ground-truth clusters are built is not stated.** The paper gives two label sources (engineers mark alerts per incident, p. 3; engineers write the alert ID in the ticket resolution, p. 3 and p. 7) but never says how these become the "ground-truth cluster ID" used in RQ1 (p. 8).
- **Label coverage and bias** — only tickets where an engineer wrote an alert ID are positives. Tickets caused by an incident but never annotated would be counted as "non-incident". No annotation rate, no check of label quality, no agreement measure.
- **Labels favour the method** — ground truth is defined through alerts, and iPACK is the only family of methods that sees alerts. Text baselines are judged on a definition of "duplicate" they cannot observe. The comparison is fair as a product claim but not as a like-for-like model comparison.
- **Pairwise F1 is dominated by big clusters** — the number of pairs grows with the square of cluster size, so a few large incidents can decide the score. No per-incident or per-cluster-size breakdown. Handling of the "non-incident" group in pair counting is not explained (p. 8).
- **Random negatives only** (p. 7) — no hard negatives, such as alerts from the same service at the same time but from another incident. This is the R2.3 concern exactly.
- **RQ2 data split unclear** — "all pairs of ticket-event data from datasets A, B and C" (p. 9). Not stated whether this is test-period data only. Candidate set size for the ranking is not given.
- **Hyper-parameters set "empirically"** — µ = 0.8 and θ = 0.8 (p. 6, p. 7), no sensitivity study. Grid search for all methods (p. 11), tuning data not named. Risk of tuning on the test period.
- **Baselines re-implemented by the authors** (p. 8, p. 11), and text baselines such as iFeedback and LWE were built for other tasks.
- **No cold-start analysis** — PMI needs events to have co-occurred before. New alert templates and new incident types between monthly retrains are not evaluated.
- **92% statistic has a selection effect** — it is computed over tickets with an annotated alert (p. 3), so it cannot tell how often tickets arrive with no alert at all. The failure case shows this happens (p. 10).
- **No measured benefit in deployment** — two stories, no time-to-resolve numbers, no engineer feedback, no cost or latency numbers.
- **Generality is asserted, not tested** — one company; three regions of the same platform are not independent systems.
- **Small inconsistencies** — t1∼t8 in text vs t1-t6 in Table II (p. 3-4); LightGBM average 0.712 vs 0.738 computed (p. 9); γ compared with µ in [0,1] without normalisation being explained (p. 6).

## Open questions the paper leaves

- Does grouping tickets actually speed up support engineers? Left to a future user study (p. 11). — We face the same question for retrieved incidents (R1.1, R1.10); it shows even an ICSE paper from Azure shipped without this evidence.
- **Recurrence across time is not studied.** The paper gives no number for how often a new ticket has an earlier duplicate or an earlier similar incident. Duplicates exist only inside one incident and one 4-hour window per region. There is no memory of past resolved incidents. — This is the gap our retrieval work sits in.
- What happens when alerts are missing or late? One failure case only (p. 10). — Our text-only Jira setting is the "no alert" case.
- How does the method behave on hard negatives (two incidents at once in the same region and services)? — Our engineer-judged hard negatives (R2.3) would address this kind of case.
- Can the correlated alerts be used for root cause analysis? Stated as future work (p. 11). — Our framing (a) asks a nearby question: when does retrieved context help RCA.
- Does it transfer outside Azure? No public data exists to test it (p. 11). — A benchmark-validity study (framing b) can use this as an example of results nobody can check.
- How sensitive are results to the 4-hour window, µ and θ? Not reported.

## How we can use it

- **Related-work sentence (draft):** "iPACK groups duplicate customer support tickets by linking them to cloud alerts, and reports F1 of 0.871 to 0.935 on private Azure data (Liu et al., 2023). It aggregates tickets that arrive during one ongoing incident; it does not retrieve past resolved incidents, and it needs live alert data that text-only ticket corpora do not have."
- **Method to borrow:** (1) labels as a by-product of engineers' normal work (alert ID in resolution text), as a model for cheap ground truth; (2) confidence threshold θ to abstain when no cause is found; (3) reporting precision and recall separately, which shows the gain is all recall.
- **Compare with our results:** No direct numeric comparison is possible. Different task (clustering concurrent tickets vs ranking past incidents), different metric (pairwise F1 vs Hit@k), private data. The fair statement is that iPACK is a different task at the incident level.
- **Weakness or reviewer comment of ours it helps fix:**
  - **N.1** — helps position novelty: incident-level work at Microsoft links tickets to *current* alerts; none of it evaluates memory of *past* incidents or its effect on RCA. Also a warning: the paper's core message is that text similarity alone misses 30 to 55% of duplicate pairs (recall 0.453 to 0.710, Table III p. 9), which a reviewer can turn against a text-only Jira corpus.
  - **R1.5** — this is one of the incident-level systems to discuss. We cannot run it as a baseline (needs alert stream, PMI history, annotated ticket-alert pairs; data private). The text baselines it uses (BERT + clustering, category match) are ones we already cover in spirit. LinkCM [51] is the closest incident-level linking system to cite beside it.
  - **R2.3** — iPACK uses random negatives and no engineer-judged hard negatives (p. 7). Shows that the standard in this line of work is low, and that hard negatives judged by engineers would be a real improvement over published practice.
  - Also supports framing (b): hidden data sizes, no variance, selective "second-best" baseline, unexplained ground-truth construction, and no usefulness study are concrete examples of evaluation gaps in a top-venue paper.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only.
- Alert titles are parsed with Drain, a log parser, after partitioning by monitor ID and component (p. 5). The same trick (partition first, then template-mine) applies to log lines grouped by source.
- Co-occurrence of event templates in sliding windows scored by PMI, then pruning "always on" events by a knee point (p. 5-6), is a cheap way to drop noisy routine signals before any deeper analysis. It could be used as a pre-filter on alert or log-template streams.
- No kernel tracing, no traces, no raw metrics (only alerts derived from monitors), and no LLM agents. The model is BERT embeddings plus a small attention network.

## To verify

- Venue, year, proceedings pages and DOI. The text file has none of them. Search metadata says ICSE 2023, DOI 10.1109/icse48619.2023.00193, arXiv 2302.09520. Check against the published version before citing, then fill the APA line and bibtex.
- Page numbers in these notes are arXiv-file pages 1-13, not proceedings pages.
- Table IV, LightGBM average: text shows 0.712, row values give 0.738. Check the PDF.
- Fig. 7 right panel: precision and recall with and without GIP (only F1 0.743 and 0.884 are in the text).
- Fig. 2, 3, 4, 8 contents (distributions and example graphs) could not be recovered from the text extraction.
- Table II: whether tickets t7 and t8 exist in the PDF (text says t1∼t8, extracted table shows t1-t6).
- The "second-best excludes LinkCM w/ GIP" reading is my own check of the percentages; confirm which cell is underlined as second-best in the PDF's Table III.
- Whether the GitHub repository (https://github.com/OpsPAI/iPACK.git) is still available and what the synthetic samples contain. Not checked.
