# OpsHarness: a self-evolving harness for RCA (Huang et al., 2026)

## Citation

- **APA:** Huang, H., Lyu, J., Jiang, Z., Liu, J., He, X., Zhang, T., Xiang, W., & Lyu, M. (2026). From general agents to RCA experts: A self-evolving harness for root cause analysis. *Preprint* (venue and arXiv id: to verify).
- **In-text:** (Huang et al., 2026)
- **PDF:** `referenced-research-papers/Huang_2026_OpsHarness.pdf`
- **Version:** Preprint, 12 pages, IEEE two-column layout. No venue, DOI, or arXiv id is printed in the extracted text. Page numbers below are the PDF pages (1-12) and may differ in a published version.
- **Cite key:** huang2026opsharness

```bibtex
@misc{huang2026opsharness,
  author  = {Huang, Haiyu and Lyu, Jiewei and Jiang, Zhihan and Liu, Jinyang and He, Xiao and Zhang, Tieying and Xiang, Wu and Lyu, Michael},
  title   = {From General Agents to RCA Experts: A Self-Evolving Harness for Root Cause Analysis},
  year    = {2026},
  note    = {Preprint. arXiv id, venue, pages, DOI: to verify}
}
```

Author names and affiliations are from p. 1 (CUHK, ByteDance, one individual researcher). The year is inferred from reference access dates ("accessed: 2026-07-01", p. 12); it is not printed on the title page.

## Why it matters for our paper (2–4 lines)

This is the closest recent "memory from past diagnoses helps RCA" paper. It runs on public telemetry benchmarks with fault ground truth (OpenRCA, RCAEval), which is the setting of our framing (a). Its own Table II shows that retrieving raw past cases (the ICL baseline) helps weak models and hurts strong ones, but the authors do not study this. It has no nearest-past-case label lookup baseline, no repeated runs, and no confidence intervals. Use in: related work, the motivation for "when does memory help or hurt", and the comparison with incident-level systems (N.1, R1.5, R2.7).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method (system) paper with empirical evaluation |
| Data source | OpenRCA (335 cases, public), RCAEval (270 cases, public), one private industrial dataset from "Company A" (88 confirmed anomalies) (p. 7) |
| Scope (country, system, domain) | Microservice / enterprise systems: Telecom, Bank, Market (OpenRCA); Online Boutique, Sock Shop, Train Ticket (RCAEval); a production cloud system (p. 7) |
| Period | Not stated for the benchmarks. Case studies mention "June 15" and "June 21" with no year (pp. 3-4) |
| Sample size (N, unit) | 605 public cases; last 20% in time order is the test set, so about 67 + 54 = 121 test cases (my arithmetic from p. 7). Industrial: 88 anomalies, 773,340 data points (p. 7) |
| Main method | A layer ("harness") around Codex / Claude Code. It stores text knowledge in four tiers plus tool descriptions. After each diagnosis it mines labelled trajectories into edits, and accepts an edit only if it passes two checks (pp. 4-7) |
| Evaluation (metric, baseline) | A@1, A@3, Avg Score (partial credit); tokens and seconds per case. Baselines: RCA-Agent, mABC, Direct (bare agent), ICL (3 retrieved correct rollouts), OpsHarness (no-evolve) (p. 8) |
| Main finding (one line, with number) | Averaged over 4 backbones, Final A@1 is 59.0% for OpsHarness vs 36.1% for the bare agent, 38.4% for ICL and 41.4% (stated) for no-evolve (p. 9) |

## Section-by-section notes

### Abstract (p. 1)

- Claim 1: a general coding agent (Codex, Claude Code) now often beats RCA agents built from scratch.
- Claim 2: the remaining gap comes from the "harness", the layer outside the agent that gives it tools, knowledge and control logic.
- Claim 3: the harness should "self-evolve", meaning it collects system-specific experience from past diagnoses.
- Headline: "59.0% top-1 accuracy, improving over a bare general agent by 63.4% and over baseline RCA agents by 4.02×" (p. 1).
- What the headline means: 63.4% is a relative gain (59.0 / 36.1 = 1.634). In absolute terms it is +22.9 points. The "4.02×" only reproduces if it is the relative gain over the mean of the two specialized agents: (59.0 - 11.75) / 11.75 = 4.02, where 11.75 is the mean of 17.9 and 5.6. That is my reconstruction; the paper does not show the formula. So OpsHarness is about 5 times that mean, or 3.3 times RCA-Agent alone.

### I. Introduction (pp. 1-2)

- RCA means finding the cause of an incident from metrics, logs and traces (p. 1).
- On the same backbone (GPT-5.5), bare Codex answers "45% of OpenRCA queries" vs "32%" for RCA-Agent from the OpenRCA paper (p. 1).
- The best bare agent, Codex with GPT-5.5, reaches "only 51.2%" on average (p. 1).
- The authors say the gap is not reasoning ability. It is missing "diagnostic expertise and unfamiliarity with the target system", like a strong engineer who is new to the team (p. 1).
- Two properties they want from a harness: (1) sit outside the general agent so it keeps working as agents improve; (2) keep evolving from past diagnoses (p. 2).
- Contributions (p. 2): the harness; the self-evolution process with "dual-gate verification"; experiments on two public benchmarks and one industrial deployment.
- They state the overhead is "comparable to a bare general-purpose agent" (p. 2).

