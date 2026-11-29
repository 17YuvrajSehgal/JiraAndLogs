# Free to Look, Free to Reason: simple LLM harnesses vs hand-crafted RCA agents (RCAtlas)

## Citation

- **APA:** Bi, T., Zhang, X., Li, J., Wang, P., & Ma, M. (2026). *Free to look, free to reason: Simple LLM harnesses outdiagnose hand-crafted root cause analysis agents*. Preprint. {arXiv id and URL: to verify, see "To verify"}
- **In-text:** (Bi et al., 2026)
- **PDF:** `referenced-research-papers/Bi_2026_SimpleLLMHarnesses.pdf`
- **Version:** Preprint. No venue, DOI, arXiv id or date is printed in the extracted text. The page numbers below are those of this 12-page preprint (pp. 1-8 body, 8-10 references, 10-12 appendices A-C). They will differ in any published version.
- **Cite key:** bi2026simpleharnesses

```bibtex
@misc{bi2026simpleharnesses,
  author        = {Bi, Tingzhu and Zhang, Xun and Li, Jinglin and Wang, Ping and Ma, Meng},
  title         = {Free to Look, Free to Reason: Simple {LLM} Harnesses Outdiagnose Hand-Crafted Root Cause Analysis Agents},
  year          = {2026},
  howpublished  = {Preprint},
  eprint        = {},
  archivePrefix = {},
  doi           = {}
}
```

Author affiliations as printed (p. 1): Bi, Zhang, Wang, Ma at Peking University; Li at Beijing University of Posts and Telecommunications.

## Why it matters for our paper (2-4 lines)

It is the strongest recent evidence that a plain agent (a model plus SQL or a shell) beats published, hand-designed RCA agents on the same validated cases. For us this means two things. First, any downstream RCA test of "does retrieved incident memory help" must use a simple harness as the base, not a hand-crafted pipeline, or a reviewer will say the base is weak. Second, the paper tests no system with memory of past incidents, and its own conclusion says knowledge should be "offered as optional guidance" as a next step. That is exactly the gap our framing (a) can fill. Use in: related work, method (baseline choice, cost reporting), discussion.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical comparison study plus a benchmark (RCAtlas) |
| Data source | Eight public RCA datasets (ten suites): AIOps 2022, AIOps 2025, ITBench-SRE, LEMMA-RCA, OpenRCA 1.0, OpenRCA 2.0, RCA-100, RCAEval RE1-3 (Table 1, p. 4) |
| Scope (country, system, domain) | Microservice systems on Kubernetes. Nine systems, including Online Boutique, OTel Demo, Sock Shop, TrainTicket, a bank, a telecom system, a cloud platform (p. 3). All faults are injected (chaos tools, challenge organisers, drills) (p. 3) |
| Period | Not stated. Tools and web sources "accessed 2026-10-26" (pp. 8-9). A network outage on "10-25" is mentioned (p. 12) |
| Sample size (N, unit) | 90 cases (RCAtlas-Core), 23 scenarios, ten fault classes. Drawn from 348 valid cases, out of 542 screened, out of 2,359 released (pp. 3-4) |
| Main method | Run 3 simple harnesses, 5 published LLM agents and 7 non-LLM methods on the same 90 cases, with six models and three reasoning-effort levels, one scorer (pp. 3-4) |
| Evaluation (metric, baseline) | PR@1 (first answer is a root cause) and RR (a reciprocal-rank score), first five answers scored (p. 3). Baselines: random ranking (5.5%) and best non-LLM method NSigma (38.9%) (p. 6) |
| Main finding (one line, with number) | Averaged over three mid-tier models, simple harnesses reach PR@1 65-77%, published agents 16-53%, non-LLM methods 6-39% (p. 4) |

## Section-by-section notes

### Abstract (p. 1)

- Published LLM RCA agents hand-craft the investigation: standard operating procedures (SOPs), fixed stages, role agents. Each is tested on its own data against few baselines.
- The paper compares three simple harnesses that "prescribe none of the model's calls" with five published agents and with statistical and causal methods.
- Headline: simple harnesses PR@1 65-77% on three mid-tier models; published agents 16-53%; non-LLM 6-39%. This holds "on every model on which both families were run" (p. 1).
- Published agents fix "from a tenth to all" of their model calls in the program.
- A stronger model mainly improves reliability. A multi-turn harness mainly improves aptitude. More reasoning effort changes accuracy by a few points while multiplying time by up to seven.
- Every Pareto-optimal run (accuracy vs cost, accuracy vs time) above the best non-LLM method uses a simple harness.

### 1. Introduction (p. 1)

- Three lines of work improve RCA: RCA methods, the LLMs under them, and general agent harnesses. A harness is "the program around a model that feeds it data and carries out its actions" (p. 1).
- The gap they name: each agent is evaluated "against a few baselines on one to three systems, often collected by its own authors", and benchmarks run one reference agent or none. So nobody knows if hand-crafting still pays off.
- Design rule: they change a method only where it cannot run on their data or has an implementation error (p. 1).
- Four contributions: RCAtlas (Section 4); a field-wide evaluation (6.1); analyses of why methods succeed or fail (6.2-6.5); cost- and time-aware recommendations (6.6).

### 2. Related Work (pp. 1-2)

- Classical RCA: statistical deviation (NSigma, BARO, epsilon-Diagnosis), causal discovery (CIRCA, RCD, DyCause, FaultInsight), graph propagation (MicroRCA, MicroRank), multi-source fusion (TORAI).
- LLM methods "mostly fix the investigation in the program": FoA (SOPs), RCA-Agent (controller never sees data, executor writes code), RCAgent (expert sub-agents), mABC (voting among role agents), RCLAgent-V2 (one agent per span), LATS-RCA (tree search), DecompRCA (program-side retrieval then one LLM rerank call) (p. 2).
- General harnesses: Codex and Claude Code. They cite [12] that such a harness "without any RCA design already outperforms purpose-built agents on OpenRCA and RCAEval" (p. 2).
- **Memory point.** OpsHarness [12] "adds a self-evolving layer that learns from labelled past incidents of the same system". The authors say they take "the complementary view": they test simple harnesses "without such a layer" (p. 2). So memory of past incidents is named and then left out on purpose.
- Benchmarks: each covers one to three systems and a narrow slice of methods. Audits [5, 11] show "simple rules or telemetry-free priors reach high scores on some of them" (p. 2). This is a benchmark-validity point useful for our framing (b).
- Other domains: a fixed pipeline competed with SE agents at lower cost [40]; splitting a task across turns lowers reliability [16]; input length alone can hurt even with perfect retrieval [9]; the Bitter Lesson [33] (p. 2).

### 3. Background and Problem (pp. 2-3)

