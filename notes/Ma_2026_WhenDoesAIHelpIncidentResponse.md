# Good First Messages: which machine messages do on-call engineers act on? (Ma et al., ASE 2026)

## Citation

- **APA:** Ma, M., Wang, R., Bansal, C., Rajmohan, S., Dang, Y., & Zhang, H. (2026). When does AI actually help in incident response? Identifying good first messages in cloud service incidents. In *Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE '26)*, October 12-16, 2026, Munich, Germany (12 pages). ACM. https://doi.org/10.1145/3832783.3837473
- **In-text:** (Ma et al., 2026)
- **PDF:** `referenced-research-papers/Ma_2026_WhenDoesAIHelpIncidentResponse.pdf` (suggested rename: `Ma_2026_WhenDoesAIHelpIncidentResponse.pdf`)
- **Version:** published (ACM proceedings version, CC BY 4.0, ACM ISBN 979-8-4007-2882-2/2026/10, p. 1). Page numbers in these notes are the PDF's own 1-12, not proceedings page numbers.
- **Cite key:** ma2026goodfirstmessages

```bibtex
@inproceedings{ma2026goodfirstmessages,
  author    = {Ma, Minghua and Wang, Rujia and Bansal, Chetan and Rajmohan, Saravan and Dang, Yingnong and Zhang, Hongyu},
  title     = {When Does {AI} Actually Help in Incident Response? Identifying Good First Messages in Cloud Service Incidents},
  booktitle = {Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE '26)},
  year      = {2026},
  address   = {Munich, Germany},
  publisher = {ACM},
  pages     = {},
  doi       = {10.1145/3832783.3837473}
}
```

Author order was read from the ACM Reference Format line and the running header (pp. 1-2), not only from the multi-column title block. Affiliations: the first five authors are Microsoft, Redmond; Hongyu Zhang is Chongqing University. Minghua Ma is marked as corresponding author (p. 1). Proceedings page range is not in the text (see To verify).

## Why it matters for our paper (2-4 lines)

The title sounds like our research question, but the paper studies something different. It asks which machine-posted messages in a live incident thread a human engineer visibly acts on. It does not ask whether retrieved past incidents make LLM root-cause analysis more or less correct. It matters to us for three things: (1) related work, as the closest "does AI output get used" study; (2) one small result where retrieval of past incidents hurts an LLM (the RAG baseline, p. 9), which supports our motivation; (3) a behaviour-based "usefulness" label that answers part of R1.1 / R1.10.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study plus a small method (an LLM ranker) |
| Data source | Private. Incident discussion threads from one large cloud provider's incident management system (Microsoft authors; organization anonymized in the text) (p. 3). Data and code not released (p. 11) |
| Scope (country, system, domain) | 5 cloud services: email, DevOps, analytics, security, database. Sev0 to Sev2 production incidents only (p. 3) |
| Period | January 2022 to March 2026 (p. 3) |
| Sample size (N, unit) | Hidden. "thousands of incidents", "hundreds of thousands" of discussion entries; exact numbers withheld by company policy (p. 3, footnote 1). Labeled subset: "hundreds of incidents", "tens of thousands of messages" (p. 4). Test set size not stated; the Table 4 values fit 56 test incidents (my inference, see weaknesses) |
| Main method | Rule-based pipeline to tag each message with actor type and role; two engineers hand-label at most one "good first message" (GFM) per incident; descriptive statistics; then a one-call GPT-5.2 ranker (σ-rank) to put the GFM near the top |
| Evaluation (metric, baseline) | MRR and Recall@1/3/5 of the GFM among about 20 machine messages. Baselines: random, role prior, TF-IDF+LR, metadata+GBT, all+RF, RAG (retrieve 2 past incidents + LLM), two ablations (p. 8, Table 4 p. 9) |
| Main finding (one line, with number) | Only about 20% of incidents contain any machine message that an engineer visibly acts on (p. 6); σ-rank puts it in the top 3 for 89.3% of test incidents, MRR .785 (p. 9) |

## Section-by-section notes

### Abstract (p. 1)

