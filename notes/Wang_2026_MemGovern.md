# MemGovern: experience cards from GitHub issues as memory for code agents

## Citation

- **APA:** Wang, Q., Cheng, Z., Zhang, S., Liu, F., Xu, R., Lian, H., Wang, K., Yu, X., Yin, J., Hu, S., Hu, Y., Zhang, S., Liu, Y., Chen, R., & Wang, H. (2026). MemGovern: Enhancing code agents through learning from governed human experiences. {venue and arXiv id: to verify, not printed in the text}
- **In-text:** (Wang et al., 2026)
- **PDF:** `referenced-research-papers/Wang_2026_MemGovern.pdf`
- **Version:** preprint. The first page carries the date "2026-01-14" (p. 1) and no venue. Page numbers here are those of this 17-page preprint and may differ in any published version.
- **Cite key:** wang2026memgovern

```bibtex
@misc{wang2026memgovern,
  author  = {Wang, Qihao and Cheng, Ziming and Zhang, Shuo and Liu, Fan and Xu, Rui and Lian, Heng and Wang, Kunyi and Yu, Xiaoming and Yin, Jianghao and Hu, Sen and Hu, Yue and Zhang, Shaolei and Liu, Yanbing and Chen, Ronghao and Wang, Huacan},
  title   = {MemGovern: Enhancing Code Agents through Learning from Governed Human Experiences},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Notes on the citation block:
- Author order and names are copied from p. 1. The first four authors are marked as equal contribution (p. 1). Two different authors have the initial "S. Zhang" (Shuo Zhang, Shaolei Zhang).
- The search hint says arXiv 2601.06789. The id is not printed in the extracted text, so it is not in the BibTeX. See "To verify".
- Code link printed on p. 1: https://github.com/QuantaAlpha/MemGovern

## Why it matters for our paper (2–4 lines)

It is the closest "memory from past resolved issues" system on the code side: 135K cards built from GitHub issue + PR + patch, given to a bug-fixing agent. It reports with/without numbers on 8 models and one case where plain RAG lowers the score. Use it in related work and in the motivation: it shows the average gain but never asks when a useful precedent exists, and it says nothing about leakage. That gap is what our incident-memory study would measure.

## At a glance

| Item | Detail |
| --- | --- |
| Type | method (system) with an empirical evaluation |
| Data source | GitHub (Issue, PR, Patch) triplets from repositories with more than 100 stars (p. 7); evaluation on SWE-bench Verified (p. 7, p. 14) |
| Scope (country, system, domain) | Open-source bug fixing by LLM code agents; SWE-Agent is the base agent (p. 3) |
| Period | Not stated. No collection dates and no date cutoff are given anywhere |
| Sample size (N, unit) | About 150K triplets, 135K experience cards after de-duplication (p. 7); 500 benchmark issues (p. 14); 8 LLM backbones in Table 1 (p. 6) |
| Main method | LLM pipeline (GPT-5.1) turns each triplet into a two-layer card; the agent gets two tools, Search (embedding cosine over the index layer, top-k = 10) and Browse (full card) (p. 4-5, p. 7) |
| Evaluation (metric, baseline) | Resolved rate (%) on SWE-bench Verified, decided by developer unit tests; baseline is SWE-Agent with the same LLM (p. 6, p. 14) |
| Main finding (one line, with number) | Resolved rate goes up on all 8 backbones, by +2.4 to +9.4 points; the paper reports an average of 4.65 (p. 6, p. 7) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: code agents have a "closed-world" limit. They fix bugs from scratch or from local context and ignore past human fixes on GitHub.
- MemGovern "governs" raw GitHub data into "experience cards" and adds an "agentic experience search".
- Numbers: 135K cards; resolution rate on SWE-bench Verified improves "by 4.65%" (p. 1). This is percentage points averaged over models, not a relative gain (see Table 1 notes).
- Presented as a plug-in.
- Figure 1 (p. 1) compares SWE-Agent and MemGovern per backbone. The figure itself is lost in extraction; Table 1 has the same numbers.

### 1. Introduction (p. 2-3)

- Motivation: developers rarely fix bugs from scratch; they search for similar past problems (p. 2). The paper cites older studies for this, it does not measure it.
- Two stated obstacles (p. 2):
  - Issue and PR threads are noisy (social talk, process messages).
  - Projects differ in terms, module layout and style, so fix knowledge does not transfer easily.
- Claim that this is why most approaches stay with within-repository retrieval (p. 2).
- Two parts of the system: "experience governance" (clean and standardize into cards) and "agentic experience search" (several rounds of search and browse) (p. 2-3).
- Base agent: SWE-Agent. Headline: "improves the ability of code agents to resolve real-world bugs by 4.65% on average, owing to 135k governed experience cards" (p. 3).
- Figure 2 (p. 2) contrasts MemGovern with existing methods; content not recoverable from the text.

### 2. Related Work (p. 3)

- Memory construction: early fix-pattern mining from commits (Pan et al., 2009; Kim et al., 2013); ExpeRepair (dual memory banks); SWE-Exp (experiences from agent trajectories).
- Code agents: SWE-agent, AutoCodeRover, Agentless, SWE-Fixer (110K instances for fine-tuning), BugPilot, Co-PatcheR.
- Their positioning: existing work stays inside one repository or uses the agent's own past runs. MemGovern uses cross-repository human records (p. 3).
- What is missing: no comparison experiment against ExpeRepair or SWE-Exp. They are only cited.

### 3. MemGovern (p. 3-6)

**3.1 Experience Governance (p. 3-5).** Three stages: selection, standardization, quality control.

- **3.1.1 Hierarchical Experience Selection (p. 4)**
  - Repository selection: take the top-M repositories by `Score(r) = λs·log(1+Stars) + λi·log(1+Issues) + λp·log(1+PRs)` (Eq. 1, p. 4). M and the three weights are not given.
  - Instance purification: keep only "closed-loop" (Issue, PR, Patch) triplets. A triplet needs an explicit link between the issue and merged code, a parsable diff, and "diagnostic anchors (e.g., stack traces)" (p. 4).
  - Threads are dropped when the "technical-content ratio" is below τ = 0.2 (p. 4). How this ratio is computed is not explained.
- **3.1.2 Experience Standardization (p. 4-5)**
  - An LLM first removes greetings, merge notices and repeated logs ("content purification") (p. 4).
  - Each card has two layers:
    - **Index Layer**: what an agent can see at the start. A normalized Problem Summary plus Diagnostic Signals (exception types, error signatures, component tags). Repository-specific identifiers are removed on purpose so cards match across repositories (p. 4-5).
    - **Resolution Layer**: Root Cause, an abstract Fix Strategy, and a short Patch Digest (p. 5).
  - Formal form: `E_i = <Index = I_i, Resolution = R_i>` (Eq. 2, p. 5).
  - Meaning: retrieval is done on symptoms only; the fix knowledge is read only after a card is chosen.
- **3.1.3 Checklist-Based Quality Control (p. 5)**
  - An LLM scores each card on a checklist. If the total is below a threshold γ, it gives feedback and only the weak sections are regenerated. At most three rounds (p. 5).
  - γ, the checklist items, and how many cards failed are not given.
  - The same family of LLM both writes and grades the cards. No human check of card correctness is reported.

**3.2 Experiential Memory Search (p. 5-6).**

- **3.2.1 Dual-Primitive Interface (p. 5-6)**
  - **Searching**: query q is embedded and compared with each card's Index Layer by cosine similarity (Eq. 3, p. 5). Returns a ranked list of K candidates with scores. The embedding model is not named.
  - **Browsing**: returns the Resolution Layer of one selected card (p. 5-6).
- **3.2.2 Progressive Agentic Search (p. 6)**
  - The agent builds a query from symptoms, failing test names, stack traces and module names, then calls Search.
  - It reads the previews and picks which cards to Browse. If results look weak it can rewrite the query and search again (p. 6).
  - "Analogical transfer": the agent maps the old fix to the current code, as a triplet Root Cause Pattern → Modification Logic → Validation Strategy (p. 6).
  - The agent is free to browse nothing. So a form of abstention is possible by design, but the paper never measures how often it happens.

### 4. Experiments (p. 7)

- **4.1 Setup**: SWE-bench Verified; details in Appendix A (p. 7).
- **4.2 Configuration (p. 7)**
  - Repositories: "active, well-maintained open-source repositories from GitHub with more than 100 stars" (p. 7). No count of repositories, no list, no languages.
  - "approximately 150K Issue–PR–Patch triplets" after cleaning; processed with "GPT-5.1 (medium reasoning)"; "After de-duplication, the final experience card collection contains 135K items" (p. 7).
  - So about 15K triplets (10%) are lost between the two numbers. The paper puts this on de-duplication; it does not say how many failed quality control.
  - Tools added to SWE-Agent: Experience Search (query, top-k, default 10 previews) and Experience Browse (card index → full card) (p. 7).
  - **Leakage: nothing is said.** There is no date cutoff relative to the benchmark issues, no statement that the 12 SWE-bench repositories (django, sympy and so on) were removed, and no statement that the 500 benchmark issues or their fix PRs were removed. SWE-bench repositories are popular and active, so the selection rule (stars, issues, PRs) would favour them.
- **4.3 Main Results (p. 7)**
  - Text says "across seven LLMs" but Table 1 has eight SWE-Agent/MemGovern pairs (p. 6, p. 7).
  - Gains are larger for weaker models; token overhead is called an acceptable trade-off for "around 4.65%" (p. 7).

### 5. Analysis (p. 7-11)

- **5.1 Ablation of Experience Governance (p. 7-8)**
  - Memory size: 10% to 100% of the 135K cards (Figure 4). Text says performance rises "steadily" and gains are "monotonic rather than abrupt" (p. 8). No numbers in the text; the figure is lost.
  - Memory quality: same size, raw PR+Patch records versus governed cards (Figure 5). Text says raw records "can occasionally provide partial benefits" but are "unstable and model-dependent" (p. 8). No numbers in the text.
- **5.2 Superiority of Agentic Search (p. 8-9)**: Table 2, three ways to use the same memory. See the table notes below. This is where plain RAG lowers one model's score.
  - Authors' explanation for RAG doing worse: both RAG variants "conflate breadth with depth, making them highly sensitive to noise: weakly related experiences are injected directly into the context, often disrupting the generation process" (p. 9).
  - This explanation is not tested with a controlled experiment. It is supported by one case study (B.1).
- **5.3 Effect of Various Retrieval Sizes (p. 9)**: top-K sweep (Figure 4). Text: gains at small K, then a plateau; "performance does not degrade at larger K" (p. 9). No numbers in the text; K values tested are not listed.
- **5.4 Effect of Repository Selection (p. 9)**
  - Human evaluation on "100 randomly sampled GitHub repositories with S_r ≥ 100 and similar Issue volumes" (p. 9).
  - Four Top-10 subsets: by stars only, issues only, PRs only, and their combined score.
  - "Two experienced software engineers" judge whether issues in each subset can be turned into reusable experience (p. 9). Their method gives the highest share (Figure 7). No numbers in the text, no agreement statistic, no count of issues judged.
  - This is the only human judgment in the paper. It rates raw issues by repository-ranking rule. It does not rate retrieved cards for a given bug.
- **5.5 Can Agent Learn from Experience? (p. 10)**: share of agent steps by action type (Figure 6).
  - Info Gathering: 15.0% → 11.3% with MemGovern.
  - Code Editing: 40.9% → 33.3%.
  - Code Execution: 19.6% → 22.3%.
  - Raw Experience setting: 35.4% Code Execution.
  - All on p. 10. Which model these come from is not stated in the text.
  - Meaning: with cards the agent spends less of its steps exploring and editing and more on running tests. This is the only evidence that touches localization, and it is indirect. It is a share of steps, not a count, and no localization accuracy is measured.
- **5.6 Case Study (p. 11, Figure 8 on p. 10)**
  - Django `order_by()` crash when `Meta.ordering` holds query expressions.
  - Baseline writes a type-check bypass that breaks the function's return contract. MemGovern uses a card whose Root Cause says "OrderBy expressions were accepted... without explicit validation" (p. 11) and writes a fix that takes `field.expression.name`.
  - The retrieved card reads very close to the benchmark bug itself. The paper does not say which repository or issue the card came from. This is the place where leakage would show, and it is not ruled out.

### 6. Conclusion (p. 11)

- Repeats: 135k cards, "improves 4.65% resolution rates on the SWE-bench" (p. 11). The benchmark is SWE-bench Verified.

### Limitations (p. 11)

- Only one limit is named: extra tokens from searching the memory. They judge it acceptable given the average 4.65 gain. Future work: compressing memory length (p. 11).
- Not mentioned: leakage, single run, misleading cards, cost of building the cards, Python-only benchmark.

### Appendix A. Experimental Setup (p. 14)

- SWE-bench Verified: 500 real GitHub issues; the model gets the issue text and the repository; correctness is checked by developer unit tests (p. 14).
- Baselines listed: SWE-Agent, AppMap Navie, AutoCodeRover, CodeAct, SWESynInfer (p. 14). AppMap Navie is not in Table 1. The three mini-SWE-agent rows in Table 1 are not listed here.
- Models listed: four open-source (DeepSeek-V3.1-Terminus, Qwen3-Coder-30B, Kimi-K2-Instruct, Qwen3-235B) and five closed (GPT-4o, GPT-4o mini, Claude Sonnet 4, GPT-5, Gemini 3 Pro) (p. 14). That is nine models. Table 1 has eight. Gemini 3 Pro has no row.

### Appendix B. Additional Case Study Analysis (p. 14-16)

- **B.1 Agentic search versus RAG (p. 14, Figure 9 on p. 15)**
  - Django issue: `number_format` prints small decimals in scientific notation.
  - Plain RAG query "django numberformat decimal_pos" pulled in cards about frontend CSS alignment ("text-align: right") and locale separators (p. 14). The agent then wrote a wrong fix using `abs(number)` early in the function, which breaks sign handling.
  - With Search then Browse, the agent found a card about "scientific notation cutoff", rejected the frontend ones, and added a threshold check (p. 14).
  - This is the paper's only concrete example of a misleading look-alike. It is one case, chosen by the authors.
- **B.2 Governance versus raw records (p. 14-15, Figure 10 on p. 16)**
  - Django `HttpResponse` with `memoryview` objects from PostgreSQL.
  - Raw PR+Patch records carried unrelated material about `BaseHandler` and `make_bytes`. The agent handled `memoryview` but not `bytearray` (p. 14).
  - The governed card's fix strategy said "Handle memoryview and bytearray objects." and the agent fixed both (p. 14-15).
  - Same concern as 5.6: the card names exactly the two types the benchmark fix needs. Source of the card is not given.

### Appendix C. Experience Card Schema (p. 15, Figure 11 on p. 17)

Six fields (p. 17):
- **Problem Summary** (string): short technical summary of the bug pattern. Must not contain repository names, commit hashes or very specific variable names.
- **Signals** (list, 10-18 items): short terms (2-4 words) taken only from the issue content: mechanism, symptom, trigger, component, plus aliases.
- **Root Cause** (string): causal chain from trigger to failure. If unsure, 1-2 candidates with evidence.
- **Fix Strategy** (string): design-level summary, with constraints, trade-offs and risks. Must not restate the patch line by line.
- **Patch Digest** (string): Changed Areas and 3-8 Key Chunks saying what changed and why. No raw diffs.
- **Verification** (string): how to reproduce, tests added, edge cases. "If the patch has no tests, propose minimal steps with expected outcomes." (p. 17)

Notes:
- Section 3.1.2 names three Resolution Layer parts (Root Cause, Fix Strategy, Patch Digest). The schema adds Verification as a sixth field.
- The Verification rule lets the LLM invent a test plan when the PR has none. That part of a card is then not human experience.
- Removing repository names makes cards cross-repository, and also hides where a card came from. A same-repository or same-issue card cannot be spotted by the agent or by a reader.

## Tables and figures explained

### Table 1 (p. 6): main results, SWE-bench Verified, resolved rate in %

Δ is in percentage points against SWE-Agent with the same LLM. Tokens are in millions, cost in US dollars; the table says "Avg." but does not say per what (most likely per issue). The last two columns are my own arithmetic from the table values.

| LLM | SWE-Agent | MemGovern | Δ | Tokens (M) base → mem | Cost ($) base → mem | Token change | Cost change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude-4-Sonnet | 66.6 | 69.8 | +3.2 | 2.29 → 2.35 | 6.94 → 7.27 | +3% | +5% |
| GPT5-Medium | 65.0 | 67.4 | +2.4 | 0.78 → 0.91 | 1.14 → 1.33 | +17% | +17% |
| DeepSeek-V3.1T | 62.8 | 65.8 | +3.0 | 0.89 → 0.95 | 0.18 → 0.19 | +7% | +6% |
| Qwen3-235B | 47.2 | 55.4 | +8.2 | 1.17 → 1.42 | 0.09 → 0.10 | +21% | +11% |
| Kimi-K2-Instruct | 43.8 | 51.8 | +8.0 | 0.57 → 1.14 | 0.26 → 0.53 | +100% | +104% |
| Qwen3-Coder-30B | 48.0 | 51.4 | +3.4 | 0.92 → 0.99 | 0.07 → 0.07 | +8% | 0% |
| GPT-4o | 23.2 | 32.6 | +9.4 | 0.73 → 0.97 | 1.38 → 1.84 | +33% | +33% |
| GPT-4o-Mini | 14.0 | 17.2 | +3.2 | 0.99 → 1.37 | 0.14 → 0.20 | +38% | +43% |

Other baselines in the same table, without cost (p. 6): AutoCodeRover GPT-4o 28.8; CodeAct GPT-4o 30.0; SWESynInfer GPT-4o 31.8; mini-SWE-agent with DeepSeek-V3.2-Reasoner 60.0, Claude-4-Opus 67.6, GPT-5.2 69.0. The source of these numbers (own runs or leaderboard) is not stated.

What the numbers mean:
- The benchmark has 500 issues (p. 14), so one issue is 0.2 points. +3.0 points is 15 more issues fixed. +9.4 is 47 more issues. +2.4 is 12 more.
- Every model improves, but the size falls in two groups. Three models gain 8 to 9.4 points (Qwen3-235B, Kimi-K2, GPT-4o). The other five gain 2.4 to 3.4 points.
- The paper says gains are larger for weaker models (p. 7). That is only partly true: the weakest model, GPT-4o-Mini (14.0), gains just 3.2, the same as the strongest, Claude-4-Sonnet.
- The headline 4.65: the plain mean of the eight Δ values in Table 1 is 5.1 (sum 40.8 / 8). The mean of seven values leaving out Qwen3-235B is 4.66, which fits "seven LLMs" and "4.65". This is my arithmetic; the paper does not say which models are in the average.
- Cost: the overhead is small for strong models (Claude +5% cost) and large for some weak ones (Kimi-K2 doubles; GPT-4o +33%). So the "slightly higher token consumption" in the Limitations (p. 11) is not accurate for every model.
- These are runtime costs only. The cost of making 135K cards with GPT-5.1, with up to three refine rounds each, is never reported.
- No repeated runs, no confidence intervals, no significance test. A 2.4 to 3.4 point gap is 12 to 17 issues out of 500 from a single run.

### Table 2 (p. 7): ways to use the same memory

| LLM | Base agent | w/ RAG | w/ Agentic RAG | w/ Agentic Search |
| --- | --- | --- | --- | --- |
| DeepSeek-V3.1-T | 62.8 | 64.4 (+1.6) | 63.4 (+0.6) | 65.8 (+3.0) |
| Qwen3-Coder | 48.0 | 46.8 (−1.2) | 48.6 (+0.6) | 51.4 (+3.4) |
| GPT-4o | 23.2 | 31.2 (+8.0) | 31.2 (+8.0) | 32.6 (+9.4) |

Definitions (p. 8): RAG = one retrieval before the repair, all retrieved cards injected. Agentic RAG = retrieval can be triggered during debugging, results still injected in full. Agentic Search = Search then selective Browse.

What the numbers mean:
- **The negative case:** with Qwen3-Coder, plain RAG gives 46.8 against a base of 48.0. That is −1.2 points, or 6 fewer issues fixed out of 500. Same cards, same model, only the way of use differs.
- For GPT-4o almost all of the gain comes from having the memory at all: plain RAG already gives +8.0, and agentic search adds only 1.4 points (7 issues) on top.
- For DeepSeek, Agentic RAG (+0.6) is worse than plain RAG (+1.6). The paper's text says agentic search beats both, but it does not comment on this reversal.
- Differences of 0.6 to 1.6 points are 3 to 8 issues from one run each. Without repeats it is not possible to tell them from run-to-run noise. This applies to the −1.2 as well: it is a real observed drop, but its size is within what a rerun might change.
- How many cards plain RAG injects is not stated. If it injects all 10 full cards, the comparison mixes "selective reading" with "less text in the context".
- Only 3 of the 8 models are tested here.

### Figure 4 (p. 7): memory size and top-K

Two plots: resolved rate at 10%-100% of the 135K cards, and resolved rate at different top-K. The plots are lost in extraction. From the text only: rising and monotonic with size (p. 8); rising then flat with K, no drop at large K (p. 9). Which models and what values: not recoverable.

Meaning for us: the size curve is the paper's only evidence about coverage. More cards means a higher chance that some relevant card exists. It is an indirect answer to "how often does a useful precedent exist", with no per-issue count.

### Figure 5 (p. 8): raw PR+Patch records versus governed cards

Same memory size, different content. Values lost in extraction. Text says raw is unstable across models and governed is consistently better (p. 8).

### Figure 6 (p. 9): action mix

Share of steps on code editing versus other actions for base, raw experience and MemGovern. Values quoted in the text are in section 5.5 above (p. 10). The rest is lost.

### Figure 7 (p. 9): human evaluation of repository selection

Share of issues judged reusable under four ranking rules. Values lost. Their rule is highest according to the text (p. 9).

### Figures 8, 9, 10 (p. 10, 15, 16): case studies

Side-by-side agent traces. Only the captions and the prose descriptions survive. See 5.6, B.1, B.2.

### Figure 11 (p. 17): card schema

Fully readable. See Appendix C above.

## Key findings to cite (with page numbers)

- 135K experience cards are built from about 150K GitHub Issue-PR-Patch triplets, from repositories with more than 100 stars, using GPT-5.1 (p. 7).
- A card has an Index Layer (problem summary, diagnostic signals) used for retrieval and a Resolution Layer (root cause, fix strategy, patch digest) read only after selection (p. 4-5); the full schema has six fields including Verification (p. 17).
- On SWE-bench Verified (500 issues), adding MemGovern to SWE-Agent raises the resolved rate on all 8 tested backbones, from +2.4 points (GPT5-Medium, 65.0 → 67.4) to +9.4 points (GPT-4o, 23.2 → 32.6) (p. 6).
- The authors report an average gain of 4.65 (p. 1, p. 7, p. 11).
- Plain single-shot RAG over the same cards lowers Qwen3-Coder from 48.0 to 46.8 (−1.2 points), while agentic search raises it to 51.4 (p. 7).
- For GPT-4o plain RAG already gives +8.0 of the +9.4 total (p. 7).
- Runtime cost per model rises between 0% and about 104%; for example Claude-4-Sonnet $6.94 → $7.27 and Kimi-K2 $0.26 → $0.53 (p. 6).
- With cards, the share of Info Gathering steps falls from 15.0% to 11.3% and Code Editing from 40.9% to 33.3%; Code Execution rises from 19.6% to 22.3% (p. 10).
- The only stated limitation is extra tokens (p. 11).
- The paper states no date cutoff and no exclusion of benchmark repositories or issues from the memory (checked p. 4, p. 7, p. 14; nothing found).

## Quotable sentences

> "they attempt to fix bugs from scratch or solely using local context, ignoring the immense historical human experience available on platforms like GitHub" (p. 1)

> "After verification and data cleaning, we obtained approximately 150K Issue–PR–Patch triplets." (p. 7)

> "After de-duplication, the final experience card collection contains 135K items." (p. 7)

> "In contrast, both RAG variants tend to conflate breadth with depth, making them highly sensitive to noise: weakly related experiences are injected directly into the context, often disrupting the generation process." (p. 9)

> "Standard RAG often suffers from semantic drift, where retrieved documents share surface keywords but differ in technical substance." (p. 14)

> "A limitation of MemGovern lies in the additional tokens generated when searching the memory during agent execution." (p. 11)

Note: the extraction dropped many spaces between words. The quotes above have the spaces put back; check the wording against the PDF before using them.

## Methodology weaknesses and things glossed over

- **Leakage is not addressed at all**: no date cutoff, no removal of the SWE-bench repositories, no removal of the 500 benchmark issues or their fix PRs. The memory could contain the benchmark's own answer, or a later issue that refers to it. All three case studies are Django bugs where the retrieved card states the needed fix very closely (p. 11, p. 14). The reported gains cannot be separated from leakage.
- **Cards hide their source**: repository names and identifiers are removed by design (p. 4-5, p. 17). This helps matching, but it also makes leakage impossible to see from the card.
- **No time ordering**: a real agent can only use issues resolved before the new one is filed. The memory here is one static pool with no timestamps in the setup. The result says nothing about what is available at filing time.
- **Single run, no variance**: no repeats, no confidence intervals, no tests. Many reported differences are 3 to 17 issues out of 500 (Table 1, Table 2).
- **The headline average does not match the table**: mean of the eight Δ values is 5.1, the paper says 4.65 and "seven LLMs" with eight rows shown (p. 6, p. 7). Appendix A lists nine models including Gemini 3 Pro, which has no results (p. 14).
- **No per-issue analysis**: no count of issues where a relevant card existed, no split between "good card found", "no card", "only look-alike cards". No count of issues that flipped from solved to unsolved after adding the memory. The net gain hides any harm.
- **No retrieval metric**: no recall or precision of Search. Only end-to-end resolved rate.
- **Misleading experiences are shown by anecdote only**: one RAG case (B.1) and one raw-record case (B.2), both picked by the authors.
- **The RAG explanation is not tested**: "noise disrupts generation" (p. 9) is a reasonable story, but there is no experiment that injects known-irrelevant cards and measures the drop. The amount of text injected is also not controlled.
- **Card quality is judged only by an LLM**: the same pipeline writes and scores the cards (p. 5). No human sample check of whether Root Cause or Fix Strategy are correct. The Verification field may be invented when the PR has no tests (p. 17).
- **Many settings are missing**: M, λ weights, γ, the checklist, the embedding model, number of repositories, languages, how the technical-content ratio is computed (p. 4-5, p. 7).
- **Human evaluation is thin**: two engineers, no agreement score, no counts, and it rates repository ranking, not usefulness of memory for a bug (p. 9).
- **Build cost is missing**: only runtime tokens and dollars are reported. Processing about 150K triplets with GPT-5.1 and up to three refine rounds is a large one-time cost that is not reported.
- **Baselines**: no comparison with other memory systems named in related work (ExpeRepair, SWE-Exp). Other baselines in Table 1 use different scaffolds and partly different models, so they do not show much.
- **One benchmark, one scaffold**: SWE-bench Verified is Python-only with 12 repositories; only SWE-Agent is used, although the system is called plug-and-play.
- **Action-mix evidence is weak**: shares of steps, model not named, no link to success or to localization accuracy (p. 10).

## Open questions the paper leaves

- How often does a useful earlier issue exist for a new bug at filing time? Not measured. Our study's question 1 answers this directly with a time-ordered pool.
- How much of the gain is leakage? A rerun with only cards dated before each benchmark issue, and without the benchmark repositories, would tell. Our time-ordered design builds this in.
- Does the memory help because it finds the right files (localization) or because it suggests the edit? The paper only measures final test pass. Our question 3 targets localization.
- What happens on issues with no real precedent, or with only look-alikes? Does the agent ignore the memory or get pulled off course? The Qwen3-Coder RAG drop and case B.1 suggest harm is real. Our three-way split (precedent / none / look-alike) measures it.
- Can the agent tell when nothing relevant exists? Browsing is optional, but abstention is never measured. Our question 4.
- Would engineers agree that the retrieved cards are useful? No human judgment of retrieved items. Our question 5.
- Is the −1.2 for plain RAG stable over reruns and over other models? Only 3 models, one run each.
- Do same-repository earlier issues help more than cross-repository ones? The design removes repository identity, so the paper cannot say. Our pool can keep this label.
- What does it cost to build and keep such a memory up to date? Not reported.

## How we can use it

- **Related-work sentence (draft):** "MemGovern turns about 150K GitHub issue-PR-patch triplets into 135K structured experience cards and reports gains of 2.4 to 9.4 points in resolved rate on SWE-bench Verified across eight LLMs, while plain retrieval-and-inject over the same cards lowered one model by 1.2 points (Wang et al., 2026). The study reports only net end-to-end gains: it does not say whether a relevant precedent existed for each issue, does not use a time-ordered memory, and does not state whether the benchmark's own repositories or issues were kept out of the memory."
- **Method to borrow:**
  - The two-layer record: retrieve on symptoms only (what is known at filing time), read the fix only after selection. This maps well to incident tickets: symptoms and signals for retrieval, root cause and resolution kept apart.
  - The three-arm comparison in Table 2 (inject once / inject on demand / search then selectively read) as a template for our "how memory is used" arms.
  - Raw record versus cleaned record as an ablation (Figure 5).
  - Reporting tokens and dollars next to each accuracy number (Table 1).
- **Compare with our results:**
  - Their with/without gap (+2.4 to +9.4 points, single run) is the reference effect size for "memory helps on average". Our split by precedent / none / look-alike would show where that average comes from.
  - Their −1.2 RAG case is a published example that retrieved memory can hurt. It supports framing (a) "when does it help and when does it hurt".
  - Any comparison must note the tasks differ: they measure test-passing patches on code, we measure triage and RCA on incidents.
- **Weakness or reviewer comment of ours it helps fix:**
  - **N.1 (novelty):** this paper and similar ones show an average gain and stop. None measures precedent existence at filing time, leakage-free time order, or harm from look-alikes. That is a clear gap to claim.
  - **R1.5 (incident-level systems):** it is a strong recent memory-from-past-issues system to cite and position against. A direct run is hard: the 135K cards have no stated dates, so they cannot be used in a time-ordered study without re-deriving them.
  - **R2.7 (cost):** Table 1 is a model for cost reporting (tokens and dollars per configuration). It also shows a gap we should not repeat: no build cost. We should report both build and runtime cost.
  - Also relevant to R3.1/R3.12 (multiple runs): the single-run design here is a weakness we can point to and avoid.

**Which of our five questions it answers:**

| Our question | Answered? | Why |
| --- | --- | --- |
| 1. How often a useful earlier issue exists at filing time | Not at all | No per-issue count, no time order. Only an indirect hint from the memory-size curve (p. 8). |
| 2. Whether it can be retrieved | Partly | Describes a retrieval design and shows top-K matters (p. 9), but reports no retrieval metric. Only end-to-end resolved rate. |
| 3. What it changes for fix localization, split by precedent / none / look-alikes | Partly | Gives with/without resolved rate on 8 models (p. 6) and one RAG drop (p. 7). No localization metric and no split. Action-mix shares (p. 10) are an indirect hint. |
| 4. Abstention | Not at all | The agent may choose not to browse (p. 6), but this is never measured. |
| 5. Human check | Not at all for retrieved memory | Two engineers rate repository-ranking rules only (p. 9). No human judgment of card correctness or usefulness. |

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about code bug fixing; it uses no traces, metrics or runtime logs. One loose idea carries over: the card's "Signals" field (exception types, error signatures, component tags, p. 17) is the text-side version of what telemetry signatures would be for an incident record, and the index/resolution split could be applied to incident tickets that carry log or trace evidence. The paper does not test this.

## To verify

- arXiv id (hint: 2601.06789) and any venue: not printed in the extracted text. Check the PDF header or arXiv page before citing. BibTeX `journal`, `volume`, `number`, `pages`, `doi` are left empty for this reason.
- Whether the public repository (https://github.com/QuantaAlpha/MemGovern, p. 1) documents a date cutoff, the repository list, or removal of SWE-bench repositories and issues. The paper does not. This decides how strongly we can state the leakage concern.
- Figures 1, 4, 5, 6, 7, 8, 9, 10 are lost in extraction. Needed from the PDF: the values in Figure 4 (memory size and top-K curves, and which models), Figure 5 (raw versus governed), Figure 7 (share of reusable issues per ranking rule), and the full Figure 6 action mix.
- Which model the action-mix numbers on p. 10 belong to.
- Which models are in the "4.65" average. My arithmetic: all eight Δ in Table 1 average 5.1; seven without Qwen3-235B average 4.66.
- "Seven LLMs" (p. 7) versus eight rows in Table 1 (p. 6) versus nine models in Appendix A (p. 14); Gemini 3 Pro and AppMap Navie are listed in Appendix A but have no row in Table 1.
- Table 1 "Avg. Tokens (M)" and "Avg. Cost ($)": the unit of averaging (per issue is assumed) is not stated.
- Table 1 and Table 2 columns were read from garbled text. The Δ values match the differences of the resolved rates, so the pairs are consistent, but confirm against the PDF.
- Model names differ between places ("DeepSeek-V3.1T", "DeepSeek-V3.1-T", "DeepSeek-V3.1-Terminus"; "GPT5-Medium", "GPT-5"; "Claude-4-Sonnet", "Claude Sonnet 4"). Treated as the same models.
- Quotes had missing spaces in the extraction; wording should be checked against the PDF.
- Whether the retrieved cards in the three Django case studies come from the Django repository or from the benchmark issues themselves. Not stated in the text; the figures may show it.
