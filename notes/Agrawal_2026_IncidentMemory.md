# Incident Memory (Agrawal & Babu, 2026)

## Citation

- **APA:** Agrawal, A., & Babu, R. S. (2026). Incident Memory: Training-free operational memory through sequential pattern mining and velocity-stratified retrieval. {venue / arXiv id: to verify}.
- **In-text:** (Agrawal & Babu, 2026)
- **PDF:** `referenced-research-papers/Agrawal_2026_IncidentMemory.pdf`
- **Version:** Preprint (not confirmed from the text). The extracted text has no venue line, no arXiv stamp, no date and no DOI. Page numbers here are the 14 pages of this PDF (pp. 1-8 body, 9-10 references, 11-14 appendices A-I). They may differ in any later published version.
- **Cite key:** agrawal2026incidentmemory

```bibtex
@misc{agrawal2026incidentmemory,
  author  = {Agrawal, Adarsh and Babu, Rahul Suresh},
  title   = {Incident Memory: Training-Free Operational Memory through Sequential Pattern Mining and Velocity-Stratified Retrieval},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {},
  note    = {arXiv id, venue and year: to verify (see "To verify")}
}
```

Author names and emails as printed on p. 1: Adarsh Agrawal (adagrawal@cs.stonybrook.edu), Rahul Suresh Babu (rahulsb@bu.edu). The year 2026 and the arXiv id 2609.01616 come from the search metadata only, not from the paper text.

## Why it matters for our paper (2-4 lines)

It is the closest recent paper that uses the words "incident memory" and that talks about stale memory, so reviewers may expect us to cite it (literature, N.1, R1.5). But its staleness number (36%) comes from a synthetic knowledge base with injected stale facts, and its real-data part (UCI ITSM) tests only action-sequence mining, not retrieval of past incidents, not staleness, and not downstream usefulness. So it leaves our candidate questions open: how often a useful earlier incident exists, how old it is, when a look-alike misleads, and whether a system can abstain. We can use it in related work and as a contrast in the discussion.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method / system paper with a mixed synthetic + real evaluation |
| Data source | (1) Synthetic "controlled" corpus: 500 investigation traces, 60 fingerprints, 20 actions, 8 root-cause templates (p. 5). (2) Synthetic knowledge base: 1000 fact units in four velocity classes (pp. 5, 11). (3) Real: UCI ITSM event log (Amaral et al., 2018), anonymized, ServiceNow-derived, CC BY 4.0 (pp. 5, 8, 11) |
| Scope (country, system, domain) | IT service management / incident response. Organization behind the UCI log is anonymized. No software telemetry, no bug tracker |
| Period | Not stated for UCI. Freshness tests use a twelve-month simulation (p. 7, p. 12) |
| Sample size (N, unit) | UCI: 141,712 events, 24,918 incidents, 23,110 traces after dropping traces with fewer than 2 actions; 16,176 train / 6,934 held-out (p. 5) |
| Main method | Three layers: velocity-stratified retrieval with per-class half-lives ("MetricMind"); PrefixSpan sequence mining per incident fingerprint ("Incident Archaeologist"); metric-definition conflict detection by SQL comparison ("Living Glossary") (p. 3) |
| Evaluation (metric, baseline) | Ordered precision (LCS / playbook length), coverage of held-out traces, P@5, stale-fact return rate, conflict F1. Baselines: no playbook, static runbook, frequency order, "LLM-simulated", Claude Haiku generator, no-decay, uniform-decay, flat wiki-style (p. 5) |
| Main finding (one line, with number) | On UCI, 39 mined playbooks appear as ordered subsequences in 84.3% of 6,934 held-out traces (p. 6); on synthetic data, 0% vs 36.0% stale returns, and this 0% is "by construction" (p. 7) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: incident response is a memory problem. Knowledge is rarely stored with "order, freshness, and provenance intact".
- The system is deterministic and needs no model training. Three parts: velocity-stratified retrieval, fingerprint-conditioned PrefixSpan mining, provenance-aware metric definitions.
- UCI ITSM: 141,712 events, 24,918 incidents, 23,110 ordered traces, 39 playbooks, 84.3% coverage of 6,934 held-out incidents.
- Controlled benchmarks: 99.2% ordered playbook precision, "an architectural staleness guarantee versus 36% stale returns for a flat baseline", conflict-detection F1 0.876.
- Claude Haiku baseline on 19 fingerprint groups: 0.661 ordered precision vs 0.985 for PrefixSpan.
- Framing: the result is not that LLMs are weak. It is that repeated incident histories are "low-entropy once conditioned on fingerprint and previous action".
- Note: the abstract puts the UCI numbers and the staleness numbers side by side. A reader can easily think staleness was measured on real data. It was not.