- Setting: "agentic software operations". AI agents, rule-based automation and humans all post into one shared incident thread. The engineer must find the useful machine messages fast.
- Data: "thousands of production incidents from 5 cloud services over four years (2022 to 2026)".
- Core definition: a **good first message (GFM)** is "the first machine-generated message in an incident discussion thread whose specific content demonstrably influences the on-call engineer's next investigation action" (p. 1).
- Three findings: threads grew 7x (median 4 to 30 messages) while noise fell; AI and automation cover different roles; only about one in five incidents has a GFM and influence depends on message role much more than on who posted it.
- σ-rank puts the GFM in the top 3 of about 20 machine messages 89% of the time and is said to cut noise reading by 7x.
- Claim of novelty: "the first empirical evidence of how deployed AI output is actually consumed during live incidents" (p. 1).

### 1. Introduction (pp. 1-3)

- Motivating story: a Sev1 database incident at 2:13 AM. In five minutes the thread gets 14 machine messages, about 3,200 words. The engineer scans nine, dismisses "a stale AI hypothesis", and acts on one AI message that points to a hotfix deployed twelve minutes earlier (p. 1; Figure 1, p. 2). Note this is one anecdote; the "stale hypothesis" case is not studied later.
- Three actor types: automation (alerts, health snapshots, template runbooks), AI agents (change-correlation engines, diagnostic copilots, routing advisors), humans (p. 2).
- Growth numbers: median thread from 4 messages (about 90 words) in 2022 to over 30 messages (about 1,700 words) by 2026. 95th percentile exceeds 10,000 words (p. 2).
- Three problems named: real-time information overload; conflicting signals from several AI systems; and "no deployment-time evaluation". The third is the gap they claim: AI tools are tested on whether they can diagnose a fault, "but not on whether responders actually use the diagnosis once it appears in a live thread" (p. 2).
- They shift evaluation "from coverage (did the agent post?) to influence (did the responder act on it?)" (p. 2).
- "First" means the earliest message that meets the influence test, not the first message in time (p. 2).
- The label is "deliberately conservative": it only credits visible follow-up (p. 2).
- RQ1 how threads evolve, RQ2 are AI and automation redundant or complementary, RQ3 which machine messages influence humans and when (p. 2).
- Contributions: the GFM problem, the empirical study, and σ-rank (p. 3).

### 2. Study Design (pp. 3-4)

**2.1 Setting and dataset (p. 3)**
- About a dozen first-party AI agents in three families: change-correlation engines, diagnostic copilots (summarize telemetry, propose root-cause hypotheses, suggest queries), routing/triage advisors.
- The agents "read incident metadata, telemetry, change logs, history, and prior automation output" (p. 3). "history" is not explained. It may include past incidents, but the paper never says so and never isolates it.
- Authors admit the AI/automation role split is "partly by design", because agents are built on top of automation output (p. 3).
- Filters: incidents must be postmortem-linked, non-duplicate, non-noise, production, with a thread and at least one human message. Test, synthetic, self-resolving probes and deduplicated alert storms are removed (p. 3).
- 5 services chosen by "stratified purposive sampling": domain diversity, AI adoption between 27% and 61%, and at least 200 Sev0-2 incidents each (p. 3).
- Exact counts are hidden (footnote 1, p. 3).

**2.2 Actor attribution pipeline (pp. 3-4)**
- Layer 1: account-name lists. Resolves about 85% of messages.
- Layer 2: for the other 15%, template mining (3 or more identical skeletons from one author = template automation) and regex matching (25+ AI banner patterns, 16 automation patterns).
- Layer 3: each machine message gets a workflow role from content patterns. Text says 11 roles cover more than 99% of machine messages, but Table 2 lists only 8 (p. 4).
- Validation: two engineers (more than 5 years on-call) reviewed 200 stratified messages. Pipeline agreement with consensus: 99% on actor type, 86% on role. Engineer agreement with each other before discussion: 97% actor type, 88% role (p. 4).