### II. Background and Related Work (pp. 2-3)

- Classical RCA: MicroRCA, Sage, Eadro, BARO (p. 2).
- LLM RCA agents: RCAgent, RCA-Agent (OpenRCA), mABC, Flow-of-Action. Ticket and log based assistants: RCACopilot, Xpert, and in-context approaches [27]-[30] (p. 2).
- Their criticism of prior work: built from scratch, fitted to one system, fixed, and "do not learn or generalize well to unseen scenarios" (p. 2).
- Harness engineering: CoALA, SWE-agent (agent-computer interface), MemGPT, skill libraries such as Voyager and ExpeL [35]-[37] (p. 2).
- They define "external harness" as the task-specific layer around a whole general agent. They name Superpowers and OMX as examples for software development, and say none exists for operations (p. 3).
- Not discussed: retrieval of past incidents as a memory (RCACopilot is cited but not compared), and ExpeL-style experience learning is cited but not used as a baseline.

### III. Motivation (pp. 3-4)

**A. External harness is now the key (p. 3).**

- Setup: 4 backbones (GPT-5.5, Claude Sonnet 4.6, GLM-5.2, DeepSeek-V4), 2 benchmarks. Each backbone runs in a general agent (Codex or Claude Code) and in a specialized agent (RCA-Agent or mABC).
- Result: overall top-1 is 36.1% for the general agent on average, vs 17.9% for RCA-Agent and 5.6% for mABC (p. 3, Table I).
- On RCAEval, RCA-Agent drops to 5.1% while the general agent holds 38.0% (p. 3). RCA-Agent was designed for OpenRCA, so this is a transfer failure, not a fair "designed for this benchmark" comparison.
- Failure example: on a Telecom query the bare agent finds the right time window but blames a noisy network-error counter on host `os_022`. The true cause is CPU saturation on container `docker_003`, which moved only a little from a near-zero baseline (p. 3). The lesson they draw: the agent lacks knowledge of which signals are noisy on this system.
- Finding 1 / Implication 1: build a harness around the general agent (p. 3).

**B. Self-evolution is decisive (pp. 3-4).**

- Incidents recur: "36.2% of incidents with recorded troubleshooting guides occur at least twice [44]" (p. 3). This number comes from another paper (Jiang et al., 2020), not from this one.
- Company A story (p. 4, Fig. 2): on June 15 an SRE first blamed a database (sessions fell "from 391 to 52"). The real cause was a container whose CPU went "from 1.6% to 98%". The SRE wrote down two lessons. On June 21 the same SRE reused them on another service and solved it quickly. This is one anecdote.
- Cited industry facts: Microsoft has "over 4,000 TSGs"; the right TSG cuts time to mitigate a severity-2 incident "from about 18 to 13 hours" [45]; "over 90%" of 152 high-severity incidents are mitigated with such procedures [4] (p. 4). All from other papers.
- Finding 2 / Implication 2: experience mining is still manual, so the harness should do it (p. 4).

### IV. OpsHarness Design (pp. 4-6)

**A. Overview (p. 4).** The state is `h = (K, T)`: a knowledge store K and a tool library T. Four workflows act on it: setup, diagnose, evolve, verify.

**B. Layered operational knowledge (pp. 4-5).** This is the answer to "what is stored".

- K0: general RCA background. Ships with the harness as text in `AGENTS.md` / `CLAUDE.md`. Loaded on every diagnosis. Not learned.
- K1: a profile of the target system (schema, on-disk layout, component list). Written automatically by setup. Read in full on every diagnosis. Not learned from diagnoses.
- K2: mined workflows ("skeletons"). Each is an ordered list of diagnostic steps, for example "confirm the front-end KPI window, localize top-down across layers, then separate cause from propagation" (p. 5).
- K3: mined operations and rules. Operations are reusable moves (for example "isolate container from node CPU"). Rules are if-then notes with a polarity: `r = (condition, action or caveat, + or -)`. A positive rule says what to do. A negative rule is an anti-pattern, for example database session counts change with load and should not be the only basis for a diagnosis (p. 5).
- K2 and K3 together are described as a directed graph of operations, edges ("sensible next move") and rule annotations (p. 4).
- So the stored experience is distilled text guidance, not raw past cases and not a case-to-label index. But a positive rule can be very close to a label hint. The paper's own example is "a container CPU surge propagates to a RemoteProcess latency spike, then to the front end" (p. 5).

**Retrieval ("progressive disclosure", p. 5).** There is no embedding search described. K0 and K1 are always loaded. Each K2 workflow has a short summary; the agent reads the summaries, picks one workflow, and loads it in full. That workflow then pulls in the K3 operations and rules that apply to the current state. In other words the LLM agent itself selects what to read. The selection rule is not specified beyond this.

**C. Idea-card tool library (p. 5).** A tool is a natural-language card for one algorithm (idea, pseudocode, inputs and outputs, when to use, parameters). The agent writes the code at diagnosis time against the current data schema. Reason given: data layouts differ, so fixed scripts break. At cold start the library has only placeholders. Evolution turns code that recurs in correct runs into new cards. The agent first reads a one-page menu and opens only the cards it needs.