### 1. Introduction (pp. 1-2)

- Operational knowledge is "sequential, temporal, and provenance-sensitive" (p. 1). A memory must recover the steps that worked, keep their order, know which facts expired, and separate metric definitions that look the same in prose.
- Wikis lose freshness; RAG retrieves static chunks without time validity or action order; LLM agents for RCA hallucinate and explore incompletely (cites Kim et al., 2026) (p. 1).
- Proposed default: before generating a new plan, check whether the organization already has reliable memory of similar failures (p. 1).
- Entropy argument on the controlled corpus: next-action entropy drops from 3.79 bits to 3.03 bits given the fingerprint, and to 1.92 bits given fingerprint plus previous action. The previous action adds 1.10 bits, more than the 0.76 bits from the fingerprint (p. 1). 1.92 bits is about 3.8 "effective continuations". Meaning: once you know the incident type and the last step, there are on average fewer than four likely next steps.
- "Training-free" means the memory layer has no gradient updates. The embedding model is a frozen pretrained model (p. 2).
- The evaluation is split on purpose: controlled (synthetic) data where oracle labels are needed, real logs for transfer of the mining pipeline only (p. 2).
- Contributions (p. 2): the architecture; the entropy analysis; the mixed evaluation, including the Haiku baseline (Wilcoxon p = 0.000196).

### 2. Related Work (pp. 2-3)

- AIOps and incident agents: surveys, empirical incident studies (Yan et al., 2025; Ranganathan et al., 2025; Chu et al., 2025), LLM RCA systems. The authors call their system complementary: it gives grounded context to an agent (p. 2).
- Retrieval and freshness: RAG surveys list freshness as an open problem. Their addition: facts age at different rates, so one decay parameter or a recency sort is not enough (p. 2).
- Sequential mining: PrefixSpan (Pei et al., 2001). Key point: investigation actions are "not exchangeable", order matters (p. 2).
- Agent memory: Generative Agents, Reflexion, MemGPT. Those learn what to remember; this paper is about how to organize already-recorded traces (pp. 2-3).
- Process discovery: alpha / inductive / heuristics miners produce one branching model. They use PrefixSpan instead because each failure mode needs its own path and responders need one replay-ready sequence (p. 3).
- Missing from related work: no citation of incident-retrieval or similar-incident systems, duplicate bug report retrieval, or historical-incident RCA systems other than Chen et al. (2024). There is no comparison with any incident-level retrieval system.

### 3. Incident Memory (pp. 3-4)

**MetricMind (velocity-stratified retrieval) (p. 3).**
- Each knowledge unit gets one of four "velocity classes": structural, behavioral, contextual, ephemeral. Half-lives: 5 years, 2 years, 90 days, 7 days.
- Score (Eq. 1): R(k,t) = sim(q, e_k) * exp(-ln2 * (t - t_k) / tau_v(k)). In words: embedding similarity times an exponential age penalty, where the half-life depends on the class.
- The class is set by metadata rules at ingestion, not by a classifier. Examples: schema DDL is structural, seasonal analysis is behavioral, team-process docs are contextual, incident-specific notes are ephemeral.
- "Temporal dominance": inside each topic group, only the freshest non-expired unit per velocity class is returned. Old facts stay stored for audit but do not surface.
- So "velocity-stratified retrieval" = similarity search + class-specific age decay + a hard "newest wins within a topic group" filter.
- How topic groups are formed is not explained.

**Incident Archaeologist (playbook mining) (p. 3).**
- An investigation trace is T = (f, <a1..an>, r, d): fingerprint, ordered actions, resolution status, duration (Eq. 2).
- Fingerprint = hash of four fields: triggering metric, anomaly direction, magnitude bucket, time-of-week slot. "60 unique fingerprints in the controlled corpus; 47 in UCI ITSM after trace-length filtering" (p. 3).
- The paper says groups average 8.3 traces "in UCI". This does not fit UCI (23,110 traces / 47 groups is about 492). It fits the controlled corpus (500 / 60 = 8.3). Probably a labeling error.
- Resolved traces are grouped by fingerprint. PrefixSpan mines frequent ordered subsequences. Patterns are filtered by support and confidence. The longest high-confidence pattern is stored as the playbook. Lookup is a hash lookup.
- Anti-skills: actions that appear much more often in slow traces of the same fingerprint are stored as warnings.
- Example (p. 3): for a "payments-latency-spike" fingerprint, 23 resolved traces give the playbook check_upstream_deps -> validate_schema -> rollback_deploy -> verify_metrics, with anti-skill restart_service ("appears in 73% of slow traces, avg. 12 min wasted"). This example looks like it is from the synthetic corpus; the paper does not say.