**2.3 GFM labeling (p. 4)**
- Two conditions. Influence: the content is "demonstrably acted upon by a human responder" and the action moves the investigation forward. If the responder "rejects, reverses, or abandons the lead, the message does not qualify". Primacy: no earlier machine message meets the influence condition.
- Evidence must be visible in the thread: the next human message "references, executes, or directly responds to" the machine content.
- At most one GFM per incident.
- Two engineers label all GFMs independently. Agreement 96%, Cohen's kappa 0.89 before reconciliation (p. 4).
- Noise tag: a message with no investigation-relevant technical content. Noise is about content being present, not about usefulness. Noise and actor type come from the pipeline, not from humans (p. 4).
- Labeling cost: 5 to 15 minutes per thread (p. 4).

### 3. Empirical Findings (pp. 4-7)

**3.1 RQ1 (pp. 4-5)**
- Median messages per thread: 4 in 2022-H1 to 30 in the latest period. Word count about 90 to about 1,700. Jump from 4 to 17 messages between 2023-H2 and 2024-H1, when most services first deployed AI agents (p. 4).
- Noise rate per actor: automation 63%, AI agents 48%, humans 26% (p. 4).
- Overall noise fell from about 51% (2022) to about 27% (2025-2026) (p. 4).
- Authors say AI cannot explain this drop, since AI is only about 6% of messages. They call it "a compositional shift, not an effect caused by AI" (p. 5).
- Message share: humans about 50%, automation from about 50% to about 35%, AI 0% to about 6%, "Other" system messages under 1% to about 10% (p. 5).
- Median per incident in 2026-H1: about 2 AI messages, about 11 automation, about 15 human. Over 70% of recent incidents contain an AI message (74% adoption) (p. 5).

**3.2 RQ2 (pp. 5-6)**
- AI message roles: runbook/query 31%, diagnosis/RCA 24%, change correlation 18%, health snapshots 12%. Automation: bookkeeping 34%, health snapshots 26%, runbook/query 18%, alert triggers 6% (p. 6).
- Per-message GFM rate: AI 8.6%, automation 2.7%, so AI is 3.2x more likely per message to be the GFM (p. 6).

**3.3 RQ3 (pp. 6-7)**
- About 20% of labeled incidents contain a GFM (p. 6).
- "Not-noise is not influential": a health snapshot with real CPU and memory values has content but rarely leads to an action (pp. 6-7).
- By role: change notifications 23.5%, routing/owner 10.4%, change correlation 9.5%, diagnosis/RCA 8.7%, bookkeeping under 1% (p. 7).
- Role gives "6x more information gain than actor type" (Finding 6, p. 7). No table backs this.
- Timing: GFMs arrive at a median of 21 minutes after incident creation, non-GFMs at 0.7 minutes. Human response time is 5x longer for GFMs (p. 7). Authors say this is descriptive, not causal.

### 4. Can GFM Be Predicted? σ-rank (pp. 7-8)

- Task: rank the n machine messages of one incident so the GFM is as high as possible (p. 7).
- Phase 1: drop roles with near-zero influence (bookkeeping 0%, system transitions 0.3%, together about 35% of machine messages) using a lookup table from the training set (p. 8).
- Phase 2: one LLM call. Prompt has a task instruction, a checklist of evidence patterns, worked example(s), and an output schema. Output is a JSON score 0-1 plus a rationale per message (p. 8).
- Model: GPT-5.2 through an internal Azure OpenAI deployment, default decoding, 4,000-token output cap, each message truncated to 400 characters (p. 8).
- Important detail: the prompt checklist asks "whether a later human message ran a suggested query, referenced a named deployment/dashboard/runbook, or changed investigation direction after a given machine message" (p. 8). So the ranker appears to read the human replies that define the label. See weaknesses.

### 5. Evaluation (pp. 8-10)

- Split: train on pre-July 2025, test on July 2025 onward (p. 8).
- Metrics are computed only on test incidents that contain a GFM (p. 8).
- Cost: about 3,000 to 6,000 input tokens and up to 4,000 output tokens per incident, "a U.S. cent or two" (p. 8). This is an estimate, not a measured bill.
- RAG baseline: retrieve the 2 most similar training incidents by TF-IDF cosine over thread text, only from incidents with known GFMs, and use them as in-context examples (p. 8).
- Results in Table 4 (p. 9), explained below.
- Ablation: full .785 MRR; without knowledge .734; without knowledge and examples .688 (p. 9).
- Wilcoxon signed-rank on per-incident reciprocal rank: full vs zero-shot p = 0.04; full vs no-knowledge p = 0.18, with about half the incidents tied (p. 9).
- Latency: zero-shot about 7 s, no-knowledge about 19 s, σ-rank about 14 s median (pp. 9-10).