**D. Diagnosis lifecycle (pp. 5-6).**

- Setup: slash command `/opsharness:setup`. The user points at the telemetry. The harness samples the data, detects columns, builds the entity list, and writes K1 plus a profile YAML with "no per-dataset code" (p. 6).
- Diagnose: `/opsharness:diagnose <query>`. Top-down: when (window), where (layer and component), why (fault type), cross-checked across metrics, logs, traces. Output is a ranked root-cause report (component, fault type, onset time). The run is recorded as a trajectory (p. 6).

### V. Self-Evolving in OpsHarness (pp. 6-7)

**A. Trajectory mining (p. 6).** This is the answer to "how is it built".

- One diagnose command = one trajectory.
- After a diagnosis, "a feedback hook fires". The user gives thumbs-up or thumbs-down "and the actual root cause for that diagnosis" (p. 6).
- Each trajectory gets a label `(a, c)`: accuracy in {correct, partial, wrong}, and cost (tokens, time).
- Positive set D+ = correct runs. Negative set D- = wrong runs. "Partial" runs are in neither set by the formula (p. 6, eq. 6); the paper does not say what happens to them.
- So it is NOT built from correct cases only. It uses both, and it uses the true root cause of every past case.

**B. Evidence mining and proposal synthesis (p. 6).**

- A proposal is a set of atomic edits: {add, update, delete} × {skeleton, operation, rule, tool} (eq. 7).
- From correct runs: things that recur become skeletons, operations, tool cards, or positive rules. The stated criterion is frequency above a threshold ρ, `freq(o, D+) >= ρ` (eq. 8). But this is "a criterion the evolver approximates by reasoning over the labeled batch" (p. 6). So the LLM judges it; no value of ρ is given.
- From wrong runs: the evolver finds the "divergence point", the first step that disagrees with the confirmed root cause, by comparing each step with the ground truth. Misleading signals that recur become negative rules. Outdated knowledge triggers update or delete (p. 6).

**C. Staged dual-gate verification (pp. 6-7).**

- The proposal is applied to a sandbox copy of the harness.
- Inner gate (source cases): accuracy must not drop, mean token cost must not rise by more than β = 0.05 (5%), and at least one of the two must strictly improve (p. 7, eqs. 9-10). This means the source cases are diagnosed again with the new harness.
- Outer gate (held-out "testbed" B): only non-regression in accuracy and cost (eq. 11). B is re-drawn before every evolution by clustering accumulated cases by fault family and time, then stratified sampling, "sized by default to the evolve window". It is "disjoint from the mined cases". Labels are held privately and prompts are "truth-free" (p. 7).
- Accept only if both pass. On failure, the evolver refines with the failing cases as new negatives, up to three rounds, then discards (p. 7).
- Note: testbed B is drawn from accumulated past (training) cases. It is not the 20% test set.

### VI. Evaluation (pp. 7-10)

**A. Setup (pp. 7-8).**

- Benchmarks:
  - OpenRCA: "335 real-world cases" from 3 enterprise systems (Telecom, Bank, Market); 46 nodes, 68 containers, 176 service meshes; 28 root-cause categories (p. 7). Public.
  - RCAEval: "270 labeled cases" over Online Boutique, Sock Shop, Train Ticket; chaos-engineering fault injection (CPU, memory, network, disk, code-level); 97 monitored entities, 87 microservices (p. 7). Public. The full RCAEval benchmark is larger than 270 cases as far as I know, so this is likely a subset; the paper does not say which (to verify).
  - Industrial: Company A change-anomaly data, Prometheus telemetry, "773,340 data points and 88 confirmed anomalies" during change windows. Labels from on-call SRE feedback plus raw logs (p. 7). Private.
- Split: "we hold out the last 20% of cases in time order as the test set and use the earlier 80% for warm-up (i.e., self-evolution for OpsHarness and demonstration retrieval for in-context-learning baselines)" (pp. 7-8). They say the temporal split "prevents any method from seeing future cases" (p. 8).
- Backbones: GPT-5.5, Claude Sonnet 4.6, GLM-5.2, DeepSeek-V4. Claude Opus was excluded as too expensive (p. 8).
- Frameworks (p. 8): RCA-Agent, mABC (specialized); Direct (bare Claude Code or Codex); ICL ("retrieving three correct rollouts of the most similar past queries into the prompt"); OpsHarness (no-evolve) (K0, K1 and empty tool scaffolding only); OpsHarness (full). Claude Sonnet runs in Claude Code; the other three run in Codex.
- Metrics (p. 8): A@k (k = 1, 3) = share of cases whose "complete root-cause tuple" (component, and where applicable fault type and onset time) is in the top k. Avg Score gives partial credit. Efficiency = average tokens and time per case.

**B. RQ1 Effectiveness (pp. 8-9).**