**Living Glossary (p. 3).** Two metric definitions conflict when they share a name but their executable SQL differs (Eq. 3). Conflicts are ranked by provenance, citation count and recency. The loser is archived, not deleted.

**Query flow (p. 3).** New alert -> compute fingerprint -> Layer 1 returns fresh context -> Layer 2 returns the playbook and anti-skills for that fingerprint -> Layer 3 flags unresolved definition conflicts. One structured response.

What the memory stores, in short: (1) free-text fact units with timestamp, class and embedding; (2) one ordered action sequence per fingerprint with support counts, plus anti-skill actions; (3) metric definitions with SQL and provenance. It does not store or retrieve whole past incidents or tickets.

### 4. Why Exact Sequential Memory Fits (p. 4)

- Table 1 (controlled corpus): H(A) = 3.79 bits; H(A|F) = 3.03 bits (20.1% reduction); H(A_t | F, A_{t-1}) = 1.92 bits (49.3% reduction).
- Mutual information: I(A;F) + I(A_t; A_{t-1} | F) = 0.76 + 1.10 = 1.86 bits (Eq. 4). Appendix H prints the total as 1.87 (p. 14).
- UCI numbers in the same section: 9 unique actions, 107 fingerprint groups, 23,110 traces. Conditional entropy 1.25 bits, down from H(A) = 2.44 bits, "a 49.0% total reduction". The authors say this matches the synthetic result and shows low entropy "is not an artifact of synthetic generation" (p. 4).
- Problems: (a) 107 fingerprint groups here vs 47 on p. 3. (b) Appendix H (p. 14) says extending the entropy calculation to real UCI data is left to future work, which contradicts this paragraph. (c) UCI has only 9 actions, so the unconditional entropy is already low (max possible is log2(9) = 3.17 bits). A low-entropy action space partly comes from the authors' own mapping of events into 9 coarse actions.

### 5. Experimental Design (p. 5)

- Controlled benchmark: 500 traces, 60 fingerprint types, 20 actions, 8 root-cause templates. Knowledge base: 1000 fact units embedded with Amazon Titan Text Embeddings V2 (1024-dim). The generator follows "recurring mitigation patterns and long-tail incident frequencies" motivated by published incident studies.
- UCI ITSM: "an anonymized ServiceNow-derived dataset with 141,712 events across 24,918 incidents". An adapter "maps state changes, reassignments, knowledge-base use, and resolution events into a finite investigation vocabulary". Appendix A adds "related-problem links" (p. 11).
- So an "incident" in UCI is one ServiceNow incident ticket (a service-desk case) and an "event" is one logged update to that ticket. An "investigation action" is a ticket workflow step such as a state change or reassignment. It is not a diagnostic step like "check upstream dependencies".
- Traces with fewer than two actions are removed: 23,110 traces, mean length 5.32. Split: 16,176 train / 6,934 held-out (70/30). The paper does not say whether the split is by time or random.
- Coverage: fraction of held-out traces in which a mined playbook appears as an ordered subsequence. Partial coverage: "substantial ordered overlap when the trace diverges" (no threshold given).
- Ordered precision: longest common subsequence between playbook and trace, divided by playbook length.
- Baselines: no playbook, static runbook, frequency baseline (correct actions in corpus-frequency order), Claude Haiku generator on 19 groups, no-decay retrieval, uniform-decay retrieval, flat wiki-style freshness baseline.
- Defaults: PrefixSpan minimum support sigma = 3, confidence threshold gamma = 0.6.

### 6. Results (pp. 5-7)