- Four kinds of telemetry: metrics, traces, logs, Kubernetes events. Each case also has an inventory of entities and relations (calls, deployment, placement) (p. 2).
- Task: given the flagged incident period, a period known to precede it, the inventory and the telemetry, return a ranked list of root-cause entities. The first five are scored. Labels name one entity per case ("three cases have two"), at service, pod or node level (p. 2).
- Scoring: datasets label at different levels, so each answered entity is mapped upward to its parents at the level the dataset annotates. Duplicates are dropped. Example: if the dataset labels services, a pod of `cart` counts as `cart` (p. 3).
- PR@1 = share of cases whose first answer is a root cause. RR = a reciprocal-rank score where the first t positions all score one when a case has t root causes (Equations 1-2, p. 3). A case with no answer scores zero.
- They do not report PR@k for larger k because methods return different numbers of answers: simple harnesses one to five, RCA-Agent and mABC always one, DecompRCA about 14, non-LLM a full ranking (p. 3).
- Random-guess hit rate is computed exactly per case. Median 3.45% (p. 3).

### 4. The RCAtlas Benchmark (pp. 3-4)

- Sources: eight public datasets, ten suites (RCAEval RE1-3 counted separately), nine systems. Faults are "injected by chaos tools, by challenge organisers, or in drills on a managed Kubernetes service" (p. 3). **No real production incidents.**
- Conversion: one table format, UTC. The conversion "removes traces of the injection tools (for example their pods and log lines) so that no case reveals its answer" (p. 3).
- Validity screening: 2,359 cases released; 542 screened; 348 pass eight exclusion rules (p. 3). Most frequent reasons: unclean before-period (69) and no evidence (56) (p. 3). Full list in Appendix C.1 (see below).
- Sampling: 90 cases from the 348. A minimum per scenario, then cases that diversify fault class, root-cause level, data kinds and telemetry volume. Root cause is a service in 59 cases, a pod in 20, a node in 11. Cases range from 37k to 5.6M telemetry rows. Random-guess hit rate ranges 0.25% to 16.7% (p. 3).
- Availability: case list and code at a ufile.io link. Converted data (about 11 GB) and an extended set of about 500 cases are "planned" (p. 3). The cases must be rebuilt from public sources using the CSV.

### 5. Methods Under Test (pp. 3-4)