### 6. Discussion and threats (pp. 10-11)

- Among incidents with at least one influential machine message, 73% have several (median 2, mean 3.0, max 17). Only 27% have exactly one (p. 10). So the single-GFM label drops most of the influence events.
- Practice advice: track influence not coverage; suppress bookkeeping messages; prefer specific over fast (p. 10).
- Internal validity: the study is "observational and correlational". "We therefore do not claim that a GFM causes the human action" (p. 10). A randomized test is called infeasible on live Sev0-2 incidents.
- External validity: one organization, 5 services, and the same services are in train and test. No leave-one-service-out test (pp. 10-11).
- Construct validity: influence is "observable thread behavior, not validated cognition" (p. 11).
- Unmeasured context: runbooks, seniority, workload, side channels such as calls and war rooms (p. 11).

### 7. Related Work (p. 11)

- Positions against RCA benchmarks and LLM RCA systems (RCACopilot [7], Triangle [35], LLM triage [31], Ahmed et al. [1], RCAgent [32], Zhang et al. in-context RCA [40]). Their line: these "test whether a model can produce a root-cause analysis or mitigation recommendation in isolation. We ask a different question: after a deployed agent posts a message, does the thread show that the responder used its content?" (p. 11).

### 8. Conclusion and 9. Data Availability (p. 11)

- Repeats the headline numbers.
- "The incident data and source code are proprietary and cannot be released" (p. 11). The full prompt is said to be in supplementary material (p. 8), which we do not have.

## Tables and figures explained

**Table 1 (p. 3), dataset by service.** Median messages per thread, AI adoption rate, relative time-to-mitigate tier.

| Service | Median msgs | AI rate | Relative TTM |
| --- | --- | --- | --- |
| A (email) | 24 | 27% | long |
| B (DevOps) | 18 | 61% | short |
| C (analytics) | 31 | 42% | medium |
| D (security) | 20 | 29% | long |
| E (database) | 43 | 47% | long |

Meaning: time-to-mitigate appears only here, as a coarse tier. It is never related to GFMs. Incident counts per service are hidden.

**Table 2 (p. 4), role taxonomy.** Eight roles with keyword patterns: change correlation, routing/owner, runbook/query, health snapshot, diagnosis/RCA, alert trigger, bookkeeping, change notification.

**Table 3 (p. 5), GFM and non-GFM examples.** Two positive and two negative examples with the human reply. Useful to see how thin the evidence can be. In the second positive example the machine message is only a list of troubleshooting links, and the human says they are "verifying read/write intent on the health page". That counts as a GFM.

**Figure 1 (p. 2).** Example thread. Only the caption is recoverable.

**Figure 2 (p. 5).** Half-year trends: thread volume, noise rate and AI adoption, messages per actor. Plot values not recoverable; numbers come from the text.

**Figure 3 (p. 6).** Role share for AI, role share for automation, and per-message influence rate by role. Caption gives change notifications 23.5% as the top. Other bar values not recoverable beyond those in the text.

**Figure 4 (p. 7).** σ-rank pipeline diagram: filter, then LLM ranker, then top-k.

**Table 4 (p. 9), ranking on the test set.**

| Method | MRR | R@1 | R@3 | R@5 |
| --- | --- | --- | --- | --- |
| Random | .354 | .179 | .411 | .625 |
| Role prior | .637 | .500 | .750 | .821 |
| TF-IDF + LR | .642 | .518 | .732 | .857 |
| GFI-style (meta+GBT) | .555 | .429 | .607 | .804 |
| All + RF | .688 | .571 | .786 | .875 |
| RAG (retrieve+LLM) | .433 | .268 | .518 | .625 |
| σ-rank − knowledge − examples | .688 | .571 | .768 | .911 |
| σ-rank − knowledge | .734 | .625 | .821 | .893 |
| σ-rank (full) | .785 | .696 | .893 | .911 |