**6.1 Ordered playbooks vs generated and static (p. 5).**
- Table 3 (controlled): PrefixSpan ordered precision 0.992, hit 96.5%, time 16.65 min. Static runbook 0.532 / 100.0% / 37.01 min. Frequency baseline 0.453 / 96.5% / 31.39 min. No playbook 0.000 / 0.0% / 39.14 min.
- The frequency baseline has 0.986 unordered precision but 0.453 ordered precision. Meaning: it picks the right steps but in the wrong order. This "order gap" is the paper's main phenomenon.
- Haiku check (Table 4): 19 fingerprint groups, 10 examples each. PrefixSpan 0.985 ordered / 0.990 unordered. Claude Haiku 0.661 ordered / 0.605 unordered. Paired Wilcoxon p = 0.000196.
- The comparison is "intentionally asymmetric": PrefixSpan uses all training traces per group (median 25); the LLM gets 10 exemplars.

**6.2 Real ITSM logs (p. 6).**
- Table 5: 39 playbooks; exact held-out coverage 75.1%; partial 9.2%; total 84.3%; no-playbook rate 0.3%.
- Playbooks average 3.8 steps (range 3 to 7); each belongs to one fingerprint group.
- 94 anti-skills across 35 fingerprint groups. Traces with detected anti-skills "resolve 10x slower on average" (Mann-Whitney p < 0.01 for 5 of 6 detected actions, mean Cohen's d = 0.97). The authors state this is observational: harder incidents may both take longer and need more steps.
- Held-out ordered precision: mean 0.934. Playbooks explain 73.4% of trace actions on average (LCS / trace length).
- "We do not claim causal MTTR reduction from UCI." The knowledge-base-use flag is confounded by difficulty.
- The 15.7% uncovered traces are said to split "roughly equally" between rare fingerprints (fewer than 3 training traces) and multi-root-cause incidents. The system is said to "withhold guidance" in these cases.
- 2^1.25 = about 2.4 effective continuations per step on UCI is given as the reason for the coverage ceiling.

**6.3 Freshness and conflict handling (pp. 6-7).**
- Retrieval P@5: velocity decay 0.532, no decay 0.457, uniform decay 0.394 (Table 6).
- Multi-seed test: velocity better than no decay (p = 7.8e-5, one-sided) and uniform decay (p < 1e-6).
- Staleness: "The staleness result is by construction but important: temporal dominance does not surface facts contradicted by fresher evidence, while the flat wiki-style baseline returns stale facts in 36% of tested cases" (p. 7).
- Living Glossary: 100% recall on 74 injected conflicts, precision 0.779, F1 0.876. Text-only detection: F1 0.751. Real-world conflict detection "remains future work".

**6.4 Ablations (p. 7).** Shapley-style analysis (Table 7): fingerprint matching 0.433, sequential mining 0.382, provenance SQL 0.124, velocity classification 0.061. On UCI, varying sigma from 2 to 5 gives coverage between 78% and 87%.

**6.5 Statistical robustness (p. 7).** 30 seeds, Bonferroni alpha = 0.01 (Table 8). All four comparisons pass; all Cohen's d > 0.8.

### 7. Discussion (pp. 7-8)

- The system is "intentionally narrower than a general RCA agent". It assumes recurring failure modes and available traces (p. 7).
- It can be a tool for an LLM agent: fetch fresh context, the playbook, anti-skills and provenance; the LLM explains and adapts (p. 8).
- The authors accept that the LLM baseline uses one prompt protocol and that stronger agents may close the gap for novel incidents (p. 8).
- Claim for the 84.3% covered incidents: "the underlying structure is deterministic: there is a fixed ordered procedure that works" and "additional reasoning adds no value beyond correct replay" (p. 8). This is stronger than the evidence. Coverage shows the sequence appeared in the ticket history, not that it "works".
- Cold start (Figure 5): 50% coverage after about 10 traces per fingerprint group, plateau near 75% by 100 traces; bootstrap (1000 iterations) mean overlap 0.87 with the full-corpus solution. "At 10 incidents per week, 50% playbook coverage is reached in the first week" (p. 8).

### 8. Conclusion (p. 8)

Restates the framing: incident response as training-free operational memory; exact sequential memory beats open-ended generation when traces are low-entropy.

### Limitations (p. 8)

- Works best when incidents recur and use a consistent action vocabulary. Rare fingerprints, mixed root causes and changing procedures remain hard.
- UCI validates ordered sequence coverage, "not causal reduction in resolution time". Deployment studies are needed.
- Controlled traces "cannot substitute for production evaluation".
- The freshness layer depends on a correct velocity class. A short-lived workaround wrongly marked structural would live too long.
- Playbook drift: "If infrastructure changes render a previously effective playbook suboptimal, the system currently has no mechanism to detect this drift beyond decreasing support counts in new traces."
- The LLM comparison uses a fixed prompt protocol.

### Ethical Considerations (pp. 8-9)

UCI log is anonymized, CC BY 4.0; only aggregate mining. Controlled traces are synthetic and "may encode assumptions about incident practice". Deployment needs access controls.

### Appendices (pp. 11-14)

- **A. Evaluation artifacts (p. 11).** Table 9 repeats the artifact list. The controlled corpus is used only where ground truth is needed: action order, injected stale facts, injected metric conflicts, ablations.
- **B. Real-data details (p. 11).** Table 10 adds: median trace length 5.0, max 40 actions, "average subsequence coverage 84.9%" (not defined). Table 11 playbook taxonomy: quick resolution N=19, length 3.32, confidence 0.876; escalation N=17, 4.47, 0.605; vendor N=1, 7.00, 0.556; deep investigation N=2, 6.00, 0.524. Coverage is uneven: high-frequency groups have near-complete coverage; the long tail of rare fingerprints "accounts for most of the 15.7% uncovered incidents".
- **C. Controlled results (pp. 11-12).** Table 12 summary. It gives "LLM-simulated precision 41.7%", a baseline that is in Table 8 but not in Table 3. Figure 6 (memory accumulation) is "a controlled sanity check rather than a universal cold-start guarantee".
- **D. Temporal freshness (p. 12).** Example of the two extremes: "the orders table is partitioned by date" (structural) vs "the deployment pipeline is frozen until Friday" (ephemeral). Figure 9: as the knowledge base grows from 100 to 5000 units, baselines without temporal filtering return "20 to 40% stale facts"; the velocity system stays at 0%. Figure 10: coverage reaches 50% at about 10 traces and plateaus near 75% "by 50 traces" (Figure 5 caption says 100).
- **E. Sensitivity (pp. 12-13).** Table 13: min support 2 to 8 (below 3 gives spurious patterns, above 5 misses rare fingerprints); confidence 0.4 to 0.9 (coverage drops above 0.7); half-life scale 0.5x to 2x (P@5 varies by 0.03); conflict threshold 0.5% to 3%; anti-skill percentile 70th to 95th. Shapley values use 24 ablation permutations (Table 14). Default conflict threshold theta = 1.0%.
- **F. Embedding check (p. 13).** A t-SNE plot only. The text says the four clusters match the four velocity classes.
- **G. Algorithms (pp. 13-14).** Pseudocode for mining, velocity-stratified retrieval and conflict detection. Fingerprint groups are "typically" 5 to 50 traces.
- **H. Entropy calculation (p. 14).** Computed on the full controlled corpus. Sequential context gives 59% of total information (1.10 of 1.87 bits). The generator is Zipfian with 8 root-cause templates. UCI extension "we leave to future work".
- **I. Notation (p. 14).** Symbol table.

## Tables and figures explained

- **Table 1 (p. 4), entropy.** Units are bits. 3.79 bits with 20 actions (max 4.32) means actions are fairly spread out when nothing is known. 1.92 bits means about 3.8 likely next actions. This comes from a synthetic generator built from 8 templates, so the low entropy is largely a property of the generator.
- **Table 3 (p. 5), controlled playbooks.** Ordered precision is a 0-1 ratio. 0.992 vs 0.532 (static) and 0.453 (frequency order) is a large gap, but the data were generated from fixed templates, so a sequence miner recovering the template order is expected. "Time" (16.65 vs 39.14 min) is a simulated resolution time; how it is computed is not explained. "Hit" is not defined. The text on p. 5 says PrefixSpan reaches 1.000 on both ordered and unordered precision, while the table says 0.992.
- **Table 4 (p. 5), Haiku.** 0.985 vs 0.661 ordered precision on 19 groups. The LLM saw 10 traces; PrefixSpan saw a median of 25. Haiku's unordered precision (0.605) is lower than its ordered precision (0.661), which is odd: an order-aware score should normally not exceed the order-free one. Metric definitions for this table are not given. The footer includes a cost ratio that is garbled in the text extraction.
- **Table 5 / Table 10 (pp. 6, 11), UCI.** 75.1% exact + 9.2% partial = 84.3% of 6,934 held-out traces contain the playbook of their group as an ordered subsequence. Meaning: a 3 to 4 step sequence over a 9-action vocabulary shows up in most ticket histories. There is no baseline for this number (for example the single most common global sequence, or a random 3-step sequence), so we cannot tell how much the fingerprint conditioning adds on real data.
- **Table 6 (p. 7), freshness.** P@5 0.532 vs 0.457 (no decay) is +0.075 absolute. Uniform decay (0.394) is worse than no decay, which the authors explain as one rate over-aging stable facts. Stale return 0.0% vs 36.0%: the 0% is guaranteed by the filter design, and the 36% is for one "flat wiki-style" baseline on injected stale facts. It is not an observed rate in any real organization.
- **Table 7 / 14 (pp. 7, 13), Shapley.** Values sum to 1.0. The "value" being shared is not defined, and the components affect different metrics (precision, F1, retrieval), so the single ranking is hard to interpret. Removing fingerprint matching drops precision from 99.2% to 56.7%.
- **Table 8 (p. 7), significance.** 30 seeds on synthetic data. PrefixSpan vs static: p = 3.7e-5, d = 2.56. PrefixSpan vs LLM-sim: p = 5.1e-4, d = 2.69. Velocity vs no-decay: p = 1.6e-4 (t-test), d = 0.91. Velocity vs uniform: p < 1e-6, d = 2.14. Seeds vary the synthetic generator, so this shows stability of a simulation, not variation across real systems.
- **Table 11 (p. 11), playbook types.** Escalation, vendor and deep-investigation playbooks have confidence 0.52 to 0.61, close to or below the stated threshold 0.6. Two of the four rows are below 0.6.
- **Figures 1-11.** Not recoverable from the text extraction. Only captions were read. Figure 9 caption: baselines return 20 to 40% stale facts as the corpus grows from 100 to 5000 units (p. 12). Figures 5 and 10 captions: 50% coverage at about 10 traces per group, plateau near 75% (pp. 8, 12).

## Key findings to cite (with page numbers)

- UCI ITSM: 141,712 events, 24,918 incidents, 23,110 traces of mean length 5.32, split 16,176 / 6,934 (p. 5).
- 39 mined playbooks cover 84.3% of held-out traces (75.1% exact, 9.2% partial); no-playbook rate 0.3% (p. 6).
- Held-out ordered precision on UCI: mean 0.934; playbooks explain 73.4% of trace actions (p. 6).
- Traces with detected anti-skills resolve 10x slower on average (observational; mean Cohen's d = 0.97) (p. 6).
- Controlled: 99.2% ordered precision vs 53.2% static runbook and 45.3% frequency order (pp. 5, 11).
- Claude Haiku 0.661 vs PrefixSpan 0.985 ordered precision on 19 groups, Wilcoxon p = 0.000196 (p. 5).
- Next-action entropy 3.79 -> 3.03 -> 1.92 bits on the controlled corpus (p. 4).
- Velocity-stratified P@5 0.532 vs 0.457 (no decay) vs 0.394 (uniform decay) (pp. 6-7).
- Stale fact return 0.0% vs 36.0% for a flat wiki-style baseline, with the 0% "by construction" (p. 7).
- Conflict detection: recall 100% on 74 injected conflicts, precision 0.779, F1 0.876 vs 0.751 text-only (p. 7).
- Half-lives: 5 years, 2 years, 90 days, 7 days (p. 3).

## Quotable sentences

> "Incident response is a memory problem: teams accumulate tickets, traces, postmortems, and wiki pages, but the knowledge needed for the next incident is rarely stored with its order, freshness, and provenance intact." (p. 1)

> "The staleness result is by construction but important: temporal dominance does not surface facts contradicted by fresher evidence, while the flat wiki-style baseline returns stale facts in 36% of tested cases." (p. 7)

> "We do not claim causal MTTR reduction from UCI." (p. 6)

> "Controlled traces are necessary for oracle labels on order, freshness, and conflicts, but they cannot substitute for production evaluation." (p. 8)

> "If infrastructure changes render a previously effective playbook suboptimal, the system currently has no mechanism to detect this drift beyond decreasing support counts in new traces." (p. 8)

> "Operational facts age at different rates, so retrieval requires more than recency sorting or a single decay parameter." (p. 2)

(Spaces between words were restored by hand because the text extraction dropped many of them. Check exact wording against the PDF before quoting.)

## Methodology weaknesses and things glossed over

- Staleness is never measured on real data. "Stale" means a fact contradicted by a fresher fact in the same topic group, and the stale facts were injected into a synthetic 1000-unit knowledge base (pp. 7, 11). The 36% depends fully on how many stale facts were injected and how the baseline was built. The 0% is a design guarantee, not a finding.
- The UCI study does not test retrieval at all. No query, no ranking, no past incident returned. It only checks whether a mined sequence appears in later ticket histories.
- The fingerprint on UCI is not explained. The fingerprint is defined from a triggering metric, anomaly direction, magnitude bucket and time-of-week slot (p. 3). The UCI log is a ticket workflow log and has no metric anomalies. The paper never says which UCI fields make the fingerprint.
- Fingerprint count on UCI is inconsistent: 47 (p. 3) vs 107 groups (p. 4). The "8.3 traces per group in UCI" (p. 3) matches the synthetic corpus instead.
- UCI "actions" are ticket workflow events (state change, reassignment, KB use, resolution). Finding that "state changes then resolution" recurs is close to describing the ServiceNow workflow itself. Calling these "playbooks" and "investigations" overstates it.
- No baseline for coverage on UCI. With 9 actions and 3 to 4 step playbooks in traces of mean length 5.32, a generic most-frequent sequence might also score high.
- Train / held-out split is not described as temporal. If it is random, later incidents can teach the miner about earlier ones. Time order is claimed in the design ("updates ... as new incidents arrive", p. 2) but not shown in the evaluation.
- The "withholds guidance" claim is not supported. No-playbook rate is 0.3% but 15.7% of traces are uncovered (p. 6). So in about 15% of held-out traces the system did return a playbook that did not fully match. Abstention quality is not measured.
- The explanation of the 15.7% is inconsistent: "roughly equally" between rare fingerprints and multi-root-cause incidents (p. 6) vs the long tail "accounts for most" (p. 11). And rare fingerprints with no playbook should be the 0.3%, not half of 15.7%.
- Coverage is not usefulness. A playbook matching what people did does not show it was the right or fastest thing to do. No human judgment, no downstream RCA accuracy, no resolution-time effect. The authors admit the last one.
- No harm is measured. The anti-skill result (10x slower) is correlational and the authors say so. There is no test of a wrong or stale playbook misleading a responder or an LLM.
- Entropy on UCI is reported in Section 4 (p. 4) but Appendix H says it is future work (p. 14).
- Playbook mean length: text says 3.8 (p. 6); Table 11 rows give a weighted mean of about 4.05 (my calculation from N and length columns).
- Table 3 says 0.992 ordered precision; the text says 1.000 (p. 5). The "LLM-simulated" baseline (41.7%) is never described.
- The Haiku check is small (19 groups), uses one prompt, gives the LLM fewer examples, and it is not stated which corpus it runs on. Model version, prompt and temperature are not given.
- Velocity classes are assigned by hand-written metadata rules. No test of rule accuracy. On real tickets nobody labels a comment "ephemeral".
- Relevance labels for P@5 and the definition of "topic group" are not given.
- Simulated resolution time in Table 3 has no described model.
- No code, data or prompt release is mentioned. The synthetic generator is not available from the text.
- Related work skips incident-retrieval and duplicate-report literature, and there is no comparison with any such system.

## Open questions the paper leaves

- How often does stale memory actually get retrieved in a real tracker, and how old are the useful precedents? — Yes, this is exactly what a real-data study on public issue trackers could measure.
- Does a retrieved earlier incident help or hurt a downstream task (RCA, fix localization)? — Yes, our framing (a) targets this; this paper measures neither.
- Can a system abstain when no good precedent exists, and how good is that decision? — Yes. Here abstention is only a support threshold and its quality is not evaluated.
- Look-alike incidents with different causes: the paper handles them only by exact fingerprint hashing. What happens with near-miss matches? — Yes, our hard-negative / distractor work addresses this.
- How should playbook or precedent drift be detected after a system changes? — Partly. Fix commits and version tags in bug trackers give a real signal for "the world changed".
- Do the four half-lives hold in practice? Is the age-usefulness curve really class-dependent? — A real-data study can estimate usefulness against precedent age empirically.
- Does the result survive a strict time-ordered split? — We can enforce this in our own study.
- Does anything hold for free-text reports, where there is no clean fingerprint and no fixed action vocabulary? — Open; our Jira corpus is exactly this case.

## How we can use it

- **Related-work sentence (draft):** "Agrawal and Babu (2026) treat incident response as a memory problem and add class-specific decay so that short-lived facts expire faster than structural ones; however, their staleness result (0% vs 36% stale returns) holds by construction on a synthetic knowledge base, and their real-data validation on the UCI ITSM log covers action-sequence mining only, without retrieval of past incidents or any downstream outcome."
- **Method to borrow:**
  - The idea that memory items age at different rates. We could test it empirically: plot usefulness of a retrieved precedent against its age, split by item type.
  - "Temporal dominance" (newest item wins inside a group) as a simple baseline against plain recency sorting and no decay.
  - The entropy framing to say how repetitive a corpus is before claiming memory helps.
  - Their explicit split of "oracle labels on synthetic data" from "transfer on real data" is a clean way to present a mixed evaluation, and a warning: reviewers will ask which claims rest on which.
- **Compare with our results:** No directly comparable numbers. They report sequence coverage and P@5 on synthetic facts; we report Hit@k on incident retrieval. A fair contrast is qualitative: they assume exact fingerprint matches, we study retrieval under look-alike distractors.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: shows the gap. The nearest "incident memory" paper does not measure precedent existence, precedent age, misleading memory, or abstention on real data. A study that does is new relative to it.
  - R1.1: it is an example of a paper that stops at coverage and admits it cannot claim usefulness (p. 6, p. 8). We can cite it for the missing downstream evaluation.
  - R1.5: it is an incident-level memory system we should name, with the note that it retrieves playbooks by exact hash, not similar incidents, so a head-to-head run is not meaningful on our data.
  - R1.3 / R2.4: another case where the headline claims rest on synthetic data and the real part is narrow.

**Transfer of its staleness findings to bug reports with fix commits (my assessment, not from the paper):**
- The 36% figure does not transfer. It is a property of an injected synthetic benchmark and one baseline.
- The definition does not transfer directly. Here "stale" means "replaced by a newer fact in the same topic group". For bug reports, stale would mean the earlier resolved issue no longer applies because the code, version or configuration changed. Nothing in a tracker marks which issue supersedes which, so staleness has to be inferred, for example from fix commits touching the same files, version fields, or duplicate links.
- The half-lives (7 days to 5 years) are design choices with no empirical fit. They cannot be reused as facts.
- The idea that transfers is the hypothesis: usefulness of a precedent decays with age, and at different rates for different kinds of content. Bug trackers with fix commits could test this with real timestamps.
- The UCI dataset itself is not suited to our staleness question: it has no text, no fix, and no link between incidents except "related-problem links".

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only. The fingerprint is built from a triggering metric, anomaly direction and magnitude bucket (p. 3), which is a metric-anomaly signature, but the paper never uses real metrics, logs or traces. The entropy argument (next diagnostic action is predictable given incident type and previous action) could be checked on agent tool-call sequences in trace-analysis agents: if next-step entropy is low, a mined step order may do as well as free LLM planning. No kernel tracing or performance analysis content.

## To verify

- arXiv id (2609.01616 from search metadata), submission date, year and venue: none appear in the extracted text. The Limitations and Ethical Considerations sections and the reference style suggest an ACL-style template, but no venue is stated.
- Title spelling: the title line prints "IncidentMemory" (joined) while the body uses "Incident Memory". Check the PDF.
- Table 4 footer: the cost ratio is garbled ("cost>10 6:1"). Probably "cost > 10^6 : 1" but do not cite without checking the PDF.
- All figures (1-11) could not be read; only captions. Figure 9's stale-rate curve and Figures 5/10 cold-start curves need the PDF.
- Fingerprint groups on UCI: 47 (p. 3) vs 107 (p. 4). Check the PDF for which is correct.
- "Groups average 8.3 traces in UCI" (p. 3): check wording in the PDF.
- Table 3 PrefixSpan row is run together in the extraction ("96.5%0.992"): hit 96.5%, precision 0.992. Confirm.
- Table 8 p-values are split across columns in the extraction (3.7e-5, 5.1e-4, 1.6e-4, <1e-6). Confirm exponents.
- Plateau point of the cold-start curve: "by 100 traces" (Figure 5, p. 8) vs "by 50 traces" (Figure 10, p. 12).
- UCI ITSM field list, time period and true origin: not in this paper. Check the dataset page (Amaral, Fantinato & Peres, 2018, "Incident management process enriched event log", UCI Machine Learning Repository) before describing fields.
- Whether the train / held-out split is chronological: not stated.
- Quotes were re-spaced by hand; confirm exact wording in the PDF.
