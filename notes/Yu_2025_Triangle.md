# Triangle: multi-agent incident triage (team assignment) at Microsoft

Page numbers below are the printed proceedings pages (674-686). PDF page = printed page minus 673 (so p. 678 is PDF page 5).

## Citation

- **APA:** Yu, Z., Fang, A., Ma, M., Walia, J. S., Zhang, C., Chi, S., Li, Z., Chintalapati, M., Zhang, X., Wang, R., Bansal, C., Rajmohan, S., Lin, Q., Zhang, S., Pei, D., & He, P. (2025). Triangle: Empowering incident triage with multi-agent. In *2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE)* (pp. 674-686). IEEE. https://doi.org/10.1109/ASE63991.2025.00062
- **In-text:** (Yu et al., 2025)
- **PDF:** `referenced-research-papers/Yu_2025_Triangle.pdf`
- **Version:** published (IEEE Xplore copy, header "2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE)", footer pages 674-686, DOI printed on p. 674).
- **Cite key:** yu2025triangle

```bibtex
@inproceedings{yu2025triangle,
  author    = {Yu, Zhaoyang and Fang, Aoyang and Ma, Minghua and Walia, Jaskaran Singh and Zhang, Chaoyun and Chi, Shu and Li, Ze and Chintalapati, Murali and Zhang, Xuchao and Wang, Rujia and Bansal, Chetan and Rajmohan, Saravan and Lin, Qingwei and Zhang, Shenglin and Pei, Dan and He, Pinjia},
  title     = {Triangle: Empowering Incident Triage with Multi-Agent},
  booktitle = {2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE)},
  year      = {2025},
  pages     = {674--686},
  publisher = {IEEE},
  doi       = {10.1109/ASE63991.2025.00062}
}
```

Notes on the citation: Yu and Fang are marked as equal contributors; Ma and He are corresponding authors (p. 674). Conference city and dates are not printed in the text, so they are left out.

## Why it matters for our paper (2-4 lines)