What the numbers mean:
- Random already gets R@5 = .625, because there are only about 20 candidates and Phase-1-like filtering is easy. The task has a high floor.
- A lookup table of role base rates (no ML, no text) gets MRR .637 and R@3 .750. So most of the signal is "what kind of message is this".
- A random forest on TF-IDF plus metadata ties the zero-shot LLM at MRR .688. The LLM alone adds nothing over a classic classifier.
- Full σ-rank vs zero-shot LLM: +.097 MRR. R@5 is identical (.911). The gain is only in moving the GFM from positions 2-5 up to 1-3.
- Full σ-rank vs no-knowledge: +.051 MRR, p = 0.18. Not significant. Yet the paper calls empirical knowledge "the decisive component" (p. 9).
- The percentages in the text (6.5%, 12.4%) are relative drops in MRR, not percentage points.
- RAG is the worst learned method: MRR .433, below role prior (.637) and below the zero-shot LLM (.688). Adding two retrieved past incidents as examples costs .255 MRR compared with giving no examples at all. This is the one place where retrieved past incidents are tested, and they hurt.
- "7x reduction" in reading is arithmetic: 3 messages read instead of about 20 (p. 9). It was not measured on engineers.

**Figure 5 (p. 10).** MRR with per-service error bars, and median latency on a log scale. Bar values not recoverable beyond the text.

## Key findings to cite (with page numbers)

- Only about 20% of labeled incidents contain a machine message that an engineer visibly acts on (p. 6).
- Per-message GFM rate: AI agents 8.6%, automation 2.7% (p. 6).
- Per-actor noise rate: automation 63%, AI 48%, humans 26% (p. 4).
- Median thread grew from 4 to 30 messages and about 90 to about 1,700 words, 2022 to 2026 (p. 4).
- AI is about 6% of messages but present in 74% of incidents (p. 5).
- Influence rate by role: change notification 23.5%, routing 10.4%, change correlation 9.5%, diagnosis/RCA 8.7%, bookkeeping under 1% (p. 7).
- GFMs arrive at a median of 21 min vs 0.7 min for non-GFMs (p. 7).
- σ-rank: MRR .785, R@1 .696, R@3 .893, R@5 .911 (p. 9).
- RAG baseline with 2 TF-IDF-retrieved past incidents: MRR .433, below role prior .637 and near random .354 (p. 9).
- 73% of incidents with any influential machine message have more than one (p. 10).
- Label agreement: 96%, Cohen's kappa 0.89 (p. 4).

## Quotable sentences

The extracted text lost most spaces. Spaces are restored below; check wording against the PDF before quoting.

> "A GFM is the first machine-generated message in an incident discussion thread [...] whose specific content demonstrably influences the responder's next investigation action." (p. 2)

> "AI tools are benchmarked on whether they can diagnose a fault [...], but not on whether responders actually use the diagnosis once it appears in a live thread." (p. 2)

> "The rate confirms that 'AI posts in the thread' is a weak proxy for 'AI helped the responder.'" (p. 6)

> "RAG retrieval hurts rather than helps." (p. 9)

> "The retrieved examples often come from a different service or failure mode, introducing misleading scoring anchors that override the LLM's own reasoning." (p. 9)

> "This result suggests that for GFM ranking, domain-level prompt tuning outperforms instance-level retrieval." (p. 9)

> "We therefore do not claim that a GFM causes the human action; an engineer might have reached the same step independently" (p. 10)

> "We therefore use GFMs to measure documented follow-up, not causal impact." (p. 10)

> "The incident data and source code are proprietary and cannot be released due to company confidentiality policy." (p. 11)

## Methodology weaknesses and things glossed over