- Final A@1 averaged over 4 backbones: OpsHarness 59.0%, no-evolve 41.4%, ICL 38.4%, Direct 36.1%, RCA-Agent 17.9%, mABC 5.6% (p. 9).
- They split the gain: cold-start harness +5.3 points (36.1 to 41.4), self-evolution +17.6 points (41.4 to 59.0), total +22.9 (p. 9).
- **Check that fails:** the four no-evolve "Final A@1" cells in Table II are 52.8, 37.8, 51.2, 31.6 (p. 8). Their mean is 43.35, not 41.4. All other framework averages reproduce (Direct 36.1, ICL 38.4, OpsHarness 59.0, RCA-Agent 17.9, mABC 5.6). If the table is right, the cold-start lift is about 7.2 points and evolution adds about 15.6. Either the text or one table row is wrong.
- Cold start helps weak models most: DeepSeek-V4 20.3% to 31.6%. On GPT-5.5 it adds little (51.2% to 52.8%) (p. 9).
- ICL: "helps only marginally on average (38.4% vs 36.1% for Direct) and does not improve overall Avg Score (67.0% vs 68.8% for Direct)". Their explanation: "retrieving similar rollouts injects raw examples but not distilled, reusable best practices" (p. 9). This explanation is not tested.

**C. RQ2 Contribution of each design (p. 9).**

- Three variants run in "continuous-diagnosis mode over the training split of both benchmarks": full, no-evolve, no-verify. Cases are diagnosed in order, the stream is cut into 12 windows, one evolution per window, mean A@1 per window (Fig. 5).
- Full: "roughly doubling its A@1 from the first window to the last (e.g., 0.4 to 0.9 on GPT-5.5, 0.5 to 0.9 on GLM-5.2)". No-evolve: final-window A@1 "around 0.2 to 0.6". Average final window: 0.83 full vs 0.43 no-evolve (p. 9).
- No-verify: rises, then stalls or drops. Average final window 0.33, "below even the non-evolving harness (0.43)". On DeepSeek-V4 it "collapses from a peak of 0.4 to 0.0" (p. 9).
- Example of harm: the evolver saw repeated failures on network cases and proposed to up-weight network anomalies. This fixed the source cases but in the next window it mislabelled CPU and memory cases "that were previously correct" (p. 9).
- "On average, 37% of evolution proposals are rejected by the verification gate, and accepted proposals require 1.7 attempts" (p. 9).
- Table III: counts and usage of evolved artifacts "on one system" (see tables section).

**D. RQ3 Overhead (pp. 9-10).**

- Per case: OpsHarness about 106k tokens and 325 s; Direct 112k and 317 s; ICL 106k and 308 s. Specialized agents use "1.7× to 2.7× the tokens and 2.3× to 3.5× the wall-clock" (pp. 9-10).
- One-off and per-cycle stages, per pass: setup 0.82M tokens and 412 s; evolution 0.75M and 184 s; verification 1.55M and 421 s. Verification is 49.8% of this token bill (p. 10).
- On-disk size after warm-up: about 228 KB = tools 106 KB (46.4%), skill library 95 KB (41.5%), evolved knowledge 27 KB (12.0%) (p. 10).

**E. RQ4 Industrial deployment (p. 10).**

- Compared with Direct under Codex and OpenCode with 3 models (6 configurations). OpsHarness improves in all six. Average A@1 0.74 vs 0.24 (p. 10).
- On OpenCode: 0.73 with GLM-5.2 and 0.57 with DeepSeek-V4, vs 0.23 and 0.12 for Direct (p. 10).
- Case study over three days: setup on day 1; on day 2 the correct cause (an upstream database synchronization fault) is ranked third; the SRE confirms; evolve turns the causal chain into K2/K3 knowledge; on day 3 "the same failure recurs" and it is ranked Top-1 in under 2 minutes (p. 10). This is a recurrence of the same fault.

### VII. Discussion (p. 10)

- System changes: in the worst case K1 and part of the mined knowledge become invalid and the harness falls back to cold start, which they say still beats the bare agent (41.4% vs 36.1%). Re-running setup rebuilds K1. Stale rules can be updated or deleted. No experiment tests this.
- Failure analysis: two groups. "Most are first encounters with a fault mode the harness has not seen before". The second group is telemetry "too tangled for any reusable pattern". They sampled the second group and "over 75% are also undiagnosable by human operators" (p. 10). No sample size, no rater count, no counts for the two groups.

### VIII. Threats to Validity (pp. 10-11)

- Three sentences only.
- Non-determinism: "we report aggregate accuracy over four backbones, two agent frameworks, and six sub-datasets rather than single runs" (p. 10). This means each configuration was run once. Aggregating over different configurations does not measure run-to-run variance.
- Leakage: "backbone memorization cannot explain our gains, since a bare agent on the same model reaches only 36.1%" (pp. 10-11). Temporal split, and "a guard script blocks any access to ground-truth labels during diagnosis, so self-evolution never sees the answers it is later evaluated on" (p. 11).
- No external or construct validity discussion. No limitations section. No future work section.

### IX. Conclusion (p. 11)

- Repeats the headline numbers. Says "Across three benchmarks" here, while the rest of the paper says two public benchmarks plus one industrial dataset (p. 11 vs p. 7).

### Appendices

- None. Pages 11-12 are references [1]-[47].

## Tables and figures explained

**Table I (p. 3): general agents vs specialized RCA agents, top-1 accuracy.**