Reviewer R1 named this paper (R1.5). It is an incident-level system that uses historical incidents, but for a different job: it picks the owning team, it does not return past incidents to the engineer and it does not do RCA. Historical incidents enter only as a TF-IDF nearest-neighbour step that proposes candidate teams, and the paper never isolates the effect of that step. This gives us a clean row in the task-and-capability table (literature and discussion) and supports our claim that "does retrieved history help or hurt" is still untested (N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + industrial deployment report |
| Data source | Private incident data from "a leading global technology company" (authors are Microsoft-affiliated); plus public MSR 2013 Eclipse/Mozilla bug dataset for a small generality test (pp. 678-679, 681-682) |
| Scope (country, system, domain) | Large cloud services, "hundreds of engineering teams", "tens of millions of users" (p. 679) |
| Period | 15 months: 12 months as history / knowledge base, next 3 months as test (pp. 678-679). Calendar dates not given. |
| Sample size (N, unit) | Number of incidents NOT disclosed ("sensitive", p. 679). Public test: 200 bug cases, 20 developers (p. 682). |
| Main method | Three LLM agent roles (Analyzer, Decider, Team Manager). TF-IDF history match + LLM match on team documents give candidate teams; Team Manager agents pull logs, summarize, then vote; loop up to 5 rounds (pp. 676-678) |
| Evaluation (metric, baseline) | Hop-N accuracy (N=1..5) and Time to Engage (TTE). Baselines: ContentBased, InvertedIndex, LGBM, MART, DeepCT (p. 679) |
| Main finding (one line, with number) | Offline Hop-1 accuracy 54.7% vs DeepCT 43.4%; Hop-5 91.7% vs 67.6% (Table II, p. 680). Production: accuracy 64-97% and TTE reduction 18-91% across six services (Table I, p. 679) |

## Section-by-section notes

### Abstract (p. 674)

- Task: route an incident to the correct responsible team.
- Claims: accuracy "up to 97%" and TTE reduced "by as much as 91%". Both are the best single service out of six in Table I, not averages.
- Three stated mechanisms: semantic distillation, multi-role agents with negotiation, automated troubleshooting information collection.

### I. Introduction (pp. 674-675)

- Misassignment causes "triage cycles" (reassignment loops) that extend TTE.
- Incident text is sparse: auto-generated alerts like "CPU utilization high" or vague complaints like "Cannot log in" (p. 674). This is the argument for why classification and keyword methods fail.
- Three challenges from a study inside the company: semantic heterogeneity of incident text, decentralized and changing team knowledge, high human labor (pp. 674-675).
- Offline headline: beats DeepCT by "26%-42% relative improvement in hop accuracy across all hops", reaching 91.7% at hop 5 "without relying on manually enriched discussions" (p. 675). See weaknesses: Table II supports about 26%-36%, not 42%.
- Public data headline: 63.2% on MSR 2013, "outperforming all baselines by an average of 51.0%, with gains ranging from 15.3% to 134.9%" (p. 675). These are relative gains, and the average is pulled up by one very weak baseline.
- Code link: https://aka.ms/triangle-open-source (footnote 1, p. 675). I did not open it.
- Contributions: first end-to-end multi-agent triage system (their claim), negotiation mechanism, Team Information Enrichment, production deployment (p. 675).

### II. Background (pp. 675-676)

- A. Incident data: semi-structured, telemetry plus natural-language descriptions. Fig. 2 shows a post-triage incident with title, duration, status, severity, summary, two discussions, impact, troubleshooting guide, final team (p. 676, caption only).
- B. Incident triage: an empirical study "of over 3,000 teams during a 12-month period" shows triage time and discussion turns grow "exponentially" with number of hops (Fig. 3, p. 676). Figure values cannot be recovered from the text.
- C. Multi-agent systems: motivates agents that stand in for teams; cites AutoGen and CAMEL as foundations (p. 676). It does not say which framework Triangle itself is built on.

### III. Approach (pp. 676-678)

**A. Overview (p. 676).** Three agent types: Analyzer, Decider, Team Manager. Three phases: semantic distillation, candidate generation, negotiation.

**B. Phase 1: semantic distillation (pp. 676-677).** The Analyzer Agent rewrites the incident:
1. TF-IDF picks statistically important terms.
2. Terms are matched to a glossary built from team functional documents.
3. An LLM rephrases the incident in the vocabulary of the team documents.
4. Words get TF-IDF weights relative to the team documents; an LLM then extracts three kinds of key phrases: failure location, symptoms, capabilities needed. These are appended to the incident.

**C. Phase 2: candidate generation (pp. 677-678, Algorithm 1).** This is where history is used. Inputs to the Decider: incident I, historical incidents H, team documents D.
- Step 1, history match: `V = TFIDF(H)`, cosine similarity between `TFIDF(I)` and V, then `T1 = teams of top-K` most similar past incidents. Only the **team labels** of the neighbours are carried forward.
- Step 2, document match: LLM compresses team documents at a high compression rate (D'), then an LLM matches the incident to each team summary and returns top-N teams, T2.
- Step 3, ranking: LLM ranks T1 + T2 using less-compressed documents (D'') and the key phrases. Top M teams go to the discussion group. "M can be configured by engineers" (p. 678).
- K, N and M values are not given anywhere.
- Per Algorithm 1, the text of the retrieved past incidents (their discussions, resolution, root cause) is not passed to the ranking LLM. Only I, T1+T2, D'' and key phrases are.

**D. Phase 3: negotiation loop (p. 678).**
- Each team has a Team Manager Agent. When a team's responsibility changes, only its document is updated.
- Team Information Enrichment (TIE): the agent extracts entities (time range, component names), generates and runs queries on the team's monitoring databases "(e.g., for logs)", and an LLM summarizes the result into "enriched discussion": related log events, link between logs and incident, troubleshooting suggestions.
- Voting: each agent votes; a team with more than half the votes gets the incident.
- Reassignment: if no majority, teams from the failed round are removed, the enriched discussion is added to the incident, and the Decider picks new candidates by LLM matching on team documents. The history step is dropped here: "the historical TF-IDF-based selection (Step 1 in Algorithm 1) is typically not reused in these subsequent rounds" (p. 678).
- Max 5 loops. After that it assigns by the last vote, "which could involve human engineers at this stage" (p. 678).

### IV. Evaluation (pp. 678-682)

**RQs (p. 678):** RQ1 business impact, RQ2 overall accuracy, RQ3 ablation, RQ4 generality (bug triage).

**A. Dataset (pp. 678-679).** 15 months of resolved incidents, 12 months for history / knowledge base, the next 3 months for testing. This is a proper time-ordered split. The paragraph is printed twice with small wording changes (editing slip). No incident count, no team count beyond "hundreds".

**B. Setup (p. 679).**
- Hop-N accuracy: accuracy when the number of assignments does not exceed N at the time of final assignment.
- TTE: time from incident report to assignment to the correct team. They state model runtime is "a minimal portion" of triage time, with no number.
- Baselines: ContentBased (locality-sensitive hashing), InvertedIndex (IDF re-ranked), LGBM (one-vs-all), MART (FastTree one-vs-all), DeepCT (CNN + GRU + attention over engineer discussions).
- LLM choice: they only cite prior work that GPT-4 beats GPT-3.5-Turbo. **The model Triangle actually uses is never stated.**

**C. RQ1 business impact (pp. 679-680).**
- Two organizations use it as "primary approach" to triage.
- Scale: "approximately 600 million logs per day", "over 2,000 distinct fault types", "more than 20 TB of data is processed daily"; incident counts withheld (p. 679).
- Table I: six "most recently updated" services A-F, three months before vs after deployment. Accuracy 92/82/96/64/96/97%; TTE reduction 18/91/48/72/61/67% (p. 679).
- Service D at 64%: explained by templated, tool-generated descriptions with little context (p. 680).
- One anonymous feedback quote, no survey or count.

**D. RQ2 overall performance (pp. 680-681).** Table II, discussed below. Fig. 6 gives per-service curves for nine randomly chosen services; values not recoverable. They explain DeepCT's flatter curve by GRU "forgetting" on long sequences. That is a guess, not tested.

**E. RQ3 ablation (p. 681).** Three variants: without semantic distillation (w/o ST), without negotiation (w/o MAT, Decider assigns from its ranking directly), without TIE. Table III below. **No variant removes the historical incident match.**

**F. RQ4 generality (pp. 681-682).** MSR 2013 Bug Dataset (Eclipse and Mozilla, ref. [42]). No team documents exist there, so the authors wrote them "semi-manually": for 20 randomly chosen developers they summarized key assignment phrases from metadata and past resolved bugs. 200 bug cases. Table IV below.

### V. Discussion (pp. 682-683)

**A. Lessons learned (p. 682).**
- "TRIANGLE relies heavily on historical incident triage records as well as each team's functional documentation" (p. 682).
- Failure mode 1: "missing or insufficient historical signals - such as lacking indicative keywords" needed to link an incident to the right team.
- Failure mode 2: vague team documentation.
- Teams whose incident records contain explicit reasoning (example: "after seeing this log, we determined it falls outside our team's scope") had higher accuracy. They attribute this to "RQ3", but RQ3 has no per-team data, so this is an anecdote.
- Fixes tried: standardize document formats and terms; let teams plug in custom systems.

**B. Threats to validity (pp. 682-683).** Internal: two authors reviewed code. External: one company only. Construct: grid search for parameters of Triangle and baselines; only accuracy and time metrics; future work to add false positive rate and recall.

### VI. Related work (p. 683)

Incident triage (DeepTriage, DeepCT), bug triage (learning-based and IR-based), LLMs for cloud systems (RCAgent, ReAct-style RCA agents, DB-GPT, Wang et al. ISSRE 2024 single-prompt triage). Claim: no earlier multi-agent system for incident triage. Wang et al. [6] is an LLM triage method from an overlapping author group and is not run as a baseline.

### VII-VIII. Conclusion, acknowledgements (p. 683)

Restates the headline numbers. No concrete future work beyond "broader range of service systems" and extra metrics (p. 683). No appendix.

## Tables and figures explained

**Table I (p. 679): production, six services.** Accuracy here means the team first assigned by Triangle equals the final resolving team, so it is closest to Hop-1 accuracy. Range 64-97%. This is far above the offline Hop-1 figure of 54.7% in Table II. The paper does not explain the gap; the six services were picked as "most recently updated", so they are not a random sample. TTE reduction is a before/after comparison of two 3-month windows with no control group, no incident counts, and no variance. Service B has the second-lowest accuracy (82%) but the largest TTE drop (91%), so TTE change is clearly driven by more than routing accuracy.

**Table II (p. 680): offline Hop accuracy, %.**

| Method | Hop 1 | Hop 2 | Hop 3 | Hop 4 | Hop 5 |
| --- | --- | --- | --- | --- | --- |
| ContentBased | 9.43 | 17.3 | 21.9 | 25.4 | 29.6 |
| InvertedIndex | 14.4 | 24.8 | 34.4 | 42.8 | 49.4 |
| LGBM | 3.12 | 3.65 | 4.66 | 5.11 | 5.96 |
| MART | 4.23 | 6.17 | 7.28 | 10.22 | 13.56 |
| DeepCT | 43.4 | 54.6 | 60.4 | 64.4 | 67.6 |
| Triangle | 54.7 | 70.4 | 80.5 | 86.0 | 91.7 |

What it means: on the first try Triangle is right a bit more than half the time, 11.3 points above DeepCT. The big gap opens with more rounds (24.1 points at Hop 5). But a Triangle "hop" is an automated negotiation round that costs LLM calls, while a human hop costs engineer time, and DeepCT at each hop is fed the real human discussion while Triangle generates its own from live team logs. So the two systems see different information. LGBM and MART at 3-14% are so low that they look badly configured for hundreds of classes; they are not meaningful competitors. The simple InvertedIndex (a retrieval-style baseline) reaches 49.4% at Hop 5, the best of the non-neural baselines.

**Table III (p. 681): ablation, Hop accuracy, %.**

| Variant | Hop 1 | Hop 2 | Hop 3 | Hop 4 | Hop 5 |
| --- | --- | --- | --- | --- | --- |
| w/o ST | 49.1 | 62.2 | 76.8 | 81.1 | 86.1 |
| w/o MAT | 42.8 | 54.6 | 63.4 | 67.5 | 70.4 |
| w/o TIE | 49.6 | 60.1 | 61.7 | 63.8 | 65.8 |
| Triangle | 54.7 | 70.4 | 80.5 | 86.0 | 91.7 |

What it means (drops are percentage points; the paper writes them as "%"):
- Semantic distillation: 5.6 points at Hop 1 and Hop 5. A modest, steady effect.
- Negotiation: 11.9 points at Hop 1, 21.3 at Hop 5. Without it, Hop 1 is 42.8%, slightly below DeepCT's 43.4%. So the Decider's ranking alone (history match + document match + LLM rank) does not beat the old baseline on the first try.
- TIE (log enrichment): 5.1 points at Hop 1 but 25.9 at Hop 5. Without it Hop 5 is 65.8%, below DeepCT's 67.6%. The late-hop gain comes almost entirely from pulling in fresh log evidence.
- The history match is not ablated, so its share is unknown.

**Table IV (p. 682): MSR 2013 bug triage accuracy, %.** ContentBased 38.1, InvertedIndex 26.9, LGBM 54.8, MART 53.8, DeepCT 52.1, Triangle 63.2. Triangle is 8.4 points above the best baseline (LGBM). The "average 51.0%" relative gain in the intro is dominated by InvertedIndex (134.9%). With 200 cases and 20 classes this is a small test: my own rough binomial 95% interval for 63.2% at n=200 is about plus or minus 6.7 points (not from the paper), so the 8.4-point lead over LGBM is not clearly outside noise.

**Fig. 1 (p. 675):** manual vs Triangle workflow example (Mac sign-in issue across Teams A, B, C). **Fig. 3 (p. 676):** median triage time and discussion turns by hop count. **Fig. 4 (p. 677):** architecture. **Fig. 5 (p. 678):** TIE mechanism. **Fig. 6 (p. 682):** per-service comparison, nine services. Only captions were readable.

## Key findings to cite (with page numbers)

- Triangle Hop-1 accuracy 54.7% vs DeepCT 43.4%; Hop-5 91.7% vs 67.6% on a 3-month private test set (Table II, p. 680).
- Production: first-assignment accuracy 64-97% and TTE reduction 18-91% over six services, 3 months before vs after (Table I, p. 679).
- Removing log enrichment (TIE) drops Hop-5 accuracy from 91.7% to 65.8%; removing negotiation drops Hop-1 from 54.7% to 42.8% (Table III, p. 681).
- Historical incidents are used only through TF-IDF + cosine top-K to propose candidate teams (Algorithm 1, p. 677), and this step is skipped in reassignment rounds (p. 678).
- MSR 2013: 63.2% vs 52.1% for DeepCT and 54.8% for LGBM, on 200 bug cases with 20 developers and hand-written "team documents" (p. 682).
- Data: 15 months, 12 history + 3 test; incident counts not disclosed (pp. 678-679).

## Quotable sentences

Quotes are re-spaced because the text extraction merged words; check against the PDF before pasting.

> "The teams that handled the top-K most similar historical incidents are selected as T1." (p. 677)

> "To focus on fresh insights from the negotiation, the historical TF-IDF-based selection (Step 1 in Algorithm 1) is typically not reused in these subsequent rounds." (p. 678)

> "TRIANGLE relies heavily on historical incident triage records as well as each team's functional documentation to perform automated triage." (p. 682)

> "A common failure mode we observed stemmed from missing or insufficient historical signals - such as lacking indicative keywords - that are essential for associating incidents with the correct team." (p. 682)

> "While the exact number of incidents processed by TRIANGLE is sensitive and cannot be disclosed, it operates under high-scale production conditions." (p. 679)

## Methodology weaknesses and things glossed over

- No ablation of the history match: the paper says it "relies heavily" on historical records (p. 682) but Table III never removes Step 1. We cannot tell if history helps, is neutral, or hurts.
- No uncertainty at all: no confidence intervals, no repeated runs, no significance tests, no mention of LLM non-determinism. Every table is a single number.
- LLM never named: GPT-4 vs GPT-3.5 is discussed only through prior work (p. 679). Model, temperature, prompts, K, N, M are missing from the paper. This blocks replication from the paper alone.
- No cost reporting: no tokens, no dollars, no latency. Up to 5 rounds with one agent per candidate team plus log queries is likely expensive. Only an unquantified remark that runtime is "a minimal portion" (p. 679).
- Test set size hidden: accuracy percentages with no N cannot be weighed.
- Relative-improvement claim does not match the table: Table II gives relative gains over DeepCT of about 26% (Hop 1) to 36% (Hop 5) by my calculation; the intro says 26%-42% (p. 675).
- Text and table disagree on baselines: p. 680 says the four traditional methods "are unable to perform continuous triage. As a result, their hop accuracy does not vary across different hops", but Table II shows them rising with hops, and the same page says baselines were fed human discussion step by step.
- Unequal information: DeepCT gets recorded human discussions; Triangle queries team monitoring databases itself. The comparison mixes method and data access. Also unclear how log queries were replayed offline for past incidents, and whether the retrieved logs could include content written after the incident was resolved.
- Hop accuracy is not the same thing for agents and humans: agent rounds are cheap, human hops are slow. Also unclear what happens offline when agents reach a majority on the wrong team (does the run stop as wrong, or continue?).
- Wording in the ablation: says both that removing negotiation gives "the most substantial performance degradation" and that TIE "has the greatest impact" (p. 681). True at different hops, never reconciled.
- Production numbers are before/after with no control, on six selected services. Seasonal load, team changes, and other tooling could explain part of the TTE change.
- Production accuracy (64-97%) vs offline Hop 1 (54.7%) gap is not explained.
- No modern LLM baseline: the single-prompt LLM triage of Wang et al. [6] is argued away in prose (p. 680), not run.
- MSR 2013 test: 20 developers, 200 cases, team documents written by the authors from past assignment records. The documents are built from the same kind of information the labels come from, so leakage is possible. Selection of the 200 cases is not described. The reported percentages (63.2, 52.1, 54.8, ...) are not whole-case fractions of 200, so either results are averaged over runs or N is not exactly 200; the paper does not say.
- "Lessons learned" claims about reasoning text helping are anecdotes with no numbers.
- No error analysis by incident type, no example where history pointed to the wrong team.

## Open questions the paper leaves

- How much does the TF-IDF history match add to accuracy, and does it ever push a wrong team into the candidate set? Our "when does retrieved incident memory help or hurt" framing (a) addresses exactly this kind of gap, for RCA instead of routing.
- Would a stronger retriever (dense, hybrid) or passing the content of past incidents to the LLM change results? They only pass team labels. We can test content-level use.
- How do results vary across runs of the same LLM? Links to our R3.1 / R3.12 work.
- What does one triage cost in tokens and seconds? Links to R2.7.
- Does the approach work outside one company, with no per-team monitoring databases and no team documents? Not answerable by us directly.
- What happens when team ownership changed between the history window and the test window (stale history)? Not studied; relevant to any history-based method including ours.

## How we can use it

- **Related-work sentence (draft):** "Triangle (Yu et al., 2025) routes incidents to owning teams with a multi-agent negotiation loop; it uses historical incidents only as a TF-IDF nearest-neighbour step that proposes candidate teams, and does not report the separate effect of that step. Our work instead returns the past incidents themselves as evidence for diagnosis and measures when they help or mislead."
- **Method to borrow:** Hop-style evaluation is not a fit for us. The useful idea is the three-way ablation layout (Table III). We should add the row they omit: with vs without retrieved history.
- **Compare with our results (task-and-capability table row for R1.5):**

| Aspect | Triangle |
| --- | --- |
| Task | Team assignment (routing), with reassignment rounds |
| Inputs | Incident text and metadata; 12 months of historical incidents with team labels; team functional documents; live access to team monitoring databases (logs) |
| Outputs | One team (majority vote), plus generated "enriched discussion" notes |
| Use of history | TF-IDF cosine, top-K neighbours, only their team labels kept; first round only |
| History effect isolated? | No |
| Data | Private, one company, 15 months, size hidden; public side test on MSR 2013 (200 cases) |
| Metrics | Hop-N accuracy, TTE |
| Uncertainty | None reported |
| Cost | None reported |
| Deployment | Yes, two organizations |

- **Is an experimental comparison meaningful on public data?** Not as a full system. Triangle needs team documents and per-team monitoring databases, and its output is a team label, while ours is ranked past tickets and RCA context. The public part of their evaluation is bug assignment on Eclipse/Mozilla with hand-written documents that the paper does not say are released. What is feasible and fair: run their history component (TF-IDF cosine top-K) as a lexical baseline retriever on our data, and state clearly that the rest of Triangle is out of scope because the task differs. Checking the released code (https://aka.ms/triangle-open-source) for the MSR 2013 setup would settle whether more is possible.
- **Weakness or reviewer comment of ours it helps fix:** R1.5 (comparison in inputs, outputs, evaluation); N.1 (history's effect is not isolated even in the paper the reviewer cites); R2.7 (they report no cost, so measured cost is a point in our favour); R3.1 / R3.12 (they report single runs).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

A modest link. The Team Manager Agent is an LLM agent that writes and runs queries against log stores and summarizes noisy logs into evidence (p. 678), at a stated scale of about 600 million logs per day and 20 TB per day (p. 679). The ablation shows this live log evidence is what drives late-round accuracy (Table III, p. 681). The paper only names logs; it does not use traces, metrics, or kernel-level data, and gives no detail on the query generation or its failure rate.

## To verify

- Figures 1-6 could not be read from the text extraction (captions only). Fig. 3 and Fig. 6 values are unknown.
- Tables I-IV were readable, but check Table IV's column alignment in the PDF (the Triangle value 63.2 ran into the next text column) and Table II/III values once against the PDF.
- Quotes were re-spaced by me because extraction merged words; confirm exact wording and the dash characters in the PDF.
- The "26%-36%" relative-gain range and the plus or minus 6.7 point interval are my calculations, not the paper's.
- Conference location and dates are not in the text; not added to the citation.
- The company is not named in the body; "Microsoft" comes from author affiliations only (p. 674).
- I did not open the code link, so I cannot say what it contains (prompts, MSR 2013 team documents, model name).