- **"Help" is not correctness and not speed.** A GFM is a message that a human visibly followed up on. The paper never checks whether the message was right, whether the root cause it named was the true one, or whether incidents with a GFM were mitigated faster. Time-to-mitigate appears only as a tier in Table 1. So the title question is answered with a proxy. This is the main reason it does not cover our question.
- **Harmful AI output is defined away, not measured.** Messages the responder "rejects, reverses, or abandons" are simply not GFMs (p. 4). The intro mentions a "stale AI hypothesis" (p. 1) and "contradictory analyses" (p. 2). There is no count of misleading messages, no wasted-time estimate, no analysis of when AI output sends the engineer the wrong way.
- **Possible label leakage in the ranker.** The prompt checklist asks whether "a later human message" acted on a machine message (p. 8). The label is defined by exactly that human reply. If the ranker sees the human replies, it is detecting the label after the fact, not predicting it. Section 3 ends by asking whether GFMs can be predicted "before the human responds" (p. 7), but the setup does not show that human messages are hidden. Section 4.4 says the call "reads the incident thread" (p. 8). The paper does not resolve this.
- **Tiny test set, not reported.** Every R@k value in Table 4 is a multiple of 1/56 (for example .696 = 39/56, .893 = 50/56, .179 = 10/56). So the test set is very likely 56 incidents. This is my inference; the paper does not state it. On 56 incidents, the full-vs-no-knowledge gap is 4 incidents at R@1 and 3 at R@3.
- **Headline ablation claim is not significant.** "Empirical knowledge is the decisive component" rests on p = 0.18 (p. 9). Only the full vs zero-shot gap reaches p = 0.04, with no correction for multiple tests and a single run.
- **Single LLM run, default decoding.** No repeated runs, no seeds, no variance from the LLM itself. The only spread shown is across services.
- **The RAG baseline is weak, so "retrieval hurts" is a narrow result.** TF-IDF only, k = 2, pool limited to incidents with known GFMs, no relevance threshold, no same-service filter. The explanation (examples from a different service or failure mode) is stated without any measurement of how often that happened. It is also not said whether the RAG prompt keeps the knowledge checklist, so we cannot tell which σ-rank row is the fair control. No dense retriever, no reranker, no varying k.
- **Evaluation only on incidents that have a GFM** (p. 8). In deployment, about 80% of incidents have none, and the ranker would still show a top 3. That false-positive cost is not measured.
- **All real counts are hidden.** "thousands", "hundreds", "tens of thousands". No N for any percentage, so no confidence intervals can be computed.
- **Observational only.** The authors say so. The noise drop and thread growth coincide with AI rollout and other platform changes that cannot be separated (p. 5).
- **Side channels.** Sev0-2 incidents are often handled on calls. A message used on a bridge call leaves no trace and is labeled as not influential. The 20% figure is a lower bound of unknown tightness.
- **Role is a pipeline output with 86% accuracy** (p. 4), and role is the main predictor in RQ3 and the Phase 1 filter. Role errors flow into both.
- **Single-GFM label discards most influence.** 73% of influential incidents have several influential messages (p. 10).
- **Internal inconsistencies.**
  - Table 1 gives Service A a median of 24 messages; the text says medians range "from 14 messages (Service A, email) to 43" (p. 4).
  - 11 roles in the text, 8 in Table 2 (p. 4).
  - Bookkeeping influence is "<1%" (p. 7) and "0%" (p. 8, p. 10).
  - "two fixed" worked examples vs "one worked example" in the prompt structure, both on p. 8.
  - σ-rank per-service std 0.15 is called "lower than" TF-IDF+LR at 0.15 (p. 9).
  - "automation and AI agents together account for roughly half of all messages" (p. 2) vs automation about 35% + AI about 6% (p. 5).
- **"7x faster" is not a user result.** No engineer used σ-rank. No deployment, no time-saved measurement.
- **"6x more information gain"** has no table, no test, no definition of the computation (p. 7).
- **Not reproducible.** Private data, private code, prompt only in supplementary material.

## Open questions the paper leaves

- Is an acted-upon message a correct one? Does a GFM shorten time to mitigate? Not our study directly, but our fault ground truth lets us score correctness, which they cannot.
- When does machine output mislead the responder? They name it and skip it. Our "when does retrieval hurt" framing is exactly this, for retrieved incidents.
- Why did retrieval hurt in their RAG baseline? Wrong service, wrong failure mode, or just a weak retriever? They guess. We can test this with controlled hard negatives and a no-match condition.
- Would retrieval still hurt with a dense retriever, same-service filtering, or a relevance threshold? We can answer this.
- Does the AI agents' own use of "history" (p. 3) help or hurt their diagnosis? Not isolated at all.
- Does σ-rank work if human replies are hidden? Not our question.
- Does anything transfer outside one company? Needs public data, which we have.