- Every method gets the same input: flagged period, inventory, telemetry (p. 3).
- **One-shot:** one call with an evidence package (inventory, moved metric series as raw samples, per-minute trace statistics, log templates, events). No tools. Up to five candidates (p. 3).
- **SQL agent:** one ReAct loop over raw files with DuckDB, modelled on the OpenRCA 2.0 reference agent. Tools: list files, read schema, run SQL, submit. At most 100 calls (p. 3).
- **Codex:** the Codex CLI in the case folder with a task statement and six rules (read only this folder; no network or installs; do not modify data; do not try to identify the source dataset; always write a final report; one hour at most) (p. 3).
- **Published agents:** RCA-Agent and mABC from released code (with fixes). FoA, RCAgent and DecompRCA are reimplemented from the papers because no code was released. Their DecompRCA "reproduces the paper's numbers on RCAEval RE1" (p. 3). The reimplemented agents share one set of data tools.
- Fairness rule: fix only what stops a method running or is an implementation error, "and add no capability" (pp. 3-4). Examples: time zones for RCA-Agent, missing modules for mABC, tool descriptions for FoA.
- Excluded: RCLAgent-V2 (about USD 0.9 and up to an hour per case), LATS-RCA (released search strips the agents' tools), EviRCA and MicroRCA-Agent (need a per-system adapter), and supervised methods (need a labelled training split) (p. 4).
- **Non-LLM:** NSigma, BARO, CIRCA, RCD, TORAI from RCAEval; FaultInsight from the authors' code; SimpleRCA reimplemented. Methods with randomness are averaged over three runs (p. 4).
- **Models and settings (p. 4):**
  - Setting 1: every LLM method on three mid-tier models: GPT-6 Luna, DeepSeek V4.1 Flash, Claude Haiku 5.5.
  - Setting 2: simple harnesses on six models, adding GPT-6.1 Sol, GPT-6 Astra (at xhigh) and MiMo-V2.6-Pro.
  - Setting 3: reasoning effort of Luna and Sol raised to xhigh and max.
  - Repeats: only "the simple harnesses on Luna, and the SQL agent and Codex on Sol, are run three times". Everything else is one pass.
  - No generation parameter is sent (so no temperature control). One hour per case.

### 6. Experiments: research questions (p. 4)

RQ1 effectiveness; RQ2 mechanism (why simple wins, how much is prescribed); RQ3 model capability and effort; RQ4 aptitude and stability across passes; RQ5 cost-effectiveness.

### 6.1 Overall effectiveness (RQ1) (pp. 4-5)

- Three layers: simple harnesses 65-77%, published agents 16-53%, non-LLM 6-39%, random 5.5% (p. 4).
- Codex is best overall. The weakest simple harness (one-shot, 65.3%) leads the best published agent (FoA, 53.3%) by 12 points (p. 4).
- The lower two layers overlap: NSigma (38.9%) beats DecompRCA (28.5%) and mABC (15.6%) (p. 4). So two published LLM agents lose to a simple z-score rule.
- By level: every LLM method is worse on pod and node root causes than on services. From service to pod, Codex drops 9 points, FoA and RCAgent 31-38 (p. 4). NSigma is the only method better on pods than services (55.0% vs 33.9%), "since resource faults show on the culprit's own metrics" (p. 4).
- By data kinds: more kinds of data do not make a case easier. The 17 cases with all four kinds (from RCA-100 and ITBench-SRE) are the hardest for simple harnesses (52-71%). This is the only column where a published agent ties the best simple harness: FoA 70.6%, same as Codex (p. 5). The ten metrics-only cases are the easiest for the SQL agent (95.6%) (p. 5).
- Per model: on each of Luna, Haiku and Flash, every simple harness is ahead of every published agent, but "one-shot's 5.9-point lead on Luna is not significant" (p. 5).
- Model tiers: simple harnesses score 60-71% on Luna and Haiku, and 74-87% on Flash, Sol and Astra. The jump is where the Artificial Analysis index goes from 34.5 to 45.1 (p. 5). Leaving out MiMo, 12 of 13 cross-tier model pairs differ significantly, but only one of nine within-tier pairs (p. 5).
- MiMo is an exception: index 46.3 but accuracy 58-74%, "partly because it finished only 69-86 of the 90 cases" (p. 5).

### 6.2 Why simple harnesses win: a case study (RQ2) (p. 5)

- Authors' explanation: the difference is "who decides what to look at and how to compute on it". SQL agent and Codex are "free to look and free to reason"; one-shot is "free to reason over evidence that rules select" (p. 5).
- One case is followed: `rca100-main-0104` from RCA-100. The `inventory` Service selects no pods, so `cart`'s calls to it are refused. The root cause raises no errors itself. Its request count collapses; `cart`'s error rate rises and `cart` logs "Connection refused (inventory:9090)". All runs use Luna (p. 5).
- One-shot: the package holds a `cart` log template whose refusal line grows from 43 lines before the fault to 609 during. All three passes rank `inventory` first (p. 5).
- SQL agent: 31 queries. Finds 1,291 refusal log lines; confirms `inventory` requests fall from about 1,450 to 109 in the first 30 seconds and then to none; submits `inventory` (p. 5).
- Codex: seven commands. Writes its own before/during comparison over every entity and metric; `cart`'s error rate (0.017 to 0.325) ranks first and the refusal line is already in the output (p. 5).
- FoA fails: it fills in the fault description as "microservice incident", which matches a generic SOP "whose fixed steps never read logs". Its judge declares `cart` the root cause in the first round (11 model calls). Only four of the 12 SOPs read logs and none matched (p. 5).
  - Important caveat the authors state: in the original FoA paper the alert carries the fault type, which selects the SOP. Here the fault type is withheld "because the fault type would reveal the answer" (p. 5).
- mABC fails: it walks down the call chain from the alert and stops at `cart`. `inventory` is three hops down and receives no calls, so it is never compared (p. 5).
- NSigma and BARO fail: they score the largest signed deviation, so only metrics that rise score high. `inventory`'s request count falls, so it ranks second to last among 373 columns (p. 5).

### 6.3 How much of the investigation is prescribed (RQ2) (pp. 6-7)

- New measure: prescribed-call ratio. It is the share of a method's model calls that the program issues at fixed points, not the model. Averaged over cases then over the three mid-tier models (Equation 3, p. 6).
- Calls are sorted into main (next turn of the model in charge), delegated (main model chooses to hand off), and prescribed (program makes it whatever the model decides) (p. 6).
- Results: simple harnesses 0.00. mABC at least 0.10, RCA-Agent 0.29, RCAgent 0.35, FoA 0.51, DecompRCA 1.00 (p. 6).
- Honest note by the authors: "Within the published agents the ratio does not order accuracy (RCA-Agent prescribes fewer calls than FoA yet is less accurate)" (p. 6). So the ratio separates the two families but does not explain differences inside a family.
- Three qualifications (pp. 6-7): one-shot's single call counts as "main" while DecompRCA's single call counts as "prescribed" (a judgment call); mABC's ratio is a lower bound; raw call counts do not separate families (SQL agent 27 calls per case vs 35-50 for multi-step published agents).

### 6.4 Model capability and reasoning effort (RQ3) (pp. 7-8)

- A stronger model investigates less and finds more. From Luna to Sol, both agents make fewer calls and query fewer entities (Codex 16% to 12%, SQL agent 21% to 12%) but gain 14-18 points of PR@1 (p. 7).
- More reasoning effort does the opposite: more calls, more entities queried, only 2-4 points gained, at 1.5 to 4 times the wall time (p. 7).
- In all three contrasts the runs query the root cause in two to five more cases out of a hundred. So seeing the root cause is not the limit. The limit is what the model does with it (p. 7).

### 6.5 Aptitude and stability (RQ4) (p. 7)

- Following Laban et al. [16]: A (aptitude) = share of cases solved in at least one of three passes. U (unreliability) = share solved in some passes but not all. A minus U = solved in all three (Equation 4, p. 7). With only three passes they use best and worst pass instead of the 90th and 10th percentiles.
- A stronger model mainly buys reliability: from Luna to Sol, A rises only 2-7 points but U falls from 32-36 to 7-8 (p. 7).
- A multi-turn agent mainly buys aptitude: on Luna, SQL agent and Codex solve 10-11 points more cases at least once than one-shot, with similar U (30-36). One-shot never solves 26% of cases in any pass, against 14-16% for the two agents (p. 7).
- Single-pass noise: on Luna, three passes of Codex give 62%, 69% and 76%; SQL agent 66% to 71%. On Sol the passes differ by at most 4.5 points (Codex 86.7-87.8%, SQL agent 81.1-85.6%) (p. 7).
- Authors' own warning: "a comparison between methods based on one pass of a weak model can flip" (p. 7).

### 6.6 Cost-effectiveness (RQ5) (pp. 7-8)

- A run is "usable" only if it beats NSigma (38.9%). The threshold was "fixed before drawing the frontier" (p. 8).
- Seven published-agent runs qualify (FoA, RCAgent, RCA-Agent, 43-63%), but every run on either Pareto line uses a simple harness (p. 8).
- DecompRCA runs are the cheapest and fastest of all but fall below the threshold (24-29%) (p. 8).
- Three practical choices (p. 8):
  - Cheapest: Luna with Codex, 68.9% for under one cent per case.
  - Accuracy per dollar: Flash with Codex, 85.6% for about five cents.
  - Fastest: Sol with the SQL agent, 45 s at 85.6%.
  - Most accurate: Sol at xhigh with Codex, 88.9%, about 26 cents and 277 s per case.

### 7. Limitations (p. 8)

Five stated limits: (1) Codex is the only coding harness tested; (2) all models are from 2026, so the ordering may not hold for the weaker models the prescribed workflows were designed for; (3) budget kept them from frontier models; (4) reimplemented methods "may still differ from their originals"; (5) the case study follows a single case, and the prescribed-call ratio "measures how much of an investigation is fixed, not that this fixing causes the lower accuracy; an ablation that lifts the prescriptions from one agent would test that directly".

### 8. Conclusion (p. 8)

- A capable model given the data and left to decide beats hand-crafted agents; both mostly beat statistical and causal methods.
- Designers "should compare against such harnesses on shared, validated cases".
- Key caveat: results "do not show that domain knowledge is useless". They show that "fixing it into the control flow hurts when a procedure does not fit the case". The stated next step is "Offering procedures to the model as optional guidance, rather than prescribing them" (p. 8).

### Appendix A. Per-method walkthroughs (p. 10)

- FoA (PR@1 Luna / Flash / Haiku = 54.4 / 58.9 / 46.7). With the fault type withheld, Luna matches the generic "Microservice Issue" SOP in 69 of 90 cases; Flash in 33. Only four SOPs contain a log step. On Luna FoA scores 93% on application-code faults but 41% on resource saturation.
- RCAgent (54.4 / 50.0 / 43.3): Luna leaves 7 cases and Flash 19 cases unanswered within its 30 steps.
- RCA-Agent (32.2 / 63.3 / 34.4): the released executor discards outputs above 16,384 tokens after two tries. This costs Luna 16% of its executor steps (Haiku 3%, yet Haiku scores as low).
- DecompRCA (24.4 / 32.2 / 28.9): the program's at most 15 candidates contain the root cause in only 57.8% of cases. This caps what the rerank can reach.
- mABC (11.1 / - / 20.0): Luna declares the cause undetermined in 42 of 89 cases, mostly in sources with few or no traces. Haiku answers 85 of 90.
- Non-LLM: on resource saturation (34 cases) NSigma reaches 62%, close to one-shot on Luna (65%). On errors, outages, configuration faults and network breaks (33 cases), where evidence is in logs, traces and events, NSigma and BARO reach 15% and 6% against 67% for SQL agent and Codex on Luna. Many sources have thousands of series with about 15 pre-fault samples. RCD misses the root cause entirely in 71 of 89 cases.

### Appendix B. Additional results and significance (pp. 10-11)

- Significance test: paired bootstrap over the 90 cases, 10,000 resamples, 95%. SQL agent and Codex beat the best published agent on every model they ran on, by 14 to 24 points. One-shot does so on Flash and Haiku only (p. 10).
- The best published agent beats NSigma on Luna and Flash; mABC is significantly below NSigma (p. 10).
- Investigation orientation: from Luna to Sol, the SQL agent needs 25 instead of 30 actions and first queries the root cause at step 14 instead of 17; Codex at step 3 instead of 5. Luna at max uses 52 instead of 30 actions and hits the root cause later (step 22) (p. 10).
- By source (Table 7): simple harnesses lead on seven of eight sources. On RCA-100, FoA leads (72.2). AIOps 2022 is the hardest for every method (best 52.8) (p. 10).
- Cost (Table 8): one-shot sends 235k-293k prompt tokens in one call. Agent totals range from 90k to over two million tokens, but 76-95% are served from the provider's cache. So the SQL agent on Luna costs USD 0.011 per case against 0.052 for one-shot (p. 11).
- Reasoning effort: raising effort above medium multiplies wall time by 1.5 to 7 and changes RR by -2 to +7 points. Replacing Luna with Sol at medium raises RR by 13 to 15 points (p. 11).

### Appendix C. Benchmark and method details (p. 11)

- RCAEval injects faults into only five services per system, so guessing among injected services hits 20%. Against the full inventory the random rate is far lower (p. 11).
- C.1 validation: automatic checks cover label consistency, culprit coverage, fault timing, completeness, shortcuts and observable evidence. "Claude Sonnet 5.5 reviews labels, check results, row counts and the twelve most-changed series; ITBench-SRE uses automatic checks only" (p. 11). **No human review is described.**
- Exclusion counts (rules overlap): contradictory labels (8), multiple faults outside the multi-fault scenario (20), missing culprit or its data (14), no evidence (56), incomplete data (38), failure of the multi-fault pre-filter (5), unclean before-period or nearby fault (69), less than a third of the window left after the fault (37) (p. 11).
- Sampling is done "with fixed tie-breaking and seed, before method runs" (p. 11). RCAEval supplies three cases per sub-suite (27).
- C.2 one-shot evidence package: fixed rules. A metric series is kept if its change score is at least 4 robust spreads, plus a median shift of at least 10% or a departure of at least 20%. At most 120 series. Logs: the 30 most-changed entities, up to eight templates and twelve raw lines each. At most 60 event groups. The case-study prompt has 136 items, about 75k tokens. No one-shot prompt was truncated (p. 11).
- C.3: on node-level faults the agents mention the true node in 85-90% of runs but mostly blame a pod or service on it. Cases with all four data kinds have a median of 115k tokens (p. 11).

## Tables and figures explained

**Table 1 (p. 4): RCAtlas core set by source.** Columns: systems, scenarios, pool / selected, number of selected cases that have metrics / traces / logs / events, levels (service/pod/node), median rows, effective number of candidates.

| Source | Pool / selected | Levels (svc/pod/node) | Median rows | Candidates |
| --- | --- | --- | --- | --- |
| AIOps 2022 | 241 / 6 | 0/3/3 | 650k | 61 |
| AIOps 2025 | 400 / 9 | 3/3/3 | 251k | 15 |
| ITBench-SRE | 35 / 5 | 5/0/0 | 457k | 19 |
| LEMMA-RCA | 10 / 5 | 0/5/0 | 2.1M | 347 |
| OpenRCA 1.0 | 335 / 14 | 3/9/2 | 571k | 61 |
| OpenRCA 2.0 | 500 / 12 | 12/0/0 | 97k | 25 |
| RCA-100 | 103 / 12 | 9/0/3 | 1.0M | 34 |
| RCAEval RE1-3 | 735 / 27 | 27/0/0 | 681k | 22 |
| Total | 2,359 / 90 | 59/20/11 | 629k | 29 |

What it means: 30% of the benchmark (27 of 90) is RCAEval, and all RCAEval cases are service-level. Only 17 cases have Kubernetes events. Some cells are tiny (5 or 6 cases), so one case is 17-20 points in a per-source column. "Candidates" is the inverse of the random-guess rate, so a median of 29 means a blind guess is right about 1 time in 29.

**Table 2 (p. 4): methods under test.** Lists the source of each implementation (original, original with fixes, or reimplemented) and who decides the model calls. Three of the five published agents are reimplementations.

**Table 3 (p. 6): main results on 90 cases (%), mean over Luna, Flash, Haiku.**

| Method | PR@1 | RR | service (59) | pod (20) | node (11) |
| --- | --- | --- | --- | --- | --- |
| Codex (Haiku not run) | 77.2 | 80.6 | 81.4 | 72.5 | 63.6 |
| SQL agent | 72.8 | 74.9 | 79.7 | 63.9 | 52.5 |
| One-shot | 65.3 | 69.8 | 72.5 | 52.8 | 49.5 |
| FoA | 53.3 | 58.7 | 66.7 | 28.3 | 27.3 |
| RCAgent | 49.3 | 53.7 | 59.3 | 28.3 | 33.3 |
| RCA-Agent | 43.3 | 41.9 | 48.6 | 30.0 | 39.4 |
| DecompRCA | 28.5 | 34.4 | 31.6 | 28.3 | 12.1 |
| mABC (DeepSeek not run) | 15.6 | 16.1 | 21.2 | 7.5 | 0.0 |
| NSigma | 38.9 | 47.5 | 33.9 | 55.0 | 36.4 |
| TORAI | 33.3 | 46.8 | 35.6 | 40.0 | 9.1 |
| SimpleRCA | 33.3 | 45.1 | 39.0 | 15.0 | 36.4 |
| BARO | 22.2 | 31.7 | 25.4 | 20.0 | 9.1 |
| CIRCA | 17.8 | 29.2 | 16.9 | 10.0 | 36.4 |
| FaultInsight | 18.9 | 29.7 | 24.3 | 5.0 | 15.2 |
| RCD | 5.9 | 10.5 | 5.1 | 3.3 | 15.2 |
| Random | 5.5 | 12.0 | 6.3 | 3.6 | 4.8 |

What it means:
- The gap from best published agent to weakest simple harness is 12 points, and to the best simple harness 24 points. On 90 cases one case is 1.1 points, so 12 points is about 11 cases.
- The "mean over three models" is not the same set of models for every row. Codex has no Haiku run, so its 77.2 is the mean of Luna (68.9) and Flash (85.6) only. Flash is the stronger model, so Codex's average is helped. On the two models both ran, Codex vs SQL agent is 68.9 vs 68.5 on Luna and 85.6 vs 78.9 on Flash (Table 4). So "Codex is best overall" is true on Flash and a tie on Luna. mABC's mean is over Luna and Haiku only.
- RR can be lower than PR@1 (RCA-Agent 43.3 vs 41.9). This is because three cases have two root causes: a method that gives one answer gets PR@1 = 1 but RR = 0.5 on such a case. It is not an error.
- The "PR@1 by data kinds" columns (group sizes 10, 4, 10, 49, 17) lost their icon headers in extraction. Only the last column (17 cases, all four kinds) and the metrics-only group (10 cases, SQL agent 95.6%) can be named from the text (p. 5).

**Table 4 (p. 6): simple harnesses across six models (PR@1 / RR, %).** The table is garbled in the extraction (it is mixed with Table 5 and Table 6 text). Values recovered and checked against the running text and Appendix A:

| Method | Luna | Haiku | Flash | MiMo (Pro) | Sol | Astra (xhigh) |
| --- | --- | --- | --- | --- | --- | --- |
| AA index | 29.9 | 34.5 | 45.1 | 46.3 | 47.8 | 52.4 |
| SQL agent | 68.5 / 69.5 | 71.1 / 74.5 | 78.9 / 80.6 | 64.4 / 66.1 | 84.1 / 82.8 | not run |
| Codex | 68.9 / 73.1 | not run | 85.6 / 88.1 | 74.4 / 77.6 | 87.0 / 88.2 | 86.7 / 88.3 |
| One-shot | 60.4 / 64.4 | 60.0 / 66.0 | 75.6 / 79.1 | 57.8 / 63.6 | 74.4 / 77.7 | 82.2 / 84.3 |

What it means: the model matters about as much as the harness. Moving the SQL agent from Luna to Sol adds about 16 points. Moving from one-shot to SQL agent on the same model adds 3 to 11 points. One-shot on Astra (82.2) is close to the agents on Sol. Luna and Sol (SQL agent, Codex) are means of three passes; other cells are one pass. See "To verify" for the column mapping.

**Table 5 (p. 6): published agents on three mid-tier models (PR@1 / RR, %).** Also garbled; recovered values:

| Method | Luna | Haiku | Flash |
| --- | --- | --- | --- |
| FoA | 54.4 / 57.1 | 46.7 / 56.7 | 58.9 / 62.2 |
| RCAgent | 54.4 / 57.0 | 43.3 / 48.4 | 50.0 / 55.6 |
| RCA-Agent | 32.2 / 30.6 | 34.4 / 33.3 | 63.3 / 61.7 |
| DecompRCA | 24.4 / 30.4 | 28.9 / 35.9 | 32.2 / 37.0 |
| mABC | 11.1 / 11.7 | 20.0 / 20.6 | not run |

What it means: the ranking of published agents changes with the model. RCA-Agent is second-worst on Luna (32.2) but the best published agent on Flash (63.3). So "best published agent" is model-dependent. mABC's runs are partial (47 and 85 of 90 cases answered).

**Table 6 (p. 7): prescribed-call ratio.**

| Method | Calls / case | Actions / case | Ratio | Per-case range | Fixed stages |
| --- | --- | --- | --- | --- | --- |
| Codex | 8.5 | 7.5 | 0.00 | 0.00-0.00 | 0 |
| SQL agent | 26.8 | 41.7 | 0.00 | 0.00-0.08 | 1 |
| One-shot | 1.0 | 0.0 | 0.00 | - | 0 |
| FoA | 36.4 | 22.3 | 0.51 | 0.46-0.55 | 8 |
| RCAgent | 35.1 | 21.5 | 0.35 | 0.05-0.81 | 4 |
| RCA-Agent | 50.3 | 32.3 | 0.29 | 0.06-0.33 | 4 |
| mABC | 41.2 | 35.9 | >= 0.10 | - | 3 |
| DecompRCA | 1.0 | 2.0 | 1.00 | 1.00-1.00 | 2 |

What it means: this is a descriptive number, not a cause. It shows published agents have program-fixed calls and simple ones do not. It does not rank accuracy inside the published group. The SQL agent's range reaches 0.08, so it is not exactly zero in every case.

**Figure 1 (p. 2): accuracy vs time and vs cost per case, every run.** The dashed line is NSigma at 38.9%. The figure content is not recoverable from the text extraction; only the caption and the Section 6.6 text are available. Costs for ChatGPT-login runs are priced at OpenRouter list price; time excludes network waits.

**Figures 2-4 (pp. 5, 7): the case study.** Call graph, the one-shot evidence item, and the four trajectories. Not recoverable; the text of Section 6.2 gives the content.

**Figure 5 (p. 8): stronger model vs more effort (right-hand table is readable).**

| Contrast | Method | Calls | Actions | Entities coverage | RC visited | Delta PR@1 |
| --- | --- | --- | --- | --- | --- | --- |
| A: Luna to Sol | Codex | 8.5 to 7.5 | 7.5 to 6.1 | 16% to 12% | 89% to 94% | +17.8 |
| A | SQL | 19.7 to 8.9 | 31.4 to 24.9 | 21% to 12% | 91% to 93% | +14.4 |
| B: Luna medium to max | Codex | 8.5 to 13.3 | 7.5 to 12.2 | 16% to 25% | 89% to 94% | +3.3 |
| B | SQL | 19.7 to 24.3 | 31.4 to 53.9 | 21% to 27% | 91% to 96% | +4.4 |
| C: Sol medium to xhigh | Codex | 7.5 to 9.2 | 6.1 to 8.5 | 12% to 17% | 94% to 99% | +2.2 |
| C | SQL | 8.9 to 10.3 | 24.9 to 33.8 | 12% to 18% | 93% to 96% | +2.2 |

What it means: "RC visited" is already 89-91% on the weak model. So in about 9 of 10 cases the agent does look at the true root cause. Yet PR@1 on Luna is about 69%. The gap of about 20 points is cases where the agent saw the culprit and still named something else. This is a reasoning problem, not a search problem. These are first-pass numbers and the +2 to +4 point gains are smaller than the pass-to-pass spread on Luna (62-76%), so they may be noise.

**Figure 6 (p. 8): aptitude and unreliability over three passes.** Figure not recoverable; numbers are in Section 6.5 text.

**Figures 7 and 8 (pp. 10-11).** Per-case scatter behind Figure 5, and RR vs wall time as effort rises. Not recoverable; text in Appendix B gives the summary.

**Table 7 (p. 12): results by source dataset (PR@1 %).** Selected rows:

| Method | RCAEval (27) | OpenRCA 1.0 (14) | OpenRCA 2.0 (12) | RCA-100 (12) | AIOps 2025 (9) | AIOps 2022 (6) | ITBench (5) | LEMMA (5) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Codex | 90.1 | 65.5 | 72.2 | 66.7 | 81.5 | 52.8 | 80.0 | 96.7 |
| SQL agent | 94.2 | 61.1 | 74.1 | 50.0 | 65.4 | 29.6 | 84.4 | 95.6 |
| One-shot | 79.8 | 56.3 | 72.2 | 50.0 | 66.7 | 42.6 | 57.8 | 64.4 |
| FoA | 66.7 | 28.6 | 66.7 | 72.2 | 37.0 | 5.6 | 66.7 | 46.7 |
| NSigma | 59.3 | 57.1 | 25.0 | 25.0 | 11.1 | 16.7 | 0.0 | 60.0 |

What it means: RCAEval is close to solved by simple agents (90-94%), and it is 30% of the benchmark, so it lifts the overall score of simple harnesses. On the harder sources the picture is less clean. On RCA-100 FoA (72.2) beats Codex (66.7) and the SQL agent (50.0). On OpenRCA 1.0 NSigma (57.1) is within 9 points of Codex and above one-shot. On AIOps 2022 nothing passes 53%. Small cells (5-6 cases) make these columns noisy.

**Table 8 (p. 12): cost of the three simple harnesses (first pass).**

| Method | Model | Time s/case | Calls | Prompt tokens | Cached share | USD / case |
| --- | --- | --- | --- | --- | --- | --- |
| One-shot | Luna | 46 | 1.0 | 235,644 | 0% | 0.0522 |
| One-shot | Sol | 64 | 1.0 | 241,783 | 21% | 0.639* |
| One-shot | Haiku | 55 | 1.0 | 269,460 | 0% | 0.151 |
| One-shot | Flash | 381 | 1.0 | 239,332 | 1% | 0.0334 |
| One-shot | MiMo | 1,037 | 1.0 | 293,483 | 14% | 0.160 |
| One-shot | Astra (xhigh) | 316 | 1.0 | 241,824 | 23% | 3.56* |
| SQL agent | Luna | 134 | 19.7 | 381,235 | 90% | 0.0112 |
| SQL agent | Sol | 45 | 8.9 | 90,160 | 76% | 0.0827 |
| SQL agent | Haiku | 51 | 13.8 | 290,719 | 88% | 0.0107 |
| SQL agent | Flash | 171 | 47.4 | 2,098,190 | 95% | 0.0511 |
| SQL agent | MiMo | 997 | 46.3 | 2,628,405 | 93% | 0.116 |
| Codex | Luna | 69 | 8.5 | 275,018 | 84% | 0.00900* |
| Codex | Sol | 105 | 7.5 | 289,443 | 85% | 0.149* |
| Codex | Flash | 574 | 34.0 | 2,552,729 | 90% | 0.0549* |
| Codex | MiMo | 609 | 21.0 | 1,336,211 | 90% | 0.0790* |
| Codex | Astra (xhigh) | 216 | 8.9 | 428,257 | 87% | 1.32* |

`*` = not billed per call (ChatGPT login); priced at OpenRouter list price.

What it means:
- Cost is driven by prompt caching, not by the number of calls. A 20-call agent is about 5 times cheaper than one big call on the same model (0.011 vs 0.052 on Luna), because 90% of its tokens are cached.
- The one-shot mean prompt is 235k-293k tokens, far larger than the case-study prompt (about 75k). Calls above 272k input tokens fall in a price tier about twice as expensive (p. 12).
- Cheap is not fast. Flash costs about 5 cents with Codex but takes 574 s per case. Sol with the SQL agent takes 45 s.
- All starred costs are estimates from list prices, not real bills. Every Codex row is starred.
- The table covers only the simple harnesses. There is no cost table for the published agents; their cost is only in Figure 1.

## Key findings to cite (with page numbers)

- Averaged over three mid-tier models, simple harnesses reach PR@1 65-77%, published LLM agents 16-53%, non-LLM methods 6-39%, random 5.5% (p. 4; Table 3, p. 6).
- The weakest simple harness (one-shot, 65.3%) leads the best published agent (FoA, 53.3%) by 12 points (p. 4).
- A z-score baseline (NSigma, 38.9%) beats two published LLM agents, DecompRCA (28.5%) and mABC (15.6%) (p. 4; Table 3, p. 6).
- Paired bootstrap (10,000 resamples, 95%): SQL agent and Codex beat the best published agent on every model they ran on, by 14 to 24 points; one-shot only on Flash and Haiku (p. 10). One-shot's 5.9-point lead on Luna is not significant (p. 5).
- RCAtlas: 2,359 released cases, 542 screened, 348 pass eight exclusion rules, 90 sampled across 23 scenarios (pp. 3-4). 194 of 542 screened cases (36%) were rejected; most common reasons: unclean before-period (69) and no evidence of the fault in the telemetry (56) (pp. 3, 11).
- Validation used automatic checks plus an LLM judge (Claude Sonnet 5.5); ITBench-SRE used automatic checks only (p. 11).
- All faults are injected "by chaos tools, by challenge organisers, or in drills" (p. 3).
- Published agents prescribe 0.10 (mABC, lower bound) to 1.00 (DecompRCA) of their model calls; simple harnesses 0.00 (p. 6; Table 6, p. 7). The ratio does not order accuracy inside the published group (p. 6).
- With the fault type withheld, FoA on Luna picks the generic SOP in 69 of 90 cases; only four of 12 SOPs read logs (p. 10).
- Single-pass noise: three passes of Codex on Luna give 62%, 69%, 76%; on Sol passes differ by at most 4.5 points (p. 7).
- Stronger model: U (cases solved in some but not all passes) falls from 32-36 to 7-8 from Luna to Sol, while A rises only 2-7 points (p. 7).
- More reasoning effort: 2-4 points of PR@1 at 1.5 to 4 times the wall time (p. 7); over all levels, time times 1.5 to 7 and RR change of -2 to +7 points (p. 11).
- Cost: Luna with Codex 68.9% for under one cent per case; Flash with Codex 85.6% for about five cents; Sol with SQL agent 85.6% in 45 s; best run 88.9% at about 26 cents and 277 s (p. 8).
- 76-95% of agent prompt tokens are served from the provider cache; SQL agent on Luna costs USD 0.011 per case vs 0.052 for one-shot (p. 11).
- On node-level faults agents mention the true node in 85-90% of runs but mostly blame a pod or service on it (p. 11).
- RCAEval injects into only five services per system, so guessing among injected services hits 20% (p. 11).

## Quotable sentences

Spacing in these quotes was restored by hand because the text extraction dropped many spaces. Check each against the PDF before use.

> "A method that walks the call chain and inspects only the calls a service receives cannot see a service that stops receiving them." (p. 5)

> "the clear divide is between harnesses that prescribe nothing and agents that prescribe something." (p. 6)

> "A larger budget buys exploration; a stronger model buys direction." (p. 7)

> "a comparison between methods based on one pass of a weak model can flip." (p. 7)

> "Our results do not show that domain knowledge is useless. They show that fixing it into the control flow hurts when a procedure does not fit the case" (p. 8)

> "Offering procedures to the model as optional guidance, rather than prescribing them, is a natural next step." (p. 8)

> "it measures how much of an investigation is fixed, not that this fixing causes the lower accuracy; an ablation that lifts the prescriptions from one agent would test that directly." (p. 8)

## Methodology weaknesses and things glossed over

- **The causal claim is not tested.** The title says simple wins because the model is "free to look, free to reason". The evidence is one case study (one case, one model) and a descriptive ratio that does not order accuracy inside the published group (p. 6). The authors admit an ablation is missing (p. 8). So "why simple wins" is a reasonable story, not a result.
- **Published agents were run outside their design conditions.** FoA normally gets the fault type in the alert to pick its SOP. Here it is withheld, and Luna falls back to the generic SOP in 69 of 90 cases (pp. 5, 10). This is fair as a test of "no leaked answer", but it means FoA's SOP-matching step was mostly disabled. The 12 SOPs were written by these authors, not the FoA authors (p. 5).
- **Three of five published agents are reimplementations** (FoA, RCAgent, DecompRCA). Only DecompRCA is said to reproduce its paper's numbers, and only on RCAEval RE1 (p. 3). No reproduction check is reported for FoA or RCAgent. RCAgent's expert was changed to also read metrics and traces (p. 11), which goes beyond "add no capability".
- **Implementation limits, not design, explain part of the gap.** RCA-Agent loses 16% of executor steps on Luna to a 16,384-token output cap (p. 10). mABC answers only 47 of 90 cases on Luna and declares "undetermined" in 42 of 89 (pp. 6, 10). RCAgent leaves 7-19 cases unanswered at its 30-step limit (p. 10). Unanswered cases score zero. Simple harnesses get up to 100 calls or one hour.
- **Averages are over different model sets.** Codex has no Haiku run and mABC has no DeepSeek run, yet Table 3 puts them in the same "mean over three models" column (p. 6). Codex's 77.2 is helped by this.
- **Few repeats.** Only simple harnesses on Luna, and SQL agent and Codex on Sol, are run three times (p. 4). All published-agent numbers are single passes. The paper itself shows single passes on Luna swing by 14 points (62-76%) (p. 7). So the published-agent numbers have unknown variance. No confidence intervals are printed for any number, only "significant / not significant".
- **No temperature control.** "No generation parameter is sent" (p. 4). Non-determinism is measured only for the simple harnesses.
- **Aptitude and unreliability from three passes.** Laban et al. use 90th and 10th percentiles over many samples; here it is best and worst of three (p. 7). With three samples A is biased low and U is noisy.
- **Small and uneven benchmark.** 90 cases; 27 from RCAEval (all service-level, near-solved at 90-94%). Several per-source and per-kind cells have 4-6 cases. Per-group claims rest on very few cases.
- **Validation by an LLM judge, no human review.** Claude Sonnet 5.5 reviews labels and evidence (p. 11). No agreement check with a human is reported. A case is excluded for "no evidence" only if neither the judge nor an automatic check finds evidence (p. 3). This may remove hard but valid cases, or keep cases the judge finds easy. It biases the benchmark toward cases an LLM can see.
- **How the 542 screened cases were chosen from 2,359 is not explained** (p. 3).
- **Possible selection toward LLM-friendly cases.** Sampling diversifies "clue coverage" (p. 11), and the screening judge is an LLM. Both steps happened "before method runs", which is good, but the judge and three of the tested models are LLMs of the same generation.
- **Data contamination is not discussed.** All eight sources are public. The only guard is a Codex rule "do not try to identify the source dataset" (p. 3). No check that models have not seen the labels.
- **All faults are injected.** No real production incidents. Single-fault only (multi-fault cases were excluded, p. 3). So the result is about fault-injection benchmarks.
- **Cost is partly estimated.** All Codex rows and the Sol and Astra one-shot rows are priced at list price, not billed (p. 12). Cost depends on 76-95% cache hits (p. 11), which depends on provider and on running cases back to back. Time excludes network waits. There is no cost table for the published agents.
- **The usability threshold is self-chosen.** "Usable" means above NSigma at 38.9% (p. 8). It is said to be fixed in advance, with no pre-registration to check.
- **One-shot is not hand-craft-free.** Its evidence package uses many tuned rules and thresholds (4 spreads, 10%, 20%, 120 series, 30 entities) (p. 11). The paper counts its prescribed ratio as 0.00 while DecompRCA's single call counts as 1.00 (p. 7). The line between the two is a judgment call.
- **Artifact hosting.** Code and case list are on a ufile.io link (p. 3), which is not an archival host. The 11 GB converted data is only "planned".
- **Root-cause entity only.** The task is localisation (which service, pod or node). It does not score fault type, explanation or fix. Agents often see the right node but name the wrong level (p. 11), which the scorer counts as fully wrong.

## Open questions the paper leaves

- Does knowledge given as optional guidance help a simple harness? The authors name this as the next step (p. 8). Our work can answer it directly: give a simple SQL or code agent retrieved past incidents as optional context and measure the change.
- Does memory of past incidents help or hurt? No tested system has it. OpsHarness [12] is cited as having such a layer and is deliberately not tested (p. 2). Our framing (a) fills this.
- When retrieved guidance does not fit the case, does it hurt as much as a wrong SOP did for FoA? The FoA case (generic SOP, no log step) is the closest evidence that mismatched prior knowledge misleads (p. 5). We can test this with hard-negative or distractor incidents.
- Is the gap caused by prescription? An ablation that lifts prescriptions from one agent is missing (p. 8). Not our focus.
- Do results hold on real incidents, multi-fault cases, or weaker and open models? (p. 8). Partly ours: we face the same real-vs-synthetic question (R1.3, R2.8).
- How large is pass-to-pass variance for the published agents? Not measured.
- Does the ordering hold with human-validated cases instead of an LLM judge? Not measured.
- Why are cases with all four data kinds the hardest (52-71%)? The paper reports it but does not explain it (p. 5). Possibly context length; they cite [9] but do not test it.
- Why do agents see the root cause in about 90% of cases and still miss it in about 30% on a weak model? (Figure 5, p. 8). Retrieved similar incidents might help exactly here, by giving "direction". We could test that.

## How we can use it

- **Related-work sentence (draft):** Recent evidence shows that simple LLM harnesses, which leave the choice of what to inspect to the model, are more accurate than hand-crafted RCA agents on 90 validated fault-injection cases (PR@1 65-77% vs 16-53%), but that study tests no system with memory of past incidents and names optional guidance as future work (Bi et al., 2026).
- **Method to borrow:**
  - Use a simple SQL or code agent as the downstream RCA base when we test retrieved incident memory. A hand-crafted pipeline would now be seen as a weak base.
  - Validity screening rules for public RCA cases (eight exclusion rules, p. 11) and the exact random-guess rate per case as a difficulty measure (p. 3).
  - Level-aware scoring: map an answer up to the labelled level before matching (p. 3).
  - Aptitude / unreliability over repeated passes (Equation 4, p. 7) to report non-determinism.
  - Paired bootstrap over cases, 10,000 resamples (p. 10).
  - Five cost metrics per case: wall time, calls, prompt tokens, completion tokens, cached share, billed USD (Table 8, p. 12). Mark clearly which costs are billed and which are estimated.
  - A usability threshold fixed in advance (the best non-LLM baseline) before drawing a Pareto frontier (p. 8).
- **Compare with our results:**
  - Their PR@1 numbers on Online Boutique and OTel Demo sources (RCAEval, AIOps 2022/2025, ITBench-SRE, RCA-100) are entity-localisation scores. Our Hit@5 is retrieval of past tickets. These are different tasks and must not be put in one table.
  - Their finding that more context does not make a case easier (all-four-kinds cases are hardest, p. 5) matches our own result that an extra trace tool was harmful on Online Boutique. Worth a sentence in discussion.
  - Their 14-point single-pass swing on a weak model is a reference point for how many runs we need.
- **Weakness or reviewer comment of ours it helps fix:**
  - **N.1 (novelty):** the paper shows the field has not tested incident memory on top of simple harnesses and asks for it. "When does retrieved incident memory help or hurt a simple RCA harness" is an open, named question.
  - **R1.5 (comparison with incident-level systems):** gives a list of incident-level RCA systems with comparable numbers (FoA, RCAgent, RCA-Agent, mABC, DecompRCA) and shows that a simple harness is the baseline to beat. It also shows three of them have no released code, which supports a choice to compare against simple harnesses instead.
  - **R2.7 (cost measurement):** a template for per-case cost reporting, and a warning that list-price estimates must be flagged. It also shows cache share changes cost by about 5 times.
  - **R3.1, R3.12 (multiple runs):** direct evidence that single passes can flip a comparison (p. 7).
  - **R1.3, R2.8 (real vs synthetic):** even this large benchmark is fully fault-injected, and its validation is by an LLM judge. This shows our limit is shared by the field, and that screening public cases for validity is expected.
  - **Framing (b):** 36% of screened public cases failed validity rules, and RCAEval's 20% guess rate among injected services (p. 11), are usable facts for a benchmark-validity argument.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Direct link on the agent side. The task is LLM agents analysing metrics, traces, logs and events. The result says: give the agent raw data and a query tool (SQL or a shell), and do not fix the steps. This applies to any agent that reads LTTng, perf or eBPF output: a fixed checklist can skip the one signal that matters.
- The NSigma/BARO failure is a useful lesson for metric analysis. They rank only rises, so a metric that drops (requests collapsing to zero) ranks last (p. 5). A service that goes silent is a classic blind spot. Checks for outliers should look at both directions.
- Agents see the right node in 85-90% of node-level cases but blame a pod on it (p. 11). Node-level causes (CPU, memory, I/O contention) are where kernel-level signals would help. The benchmark has no kernel traces, so this is a gap, not a result.
- No kernel tracing is used anywhere in the paper. Telemetry is application-level only.

## To verify

- arXiv id, URL and posting date. The search hint says arXiv 2610.35767; the extracted text shows no arXiv id, date, venue or DOI. Check the PDF first page or arXiv before citing. BibTeX `eprint` is left empty for this reason.
- Table 4 and Table 5 were garbled in extraction (mixed together on p. 6). Values above were rebuilt from the row fragments and cross-checked: per-model means match Table 3 and Appendix A (for example FoA 54.4/58.9/46.7 as Luna/Flash/Haiku, p. 10). Column order used: Luna, Haiku, Flash, MiMo, Sol, Astra. Confirm against the PDF, especially which model has "not run" for the SQL agent (read as Astra) and for Codex (read as Haiku).
- Table 3 "PR@1 by data kinds" column headers are icons and were lost. Group sizes are 10, 4, 10, 49, 17. Only the 17-case (all four kinds) and the metrics-only 10-case groups can be named from text. Per-kind values are therefore not copied into these notes except those named in the text.
- Table 1: the four data-kind count columns (metrics/traces/logs/events) also lost their icon headers. Totals read as 90 / 70 / 76 / 17; the order is assumed from the caption.
- Figures 1-8 are not recoverable from text. In particular the cost and time of the published agents appear only in Figure 1. The claim that DecompRCA is "the cheapest and fastest of all" (p. 8) could not be checked against numbers.
- The "5.9-point" one-shot lead on Luna (p. 5) vs 60.4 - 54.4 = 6.0 from Tables 4-5. Likely rounding; confirm.
- The text says the SQL agent makes "27 calls per case" (p. 7) and Table 6 gives 26.8, while Figure 5 and Table 8 give 19.7 on Luna. The first is a three-model mean and the second is Luna only; confirm.
- All quotes had their spacing restored by hand; check wording against the PDF.
- Model names (GPT-6 Luna, GPT-6.1 Sol, GPT-6 Astra, DeepSeek V4.1 Flash, Claude Haiku 5.5, MiMo-V2.6-Pro) are copied as printed on p. 4; the header row of Table 4 shows only short forms.
- The ufile.io artifact link (p. 3) was not opened. Check whether it is still live before citing the artifact.