| Backbone | General agent (OpenRCA / RCAEval / Overall) | RCA-Agent | mABC |
| --- | --- | --- | --- |
| GPT-5.5 (Codex) | 44.9 / 57.4 / 51.2 | 31.8 / 1.9 / 16.8 | 7.6 / 11.1 / 9.4 |
| Claude Sonnet 4.6 (Claude Code) | 25.9 / 27.8 / 26.8 | 26.4 / 5.6 / 16.0 | 2.2 / 9.3 / 5.8 |
| GLM-5.2 (Codex) | 46.1 / 46.3 / 46.2 | 36.8 / 11.1 / 24.0 | 2.2 / 7.4 / 4.8 |
| DeepSeek-V4 (Codex) | 20.2 / 20.4 / 20.3 | 28.0 / 1.9 / 14.9 | 1.2 / 3.7 / 2.5 |

- The table text is interleaved with other text in the extraction. I matched rows by position and checked them against Table II (for example 44.9 is the mean of 54.5, 57.1, 23.2). They agree.
- Meaning: these are the same test-set numbers as Table II, macro-averaged over sub-datasets. So Table I is not an independent study.
- "On every backbone" holds only for the Overall column. On OpenRCA alone, RCA-Agent beats the general agent with Claude Sonnet 4.6 (26.4 vs 25.9) and DeepSeek-V4 (28.0 vs 20.2).
- RCA-Agent on RCAEval is near zero (1.9 = 1 of 54 cases). It was built for OpenRCA's data format, so this mostly measures portability.
- Claude Code with Sonnet 4.6 (26.8) is far below Codex with GLM-5.2 (46.2). Model and framework are confounded, so this cannot be read as a model ranking.

**Table II (p. 8): 24 instances × 6 sub-datasets, A@1 / A@3 / Avg.** The "Final A@1" column (mean of the six A@1 values):

| Framework | GPT-5.5 | Claude Sonnet 4.6 | GLM-5.2 | DeepSeek-V4 | Mean (mine) |
| --- | --- | --- | --- | --- | --- |
| RCA-Agent | 16.8 | 16.0 | 24.0 | 14.9 | 17.9 |
| mABC | 9.4 | 5.8 | 4.8 | 2.5 | 5.6 |
| Direct | 51.2 | 26.8 | 46.2 | 20.3 | 36.1 |
| ICL | 45.3 | 34.1 | 43.4 | 30.8 | 38.4 |
| OpsHarness (no-evolve) | 52.8 | 37.8 | 51.2 | 31.6 | 43.35 (text says 41.4) |
| OpsHarness | 66.0 | 55.7 | 65.8 | 48.4 | 59.0 |

What the numbers mean:

- **Test sets are tiny.** The cell values tell us the denominators (my inference, not stated in the paper). Telecom values are multiples of 9.1, so 11 test cases. Bank values are multiples of 3.57, so 28 cases. Each RCAEval system has values in multiples of 5.6, so 18 cases. Market looks like the mean of two sub-systems with 14 and 16 cases (for example 3.1 = mean of 0/14 and 1/16; 9.8 = mean of 1/14 and 2/16). One case is worth 9.1 points on Telecom and 5.6 points on each RCAEval system.
- Example: on Telecom with GPT-5.5, Direct 54.5 vs OpsHarness 72.7 is 6 of 11 vs 8 of 11. That is two cases.
- No confidence intervals, no significance tests, one run per cell. With n = 11 to 30 per cell and LLM non-determinism, most single-cell differences are not reliable. Only the pooled result (about 121 cases × 4 backbones) carries weight, and even that has no interval.
- Final A@1 is a macro mean over six sub-datasets, so 11 Telecom cases weigh the same as 28 Bank cases.
- **Where stored past cases hurt (ICL vs Direct, Final A@1):** GPT-5.5 51.2 to 45.3 (-5.9); GLM-5.2 46.2 to 43.4 (-2.8). It helps on Claude Sonnet 4.6 26.8 to 34.1 (+7.3) and DeepSeek-V4 20.3 to 30.8 (+10.5). So retrieved past cases help the weak configurations and hurt the strong ones. Largest single drops: GPT-5.5 Telecom 54.5 to 27.3 (6 to 3 of 11); GLM-5.2 Telecom 54.5 to 36.4; GLM-5.2 Market 26.8 to 16.7. The authors only report the average ("helps only marginally") and do not discuss the sign flip.
- ICL also helps strongly in a few cells: GPT-5.5 Train Ticket 44.4 to 61.1; GLM-5.2 Online Boutique 38.9 to 61.1; DeepSeek-V4 Online Boutique 27.8 to 61.1. These are fault-injection systems where the same fault types repeat, which is where a past-case lookup should work.
- **Where the cold-start harness hurts:** GPT-5.5 Bank, Direct 57.1 vs no-evolve 46.4 (16 vs 13 of 28).
- **Where full OpsHarness does not help:** GLM-5.2 Bank A@1 57.1 = Direct 57.1 and = no-evolve 57.1. GLM-5.2 Market Avg 61.0 vs Direct 65.0. GLM-5.2 Online Boutique Avg 89.0 vs Direct 93.0. GLM-5.2 Sock Shop Avg 76.0 vs Direct 89.0 (while A@1 rises 44.4 to 55.6). DeepSeek-V4 Telecom A@1 45.5 equals RCA-Agent 45.5.
- Market is the hardest sub-dataset for every method. The best A@1 is 42.9 (GLM-5.2, OpsHarness).
- **Odd cells that suggest inconsistent denominators (to verify against the PDF):** ICL Market values 20.0, 26.7, 16.7 are multiples of 1/30 (pooled), while other Market rows look like a mean of two sub-systems. DeepSeek-V4 Online Boutique shows 53.3 and 73.3, which are 8/15 and 11/15, not multiples of 1/18. Claude Code Direct on Bank shows 24.2 and 36.3, which are not multiples of 1/28. Possibly failed runs were dropped, or these are typos.