## How we can use it

- **Related-work sentence (draft):** "Ma et al. (2026) study which machine-generated messages on-call engineers visibly act on in production incident threads and find that only about one in five incidents contains such a message. Their measure is observed follow-up, not diagnostic correctness, and they do not isolate the effect of retrieved past incidents on root-cause analysis; in their one retrieval experiment, adding two TF-IDF-retrieved past incidents as in-context examples lowered ranking quality (MRR .433 vs .688 with no examples)."
- **Method to borrow:**
  - The behaviour-based definition of usefulness (the responder runs the query, checks the dashboard, follows the runbook) is a concrete rubric for any human judgment of our retrieved tickets.
  - A cheap "prior-only" baseline (their role prior) that turns out to be strong. This supports our plan to include prior-only and label-lookup baselines.
  - Strict temporal train/test split described as mirroring deployment (p. 8).
- **Compare with our results:** No direct numeric comparison is possible. Different task (message ranking vs RCA), different label (human uptake vs fault ground truth), private data. We can only compare direction: retrieval hurt there under a weak retriever; we test under which conditions it hurts for RCA.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: helps. It shows the "does AI actually help" question is live at ASE 2026, and that this paper leaves correctness, harm, and retrieval effects open. It also forces us to word the gap carefully (see below).
  - R1.1 / R1.10: partly. It is a precedent for judging usefulness by engineer behaviour with two raters and kappa 0.89. It also shows the limit: they needed real threads with real responders, which we do not have.
  - R1.5: weak. σ-rank is an incident-level system but for a different task. Cite, do not compare.

**Effect on our gap statement.** Checked item by item against this paper only:
- Telemetry query: not in this paper. The query is thread text. Stays true.
- Time-ordered memory without duplicates: partly present by accident. Retrieval pool is the pre-July-2025 split and the dataset is filtered to non-duplicate incidents (pp. 3, 8). It is not a rolling memory and not studied as a design choice. Our sentence stays true if we mean a memory that grows in time order per query.
- Hard negatives: none. Stays true.
- Prior-only baseline: they have one (role prior), but for message ranking, not RCA. Label-lookup baseline: none.
- Fault ground truth: none. Labels are human uptake. Stays true.
- Study of when retrieval hurts: they report that retrieval hurt once and give an untested reason. That is an observation, not a study of conditions. Our sentence stays true only if worded as "no systematic study of the conditions under which retrieved incidents hurt RCA". A flat "no paper reports retrieval hurting" would be false because of p. 9.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only. The paper uses no telemetry as data; it only analyses discussion text. Two small points carry over. First, the deployed diagnostic copilots summarize telemetry and suggest diagnostic queries (p. 3), and messages with a concrete query or a named deployment are the ones engineers act on. Second, health snapshots with real metric values (CPU, memory) are "not noise" but rarely lead to action, because they do not point to a cause (p. 7). For an LLM agent over traces and metrics this suggests the output should be a specific, checkable next step, not a dump of values. No kernel tracing content.

## To verify

- Proceedings page range: not in the text. Leave `pages` empty until checked on the ACM DL.
- All quotes: spaces were restored by hand because the extraction removed them. Check exact wording and punctuation in the PDF.
- Test set size of 56 incidents is my inference from the Table 4 fractions, not a stated number.
- Table 4 was garbled in extraction (body text ran into the right side of each row). The values above were read row by row and are consistent with the numbers repeated in the text (pp. 8-9), but check the two ablation rows and the dagger marks against the PDF.
- Figures 1, 2, 3 and 5: only captions were recoverable. Any bar or line value not stated in the text is unknown.
- Whether σ-rank's input includes human messages (leak question) cannot be settled from the paper. The supplementary prompt would settle it; we do not have it.
- Whether the RAG baseline prompt includes the knowledge checklist: not stated.
- What "history" means in the agents' inputs (p. 3): not stated.
- "GPT-5.2" is as printed on p. 8.
- Table 1 (24) vs text (14) for Service A median messages: check which is right in the PDF.