**Table III (p. 9): evolved knowledge and tools "on one system".**

| Artifact family | Count | Recall | Precision |
| --- | --- | --- | --- |
| Workflow skeleton (K2) | 6 | 91.7 | 73.5 |
| Operation skill (K3) | 19 | 82.5 | 84.3 |
| Note-rule (K3) | 21 | 64.7 | 85.1 |
| Persisted tool (T) | 11 | 61.0 | 77.2 |

- Recall = share of test cases that load the artifact family. Precision is defined as "the fraction of correct cases in which it was recalled" (p. 9). As written this is not precision (which would be: of the cases where it was loaded, how many were correct). To verify which one they computed.
- Meaning: the whole learned memory for one system is small, 57 items. Workflows are loaded in almost every case (91.7%), so they act like an always-on prompt. Rules and tools are loaded in about 6 of 10 cases.
- This table shows usage only. It does not show that loading an artifact causes a correct answer. There is no comparison of accuracy with vs without each family.
- Which system, which backbone, and the number of cases are not given.

**Fig. 5 (p. 9): A@1 per window over 12 windows, 3 variants × 4 backbones.** The figure itself is not in the extracted text. Numbers known from the prose: final-window means 0.83 (full), 0.43 (no-evolve), 0.33 (no-verify); examples 0.4 to 0.9 (GPT-5.5), 0.5 to 0.9 (GLM-5.2); DeepSeek-V4 no-verify peak 0.4 then 0.0. Meaning: this is the only ablation that isolates the stored experience, and it is on the training stream, not the test set. Values in steps of 0.1 suggest very few cases per window, but the count is not stated. No error bars are mentioned.

**Fig. 6 (p. 10): per-case cost.** Figure not recoverable. Prose values: OpsHarness 106k tokens / 325 s; Direct 112k / 317 s; ICL 106k / 308 s; specialized agents 1.7-2.7× tokens and 2.3-3.5× time. Meaning: at diagnosis time the harness is cost-neutral against the bare agent. It is odd that ICL, which adds three full rollouts to the prompt, uses fewer tokens than Direct; no explanation is given.

**Fig. 7 (p. 10): per-stage cost and storage.** Prose values: setup 0.82M tokens / 412 s; evolution 0.75M / 184 s; verification 1.55M / 421 s; storage 228 KB. Meaning: one evolve + verify cycle costs about 2.3M tokens, which equals about 22 diagnoses at 106k each (my arithmetic). With 12 cycles in the warm-up that is about 27.6M tokens per backbone per stream, before retries. The paper says this "amortize[s] over many later diagnoses" but gives no amortized per-case number and no dollar cost. It is also unclear whether "one pass" includes the average 1.7 attempts.

**Fig. 8 (p. 10): industrial A@1.** Figure not recoverable. Prose: mean 0.74 vs 0.24 over six configurations; OpenCode + GLM-5.2 0.73 vs 0.23; OpenCode + DeepSeek-V4 0.57 vs 0.12. With 88 anomalies and a 20% test split this would be about 18 test cases, if the same split was used (not stated). The gap is much larger than on the public benchmarks, and only Direct is compared (no ICL, no no-evolve).

**Figs. 1-4 (pp. 1, 4, 5, 7):** concept and architecture diagrams. Content not recoverable from text; captions only.

## Key findings to cite (with page numbers)

- A bare general agent averages 36.1% overall top-1 across four backbones, against 17.9% for RCA-Agent and 5.6% for mABC (p. 3).
- OpsHarness reaches 59.0% Final A@1 averaged over four backbones; no-evolve 41.4% (as stated), ICL 38.4%, Direct 36.1% (p. 9).
- Retrieving three correct past rollouts (ICL) gives +2.3 points on average over Direct and lowers Avg Score from 68.8% to 67.0% (p. 9). Per backbone it lowers Final A@1 on GPT-5.5 (51.2 to 45.3) and GLM-5.2 (46.2 to 43.4) (Table II, p. 8).
- Without the verification gate, self-evolution ends below the non-evolving harness: final-window A@1 0.33 vs 0.43, vs 0.83 for the full system (p. 9).
- 37% of evolution proposals are rejected by the gate; accepted proposals need 1.7 attempts on average (p. 9).
- Per-case cost: 106k tokens and 325 s for OpsHarness vs 112k and 317 s for Direct (p. 9).
- Stage cost per pass: setup 0.82M tokens, evolution 0.75M, verification 1.55M (p. 10).
- Industrial dataset: 0.74 A@1 vs 0.24 for Direct, averaged over six configurations (p. 10).
- Most remaining failures "are first encounters with a fault mode the harness has not seen before" (p. 10).
- Split: last 20% of cases in time order is the test set, earlier 80% is warm-up for both OpsHarness and the ICL retrieval pool (pp. 7-8).

## Quotable sentences

> "ICL helps only marginally on average (38.4% vs 36.1% for Direct) and does not improve overall Avg Score (67.0% vs 68.8% for Direct), because retrieving similar rollouts injects raw examples but not distilled, reusable best practices." (p. 9)

> "what compounds is mined experience, not raw recall of past cases." (p. 9)

> "A mined proposal is a hypothesis, not yet an improvement. It may overfit its source cases, or help locally while hurting elsewhere." (p. 6)

> "averaged over the four backbones its final-window A@1 is 0.33, below even the non-evolving harness (0.43)." (p. 9)

> "Most are first encounters with a fault mode the harness has not seen before, so the agent reasons without the relevant experience and misses" (p. 10)

> "a guard script blocks any access to ground-truth labels during diagnosis, so self-evolution never sees the answers it is later evaluated on." (p. 11)

> "LLM agents are non-deterministic, so we report aggregate accuracy over four backbones, two agent frameworks, and six sub-datasets rather than single runs." (p. 10)

## Methodology weaknesses and things glossed over

- **No nearest-past-case label baseline.** Nothing looks up the most similar past case and returns its root cause. ICL is the closest baseline, but it gives the agent three rollouts and still lets it reason. On fault-injection data where the same fault repeats on the same service, a simple lookup could be strong. Without it we cannot tell how much of the +17.6 points is "this fault was seen before".
- **No uncertainty at all.** One run per cell, no confidence intervals, no tests, no seeds. Test cells have about 11 to 30 cases. The threats section treats averaging over different configurations as a fix for non-determinism; it is not.
- **Headline decomposition does not match the table.** No-evolve averages 43.35 from Table II but 41.4 in the text (pp. 8-9). The "+5.3 cold start, +17.6 evolution" split depends on this number.
- **The ablation that isolates experience (Fig. 5) is on the training stream**, with unknown window sizes and no error bars. On the test set the only isolation is full vs no-evolve, which changes K2, K3 and tools all at once. There is no ablation of K2 alone, K3 alone, positive vs negative rules, or tools alone.
- **Perfect, immediate feedback is assumed.** Every warm-up case gets a correctness label and "the actual root cause" (p. 6). In real on-call work labels are late, missing or wrong. There is no experiment with noisy or partial feedback. Mined rules can encode the answer pattern of recurring faults.
- **Test-time protocol is unclear.** The paper does not say whether the harness is frozen during the 20% test, or keeps evolving with feedback on test cases. The guard script blocks labels "during diagnosis" only (p. 11).
- **Leakage through recurrence is not examined.** The temporal split stops future leakage, but RCAEval repeats the same fault type on the same service. If repeats fall on both sides of the split, mined rules and ICL examples can carry the answer. The paper does not report results split by "seen before" vs "new" fault, although its own failure analysis says most failures are first encounters (p. 10).
- **The inner gate re-runs the same cases** the proposal was mined from, with ground truth known to the evolver. Passing it shows fit, not learning. The outer testbed is sampled from the same past stream and is the same size as the evolve window, so it is small.
- **The frequency rule is not really a rule.** Eq. 8 is "approximate[d] by reasoning" of the LLM (p. 6). No ρ, no evolver prompt, no detail on which model runs the evolver.
- **ICL baseline is under-specified.** The similarity measure, the embedding model, and what a "rollout" contains are not given. ICL uses fewer tokens than Direct despite three added rollouts, which is not explained.
- **Model and framework are confounded.** Sonnet 4.6 only runs in Claude Code, the others only in Codex (p. 8).
- **Specialized baselines are weak outside their home benchmark.** RCA-Agent scores 0.0 on Train Ticket for all four backbones. This inflates the "4.02×" number. No classical RCA method (BARO, MicroRCA) is run, though RCAEval ships them.
- **"4.02×" and "63.4%" are relative numbers** built on an average over two very different baselines; the formula is not shown.
- **Benchmark description may be loose.** OpenRCA cases are called "real-world"; RCAEval is used at 270 cases with no note on which subset.
- **Industrial results are not checkable.** Private data, about 88 cases, only Direct as baseline, the three models are not listed in the text, and the test protocol is not stated.
- **Failure analysis has no numbers.** "Most" and "over 75%" come with no counts or rater details (p. 10).
- **Table III "precision" is defined in an unusual way** and shows usage, not causal effect.
- **Cost is incomplete.** Tokens and seconds only; no dollars; evolution and verification cost is not amortized per case; the cost of rejected proposals (37%) and retries is not clearly included.
- **No artifact.** The extracted text has no code or data link. Replication would need the K0 text, prompts and guard script.
- **No limitations or future work section.**

## Open questions the paper leaves

- Does a plain "return the label of the nearest past case" baseline match OpsHarness on recurring faults? Our work could run this on RCAEval and OpenRCA with the same temporal split.
- Why does raw past-case retrieval help weak backbones and hurt strong ones (Table II)? The paper has the data but no analysis. This is exactly our framing (a): when does incident memory help and when does it hurt.
- How do results split between recurring faults and first-seen faults? Our work could label each test case by whether its (component, fault type) appears in the warm-up set.
- What happens with delayed, missing or wrong feedback labels? Could be tested by flipping a share of labels.
- How large is run-to-run variance for these agents on 11 to 30 cases? Repeated runs would answer this (our R3.1, R3.12).
- Is the harness frozen at test time? If not, test accuracy includes online learning on the test stream.
- What is the full cost per correct diagnosis, including setup, 12 evolution cycles, rejected proposals and retries?
- Does distilled knowledge transfer across systems (for example Online Boutique to OpenTelemetry Demo)? All knowledge here is per system.
- Does mined knowledge go stale after a system change? Claimed in the discussion (p. 10), not tested.
- Would text-only memory (tickets without telemetry trajectories) give any of this gain? The paper only mines agent trajectories.

## How we can use it

- **Related-work sentence (draft):** "Recent work stores distilled diagnostic experience from past cases to improve a general-purpose agent on RCA. OpsHarness mines rules and workflows from labelled past diagnoses and reports 59.0% top-1 accuracy against 36.1% for a bare agent on OpenRCA and RCAEval (Huang et al., 2026). The same study shows that retrieving raw past cases improves weak backbones but lowers accuracy on the two strongest ones, and it reports single runs without a nearest-case lookup baseline. So it remains open when incident memory helps and when it hurts."
- **Method to borrow:**
  - The temporal split: last 20% of cases in time order as test, earlier 80% as the memory pool (pp. 7-8).
  - The three-way comparison Direct / ICL (raw past cases) / distilled memory on the same backbone and same test cases.
  - A "no-verify" style condition to show that unfiltered memory can hurt (0.33 vs 0.43, p. 9).
  - Reporting tokens and wall-clock per case next to accuracy, plus one-off build cost (pp. 9-10).
  - Prequential (diagnose-then-learn) windows for showing learning over time (Fig. 5).
- **Compare with our results:** Their test sets are 11 to 30 cases per system with one run. If we use RCAEval and OpenRCA, we should report the same A@1 / A@3 metrics, add confidence intervals and repeated runs, add a nearest-case label baseline, and split results by recurring vs new faults. Their ICL numbers per backbone are a ready reference for "retrieved incidents can hurt".
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows the "memory helps RCA" claim is already made, but the help-or-hurt question and the validity of the evaluation are open. Supports framing (a), and gives material for framing (b) (tiny test cells, no variance, recurrence leakage).
  - R1.5 (incident-level systems): a current incident-level system to cite and, if code becomes available, to compare with. It uses public telemetry benchmarks with fault ground truth, which is the setting reviewers asked for.
  - R2.7 (cost): a template for cost reporting, and an example of the gap we should avoid (no amortized or dollar cost).
  - R3.1, R3.12 (multiple runs): an example of the single-run practice our revision should improve on.
  - R1.3, R2.8 (real vs synthetic): they pair public fault-injection benchmarks with one private production dataset; same pattern as ours, and the same replicability limit.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The system is an LLM agent that reads metrics, logs and traces to find root causes, so it is in the thesis area at the application level. It works on service-level telemetry (Prometheus metrics, container CPU, trace latency), not kernel traces.
- The "idea card" design (the agent writes analysis code against the live schema instead of calling fixed scripts, p. 5) is relevant for agents that analyse trace data with changing formats, for example LTTng or eBPF output.
- The negative-rule idea (record which signals are noisy on this system, p. 5) matches a common need in performance analysis: a counter with a large absolute change is not always the cause. Their Telecom example is exactly this (p. 3).
- The gate design (accept a knowledge change only if accuracy and token cost do not regress on held-out cases, p. 7) is a reusable pattern for any agent that learns analysis procedures over time.
- No kernel tracing, no perf or eBPF, and no performance-optimization content.

## To verify

- arXiv id (hint given: 2608.25661), venue, and exact year: none is printed in the extracted text. Check the PDF first page and arXiv.
- No-evolve average: text says 41.4% (pp. 9, 10); Table II rows average to 43.35%. Check the PDF table for a misread cell.
- Table I and Table II were interleaved with body text in the extraction. I matched rows by order and cross-checked Table I against Table II. Bold and underline marks are lost. A few cells should be checked against the PDF: Claude Code (Direct) Bank 24.2 / 36.3 / 61.0; OpsHarness Claude Bank 57.1 / 63.7 / 81.9; DeepSeek-V4 Online Boutique 44.4 / 53.3 and 53.3 / 73.3; ICL Market values (20.0, 26.7, 16.7).
- Per-sub-dataset test sizes (11, 28, 14+16, 18, 18, 18) are my inference from cell values, not stated in the paper.
- The "4.02×" formula is my reconstruction.
- Figs. 1-8 are not in the text. All Fig. 5-8 values in these notes come from the prose only. Per-window curves, per-backbone cost bars, and the industrial per-configuration bars (and the names of the three industrial models) need the PDF.
- Whether "270 cases" is a subset of RCAEval, and which one.
- Whether any code or artifact link exists (none found in the text).
- Table III: which system and backbone, and the exact meaning of "Precision".
