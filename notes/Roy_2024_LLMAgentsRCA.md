# Exploring LLM-based agents for root cause analysis (Roy et al.)

## Citation

- **APA:** Roy, D., Zhang, X., Bhave, R., Bansal, C., Las-Casas, P., Fonseca, R., & Rajmohan, S. (2024). Exploring LLM-based Agents for Root Cause Analysis. {venue, pages, DOI: to verify}
- **In-text:** (Roy et al., 2024)
- **PDF:** `referenced-research-papers/Roy_2024_LLMAgentsRCA.pdf`
- **Version:** Preprint (arXiv version, 12 pages). The file still carries the ACM template placeholders: "Conference'17, July 2017, Washington, DC, USA" and "https://doi.org/XXXXXXX.XXXXXXX" (p. 1). So the real venue, pages and DOI are not in the text I read. Page numbers below are the arXiv pages and may differ from a published version.
- **Cite key:** roy2024llmagentsrca <!-- citation tooling comes later; keep the key stable -->

```bibtex
@misc{roy2024llmagentsrca,
  author  = {Roy, Devjeet and Zhang, Xuchao and Bhave, Rashi and Bansal, Chetan and Las-Casas, Pedro and Fonseca, Rodrigo and Rajmohan, Saravan},
  title   = {Exploring LLM-based Agents for Root Cause Analysis},
  journal = {},
  year    = {2024},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Fields left empty on purpose. Search metadata (NOT confirmed by the text I read) says arXiv 2403.04123, published venue unconfirmed. See "To verify".

Authors, title and the year 2024 are confirmed from the ACM reference format block and copyright line on page 1. Roy is at Washington State University and did the work "during an internship at Microsoft" (p. 1, footnote). The other six authors list Microsoft (p. 1). The company is named openly as Microsoft (p. 1, p. 8, p. 10).

## Why it matters for our paper (2–4 lines)

This is the closest prior test of "does more incident memory help RCA?" and its answer is a null: adding the discussion comments of retrieved past incidents changes text metrics by about 1 point or less, in both directions. It also shows that plain retrieval (RAG) gives the most "correct" answers but 40% of its answers contain made-up facts. But there is no no-retrieval baseline, no statistical test, no telemetry, and the data is private. We use it in related work, in the motivation for framing (a) "when does incident memory help or hurt", and as a warning about evaluation design.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study (static dataset) plus a small qualitative case study |
| Data source | Private. Microsoft "internal incident portal" (p. 5). Not released. No code or data link anywhere in the paper |
| Scope (country, system, domain) | Cloud services at Microsoft; case study with the "Azure Fundamental Team" (p. 8) |
| Period | Incidents from 01/01/2020 to 09/30/2021 (p. 5). Case study: 4 weeks (p. 8) |
| Sample size (N, unit) | 107,000 unique incidents: 102,000 train (used as retrieval corpus), 2,000 evaluation, 3,000 test. Only 100 evaluation and 500 test incidents are actually used (p. 5). Manual labelling: 97 predictions per model for 3 models (Table 3, p. 7; the text says 100, p. 6). Case study: "a small set of incidents", number not given (p. 8); 14 KBA documents (p. 9) |
| Main method | Zero-shot ReAct agent (GPT-4 8k, LangChain, max 20 steps) with two tools: Q&A over the raw incident text, and retrieval of historical incidents (p. 4-5) |
| Evaluation (metric, baseline) | Text similarity to the engineer-written root cause: C-BLEU, S-BLEU, rougeL, METEOR, BERTScore (p. 6). Manual coding by two authors into precise / imprecise / hallucination / error types (p. 6). Baselines: retrieval baseline RB (k=3, 6, 10), CoT, IR-CoT (p. 6) |
| Main finding (one line, with number) | ReAct is slightly less often correct (35% vs 39% for RB and CoT) but hallucinates far less (4% vs 12% CoT vs 40% RB) (p. 7); adding discussion comments moves every metric by about 1 point or less, with mixed sign (p. 8) |

## Section-by-section notes

Note on the source: I read a text extraction of the PDF. Many words are glued together. Figure 2 is missing. Tables 1 to 4 came out interleaved with other text; I separated the rows and checked them against the numbers quoted in the running text (see "Tables and figures explained"). Quotes have spaces restored by me.

### Abstract (p. 1)

- Problem: earlier LLM approaches to RCA cannot "dynamically collect additional diagnostic information such as incident related logs, metrics or databases" (p. 1).
- What they do: evaluate "a ReAct agent equipped with retrieval tools, on an out-of-distribution dataset of production incidents collected at a large IT corporation" (p. 1).
- Claim 1: ReAct "performs competitively with strong retrieval and reasoning baselines, but with highly increased factual accuracy" (p. 1).
- Claim 2 (the one we care about): adding discussions from incident reports "surprisingly does not yield significant performance improvements" (p. 1).
- Claim 3: a case study with a Microsoft team where the agent gets real diagnostic tools.
- What it means: "significant" here is not a statistical statement. No test is run anywhere in the paper (see weaknesses).

### 1. Introduction (p. 1-2)

- RCA is called one of the most labour- and skill-intensive parts of incident management (p. 2).
- Prior work they build on: Ahmed et al. [1] (fine-tuned LLMs, title and description only) and Chen et al. [8] RCACopilot (hand-built handlers, predicts a root cause category, not a specific root cause) (p. 2).
- The gap they state: "one of the first steps performed by OCEs is collection of novel diagnostic data that is not present in the incident report" (p. 2). Earlier LLM systems cannot do this.
- Why agents are hard here (p. 2): data is confidential and out of distribution; few-shot reasoning traces are hard to write; query tools need domain knowledge (which database, which query language).
- Two guiding questions (p. 2): can LLM agents do RCA without fine-tuning, and what are the practical issues in real use.
- They say the static evaluation "establishes a lower bound for their performance" (p. 2), because the agent has no team-specific tools there.
- Why discussions were tried (p. 2): they add context, and they "contain records of the diagnostic steps followed by OCEs for past incidents", which could work "in lieu of few-shot examples to guide the agent".
- Five contributions (p. 2): first empirical study of ReAct for RCA on real incidents; qualitative analysis of success and failure modes; test of discussion comments; a real-world case study; a list of challenges.

### 2. Background and related work (p. 2-4)

- **2.1 (p. 2-3):** incident life cycle is detection, triaging, diagnosis, mitigation.
- **2.2 RCA (p. 3):** Figure 1 gives one example incident (title plus a short customer description about a "Specified blob does not exist" error). RCA needs three things: symptoms from the report, extra diagnostic data, and domain expertise (p. 3). Similar symptoms "can emerge from distinct root causes" (p. 3). This is the hard-negative problem in one sentence.
- **2.3 Automated RCA (p. 3):** they adopt the task from Ahmed et al. [1]: given an incident report, predict a specific root cause as free text. They do not fine-tune. They contrast with RCACopilot, which needs predefined handlers.
- **2.4 Augmented LLMs and agents (p. 3-4):** short background on retrieval augmentation, tools, ReAct, Reflexion.

### 3. LLM-based agents for RCA (p. 4-5)

- **Why ReAct (p. 4):** mixes reasoning and tool use; adapts step by step instead of making one long plan; easy to extend with reflection and memory.
- **3.1 Overview (p. 4):** thought, action, observation loop. Built with LangChain. The loop LLM is called the "planner". Maximum 20 iterations "due to time and resource constraints" (p. 4).
- **3.2 Zero-shot prompting (p. 4):** they wanted few-shot examples but with only title and description they "found it extremely challenging to come up with reasoning traces grounded in the available information that would arrive at the correct root cause" (p. 4). What this means: even the authors could not reason from the report to the true root cause. The static task is close to unanswerable for many incidents.
- **3.3 Agent evaluation (p. 4):** no simulated environment exists for RCA, because engineers do not record every diagnostic step and services differ by team. So the agent is tested in "a restricted setting" with no specialised services. They say this is a lower bound and makes the comparison with non-agent baselines fair.
- **3.4 Tools (p. 4-5):**
  - *Incident Details:* a question-answering tool over the raw incident description. Reason: some reports hold logs and stack traces that get lost in summarisation (p. 4-5).
  - *Historical Incidents:* retrieves past incidents. Two variants (p. 5):
    - **ReAct BR:** uses the target incident title and description plus the agent's query, and returns the retrieved documents directly. Dense retriever only (SentenceTransformer), because the query is a passage.
    - **ReAct S+Q:** two steps. The planner writes a search query. Then it asks questions over the retrieved set, and a second LLM with the retrieved incidents in its prompt answers. This separates the query from the target report and avoids context overflow.
  - k = 3 documents per query, "while still maintaining an overall budget of 10 retrieved documents for parity with other baselines" (p. 5).

### 4. Research questions (p. 5)

- RQ1: how good is the agent with only general tools (historical incident retrieval and Q&A over the report)?
- RQ2: do discussion comments help? Key design detail: "we augment incidents in our retrieval corpus with associated discussion comments post-retrieval, to ensure that the presence of the comments does not affect retrieval" (p. 5). So the same incidents are retrieved in both conditions. Only the content shown to the model changes. This is a clean design for isolating the effect of the extra content.
- RQ3: how good is the agent with a team's own tools? Answered by a case study with a chat interface (p. 5).

### 5. Methodology (p. 5-6)

- **5.1 Dataset (p. 5):**
  - Source: "our internal incident portal", 01/01/2020 to 09/30/2021.
  - "107,000 unique incidents, which we split into a train (102,000), evaluation (2000) and test (3000) sets" (p. 5).
  - To save cost they "randomly sample 100 incidents from the evaluation set and 500 incidents from the test set" (p. 5). So all reported test numbers are on 500 incidents.
  - The training set is the retrieval corpus.
  - Inputs: incident title and description. For RQ2, discussion comments are added to the historical corpus.
  - Summarisation: gpt-3.5-turbo summarises descriptions and root causes. Discussions are longer, so they are split into chunks, each chunk is summarised, and the summaries are recombined, with the LLM at each step (p. 5).
  - They admit the summaries cannot be checked: "the summarization process is difficult to evaluate due to a lack of reference summaries" (p. 5). They rely on qualitative checks and end-to-end RCA scores.
  - How the split was made (random or by time) is not stated.
- **5.2 Base LLMs (p. 5):** GPT-4 8k for everything except summarisation (gpt-3.5-turbo).
- **5.3 Retrievers (p. 5):** corpus is the whole training split. Dense: all-mpnet-base-v2 with Max Marginal Relevance search. Sparse: BM25.
- **5.4 Baselines (p. 6):** all use historical incident retrieval with budget k = 10.
  - RB (Retrieval Baseline): retrieve top-k past incidents with known root causes using title and description; put them in the prompt as few-shot examples.
  - CoT: zero-shot, adds "Let's think step by step" (p. 6).
  - IR-CoT: after each reasoning step, that step is used as a retrieval query.
  - There is no baseline without retrieval.
- **5.5 Automatic metrics (p. 6):** BLEU (corpus and segment level), METEOR, rougeL are word-overlap scores; BERTScore is an embedding similarity score.
- **5.6 Qualitative analysis (p. 6):**
  - Authors say the automatic metrics "are not able to accurately measure factual accuracy or conclusively establish semantic equivalence" (p. 6). Generic answers such as "there was a transient network issue" or answers that restate the report can score well (p. 6).
  - "two authors conduct a qualitative coding on a sample of 100 predictions for three models (300 annotations in total)" (p. 6). Disagreements were settled by discussion. No agreement score is given.
  - Coding scheme (Table 1) adapted from Yao et al. [40], refined after a pilot on 20 predictions (p. 6).
  - Correct has three kinds: Precise, Imprecise (misses some details), and Hallucination (matches the root cause but adds unrelated false facts). The last often shows up as invented fix actions, "e.g. the incident was resolved by restarting the affected cluster", that "did not take place" (p. 6).
  - Incorrect has: Hallucination, Insufficient Evidence (model declines to predict), Reasoning Error, Retrieval Error, Other.
  - "Other" covers plausible, specific, but wrong answers, often because the report points to "external links that are inaccessible for the models" (p. 6).

### 6. RQ1 and RQ2 results (p. 6-8)

**6.1 RQ1 (p. 7)**

- More retrieved incidents help the retrieval baseline on word-overlap metrics (k=3 to k=10), but BERTScore barely moves. Authors' reading: more incidents give "access to domain specific terms" (p. 7). In plain words, the gain may be vocabulary copying, not better diagnosis.
- CoT has the best C-BLEU (6.31) but the differences "are well within the margin of error for C-BLEU [19]" (p. 7). No margin is computed by them.
- RB (k=10) is best on the other lexical metrics. ReAct variants are lower on lexical metrics, near RB (k=3).
- IR-CoT is the weakest despite multi-step retrieval.
- Important confound: ReAct variants "retrieve a mean of 4 unique historical incidents on average, with an average of 2 lookups per incident" (p. 7). The tool is stateless, so the same incidents come back for different queries. So ReAct sees about 4 past incidents while RB and CoT see 10.
- Their explanation: the title and description hold too little information to write different queries (p. 7).
- BERTScore differs by less than 1 point across all models (0.857 to 0.866). They conclude "neither reasoning nor additional historical incidents drastically change the semantic content of predictions" (p. 7).
- Manual labelling (Table 3, p. 7):
  - Accuracy: CoT and RB (k=10) 39%, ReAct S+Q BM25 35%.
  - 28 of 97 examples are solved by all three models.
  - ReAct alone solves 4. In all 4, ReAct "was able correctly filter out (in its reasoning steps) historical incidents that share some lexical similarity with the target incident report but ultimately are semantically quite different, whereas the other two models incorrectly include them" (p. 7). This is direct, small-scale evidence that look-alike past incidents mislead plain retrieval prompting.
  - CoT and RB solve 8 and 9 examples that ReAct misses. Two of these are ReAct reasoning errors; the rest are ReAct saying there is not enough evidence (p. 7).
  - Hallucination inside correct answers: 26% (10/38) for RB (p. 7).
  - Hallucination among incorrect answers: 49% (29/59) RB, 18% (11/59) CoT, 6% (4/63) ReAct (p. 7).
  - ReAct declines to answer far more often: "66%" of its incorrect predictions are Insufficient Evidence, vs 32% CoT and 18% RB (p. 7). From Table 3 the ReAct figure is 39/63 = 62%, not 66% (see To verify).
  - "Other" errors: RB 32%, CoT 45%, ReAct 12% (p. 7). Many are answers that are "too generic" or "plausible based on historical incidents but incorrect" (p. 7).
  - CoT makes fewer reasoning errors than ReAct (2 vs 10 in Table 3). They blame the more complex ReAct prompt in zero-shot, and trouble keeping the prompt format in long runs (p. 7).
- Authors' summary: the higher correctness of RB comes "at the cost of factual accuracy, despite the grounding offered by retrieval" (p. 7). CoT has the same correctness with fewer hallucinations, with the same retrieval. So the difference is the explicit reasoning step.
- RQ1 takeaway box: correctness 35% (ReAct) vs 39% (baselines); hallucination rate 4% ReAct vs 12% CoT vs 40% RB (p. 7).

**6.2 RQ2 (p. 7-8)**

- Four models are re-run with discussions attached to the retrieved incidents: RB (k=10), CoT, ReAct BR, ReAct S+Q BM25 (Table 4, p. 8).
- "incorporating discussions provides mixed results on model performance for lexical metrics across different models" (p. 7).
- RB (k=10): small gains on C-BLEU, S-BLEU, rougeL; small drop on METEOR ("< 1") (p. 8).
- CoT: worse on all lexical metrics: "C-BLEU (-0.13), S-BLEU (-0.39), and METEOR (-0.7) and rougeL (-1)" (p. 8).
- ReAct BR: "rougeL (+0.1) and METEOR (+0.8)", C-BLEU "(-0.1)", no change in S-BLEU (p. 8).
- ReAct S+Q BM25: no change in C-BLEU, S-BLEU, rougeL; METEOR "(+0.24)" (p. 8).
- Their reading of size: "these small differences in metric scores (≤ 1) are likely not be perceivable to human annotators, as has been empirically observed in NLP [19], as well as SE [26]" (p. 8).
- BERTScore: discussions do "not significantly impact the performance of the 4 models" (p. 8).
- Manual check: "a small set of model predictions (20) in the presence vs absence of discussions"; they "do not observe any meaningful differences in the semantic content of the produced root cause" (p. 8). No counts are given for this check.
- **Authors' explanation: three factors, stated as a conjecture (p. 8).**
  1. Most RCA-relevant comments report the result of a diagnostic step. The model cannot repeat those steps, because it has no access to the same diagnostic services. So the comments describe a path the model cannot walk.
  2. Titles and descriptions are sparse. A comment may say "symptom X means root cause Y", but symptom X is not in the target report, mainly when it "must be elicited using troubleshooting steps" (p. 8). So the model cannot link the comment to the new incident.
  3. Discussion threads are noisy: "lots of administrative content" such as acknowledgements and status updates (p. 8). They filter only by length heuristics, so many low-value comments stay in. They name LLM-based filtering as a better option they did not use.
- None of the three factors is tested. They are guesses.
- RQ2 takeaway box: discussions do "not clearly improve models' performance on RCA"; lexical metrics go both ways; semantic metrics "remain largely unchanged" (p. 8).

### 7. Practical implementation of RCA agent: a case study (p. 8-10)

- **7.1 Approach (p. 8):** 4 weeks with the Azure Fundamental Team, mostly unstructured discussions. They identified the team's diagnostic services, built tools, and ran demonstrations on "a small set of incidents" in a chat interface.
- **7.2 KBAs (p. 8):** knowledge base articles hold diagnosis guides and example database queries. Many monitor-triggered incidents are tagged with a KBA. For the others, engineers first spend time finding the right KBA.
- **7.3 Tools (p. 9):**
  - Database Query Tool: a Query Execution Engine (custom query language "somewhat similar to SQL", needs cluster address and database name) plus a Pandas DataFrame Query Engine, where a second LLM answers questions over the result table using a Python interpreter.
  - KBA Q/A Tool: vector store over chunks of 14 KBA documents; if the incident has a linked KBA, that one is used directly.
  - KBA Planning Tool: same as the Q/A tool but named as a planning action. Reason: ReAct's eager step-by-step style "can be detrimental to high level planning" (p. 9); it starts doing things before it has a plan. Putting a planning tool in the action space makes it plan first.
  - Human Interaction Tool: the agent can ask the engineer for information. The UI lets engineers interrupt, check tool runs and give feedback. Reason: the agent "struggles to make progress when key information is missing in the KBAs (such as missing cluster address for DB queries)" (p. 9).
- **7.4.1 (p. 9):** the team has many KBAs. Simple incidents with a KBA can be handled by new engineers. Complex ones need "(> 1.5 years)" of experience (p. 9).
- **7.4.2 (p. 9-10):**
  - Simple incident (Figure 3, a "[SettingDrift]" alert with empty description): two outcomes. Case 1 is a false positive (no tenants on the cluster). Case 2 needs mitigation.
  - The report alone cannot tell the two apart: "it is not possible to identify whether it is a false alarm or not based only on the incident report" (p. 9-10). And even a lucky correct guess is of no use, because "the OCE would still have to carry them out to verify the prediction" (p. 10).
  - Case 1: the agent "is able to correctly identify case 1 consistently" (p. 10). It read the KBA, adapted the sample query, ran it and read the table.
  - Queries sometimes failed on the first try. Showing the error message to the agent let it fix them (p. 10).
  - One engineer quote: "amazed by the tool's capability to automatically discern the right parameters and even rectify mistakes" (p. 10).
  - Case 2 needs one more filtering step on the table. Here "the agent is unable to resolve this error consistently" (p. 10). Engineers fixed it by hand through the human-in-the-loop feature.
  - Complex incidents (several KBAs, a series of queries, need "at least a year of experience"): the agent made a plausible plan but "was only ever able to successfully execute one or two diagnostic steps before reaching the iteration limit (20)" (p. 10). Reason: needed information is spread over several KBAs.
  - Raising the limit does not solve it because the context fills up (p. 10).
  - No counts are given: not how many incidents, how many trials, or what "consistently" means.
- **7.5 Learnings (p. 10):**
  - KBAs are critical. Incident reports "typically only contain the outcome of diagnosis steps (commonly in discussion comments) rather than operational knowledge of how these steps must be performed" (p. 10). This supports factor 1 of the RQ2 explanation: past incidents tell you what was found, not how to find it.
  - Tool use for diagnosis needs trial and error; surface error messages to the agent. Idea: smaller fine-tuned models for tool use.
  - Complex incidents need multi-trial runs with reflection or long-term memory. They suggest a system "where learnings from a specific team's incidents can be stored in a database, and retrieved for performing RCA on future incidents" (p. 10). This is proposed, not built.
  - Human intervention is needed for trust and for steps the agent cannot reach.

### 8. Threats to validity (p. 10-11)

- Internal Microsoft data; may not hold elsewhere (p. 10).
- Only 500 test incidents for budget reasons; they argue random sampling and a sample size used in prior work reduce the risk (p. 11).
- Manual labels may be biased; they adapted criteria from prior work and discussed hard cases (p. 11).
- Not mentioned: no statistical tests, single run, no agreement score, authors as annotators, no no-retrieval baseline, unequal retrieval budgets, unverified summaries.

### 9. Conclusion and future work (p. 11)

- ReAct "can perform competitively with strong baselines such as retrieval augmented generation and CoT, while offering substantially lower rates of factual inaccuracies" (p. 11).
- Discussion comments do "not have a significant impact on the agent's performance, revealing the limitations of performing RCA on a static dataset" (p. 11). Note how they frame the null: as a limit of static evaluation, not as proof that discussions are useless.
- Main future work: "the construction of a simulated RCA environment" (p. 11).
- There are no appendices. Pages 11-12 are references.

## Tables and figures explained

**Figure 1 (p. 3): example incident.** Title is a support ticket id, severity and "Specified blob does not exist"; description is a short customer story with two error strings. It shows how little the model gets: a few lines of symptoms, no telemetry.

**Figure 2 (p. 4): example ReAct trajectory.** Content missing from the text extraction.

**Table 1 (p. 6): manual annotation criteria.** Correct = Precise / Imprecise / Hallucination. Incorrect = Hallucination / Insufficient Evidence / Other / Reasoning Error / Retrieval Error. Note that "Hallucination" appears on both sides; an answer can be counted correct and still contain false facts.

**Table 2 (p. 6): RCA performance on the test set (500 incidents), without discussions.**

| Model | C-BLEU | S-BLEU | rougeL | METEOR | BertS |
| --- | --- | --- | --- | --- | --- |
| RB (k=3) | 4.73 | 4.64 | 18.48 | 21.62 | 0.863 |
| RB (k=6) | 5.66 | 5.56 | 19.78 | 23.25 | 0.865 |
| RB (k=10) | 5.97 | 5.74 | 20.30 | 24.11 | 0.866 |
| CoT | 6.31 | 5.60 | 19.91 | 22.02 | 0.865 |
| IR-CoT ST | 3.91 | 3.67 | 16.97 | 18.50 | 0.859 |
| IR-CoT BM25 | 4.61 | 4.02 | 17.56 | 19.94 | 0.860 |
| ReAct BR | 5.53 | 4.90 | 17.45 | 19.23 | 0.858 |
| ReAct S+Q BM25 | 5.59 | 4.73 | 17.43 | 18.72 | 0.857 |
| ReAct S+Q ST | 5.27 | 4.58 | 17.35 | 18.60 | 0.857 |

What the numbers mean:
- Lexical metrics are on a 0 to 100 scale. All values are low: BLEU about 4 to 6, rougeL about 17 to 20. So every model's text overlaps little with the engineer's root cause. The whole table sits in a narrow band.
- BERTScore runs from 0.857 to 0.866, a range of 0.009. It does not separate the systems at all. This is weak evidence about the systems and strong evidence that the metric is not useful here.
- The only dose-response for retrieved incidents: RB from k=3 to k=10 gains +1.24 C-BLEU, +1.10 S-BLEU, +1.82 rougeL, +2.49 METEOR, +0.003 BertS (my subtraction from Table 2, p. 6). Most of the gain comes from k=3 to k=6. This is the largest effect in the paper and it is still small, and it has no k=0 anchor.
- "the largest difference between these models on METEOR (2.09)" (p. 7) is RB (k=10) 24.11 minus CoT 22.02. It checks out.
- The automatic ranking (RB first, ReAct last) is the opposite of the factual-accuracy ranking in Table 3. So the lexical metrics reward the model that hallucinates most.

**Table 3 (p. 7): manual labelling, counts out of 97 per model.**

| Outcome | Type | RB (k=10) | CoT | ReAct S+Q BM25 |
| --- | --- | --- | --- | --- |
| Correct | Imprecise | 2 | 7 | 5 |
| Correct | Hallucination | 10 | 1 | - |
| Correct | Precise | 26 | 30 | 29 |
| Correct | All | 38 | 38 | 34 |
| Incorrect | Hallucination | 29 | 11 | 4 |
| Incorrect | Insufficient Evidence | 11 | 19 | 39 |
| Incorrect | Other | 19 | 27 | 8 |
| Incorrect | Reasoning Error | - | 2 | 10 |
| Incorrect | Retrieval Error | - | - | 2 |
| Incorrect | All | 59 | 59 | 63 |

What the numbers mean:
- Accuracy: 38/97 = 39% for RB and CoT, 34/97 = 35% for ReAct. The gap is 4 predictions out of 97. With this sample size that gap is far inside sampling noise (my judgement; the paper gives no interval or test).
- Precise answers are nearly the same for all three: 26, 30, 29. RB only reaches 38 "correct" because 10 of its correct answers also contain invented facts.
- Total hallucinations (correct + incorrect): RB 39/97 = 40%, CoT 12/97 = 12%, ReAct 4/97 = 4%. These match the takeaway box (p. 7). This 10x gap between RB and ReAct is the one large effect in the paper.
- ReAct trades wrong answers for refusals: 39 Insufficient Evidence vs 11 for RB. If we count "answered and correct" over "answered", ReAct is 34/58 = 59% and RB is 38/86 = 44% (my calculation, not in the paper). This is probably what the authors mean by "ReAct has the highest precision among the 3" (p. 7), but they do not define precision.
- Roughly 60% of incidents are wrong for every model. With only title and description, most root causes cannot be recovered.
- Retrieval Error is only 2 cases and only for ReAct. Retrieval quality was not labelled for RB and CoT, so we cannot tell how many of their errors come from bad retrieved incidents.

**Table 4 (p. 8): test set results with discussions added.** Arrows are the paper's own markers against Table 2.

| Model | C-BLEU | S-BLEU | rougeL | METEOR | BertS |
| --- | --- | --- | --- | --- | --- |
| RB (k=10) | 6.65 ↑ | 6.01 ↑ | 20.8 ↑ | 23.81 ↓ | 0.867 |
| CoT | 6.18 ↓ | 5.21 ↓ | 18.8 ↓ | 21.32 ↓ | 0.861 |
| ReAct BR | 5.44 ↓ | 4.91 | 17.8 ↑ | 20.04 ↑ | 0.854 |
| ReAct S+Q BM25 | 5.52 | 4.68 | 17.4 | 18.96 ↑ | 0.858 |

With minus without discussions (my subtraction, Table 4 minus Table 2; the paper prints only some of these in the text on p. 8):

| Model | C-BLEU | S-BLEU | rougeL | METEOR | BertS |
| --- | --- | --- | --- | --- | --- |
| RB (k=10) | +0.68 | +0.27 | +0.50 | -0.30 | +0.001 |
| CoT | -0.13 | -0.39 | -1.11 | -0.70 | -0.004 |
| ReAct BR | -0.09 | +0.01 | +0.35 | +0.81 | -0.004 |
| ReAct S+Q BM25 | -0.07 | -0.05 | -0.03 | +0.24 | +0.001 |

What the numbers mean:
- The largest gain is +0.81 METEOR (ReAct BR). The largest loss is -1.11 rougeL (CoT). Everything else is under 1 point on a 0 to 100 scale.
- Sign is mixed: of 16 lexical cells, 7 go up and 9 go down by my subtraction. There is no consistent direction for any metric across models.
- For comparison, going from k=3 to k=10 plain incidents moved RB by +1.1 to +2.5 points. So adding discussions has a smaller effect than adding a few more incidents, and even that was small.
- CoT is the only model hurt on every metric. More text in the prompt made the reasoning baseline slightly worse. The paper notes it but does not explain it.
- BERTScore changes are at most 0.004.
- The paper's text gives "rougeL (+0.1)" for ReAct BR (p. 8), while the tables give 17.45 to 17.8 = +0.35. The CoT rougeL "(-1)" is -1.11 from the tables. Small inconsistencies; Table 4 rougeL is printed with one decimal only.
- Bottom line for us: this is "no measurable effect on overlap metrics", not "no effect". The metrics were already shown to be poor at tracking correctness in RQ1, and the manual check for RQ2 was only 20 predictions with no counts.

**Figure 3 (p. 8): sample case-study incident.** Title "[SettingDrift] EnableAppliancePathCreation is drifted", description empty. It shows that monitor-raised incidents may carry no text at all, so text retrieval has almost nothing to match on.

## Key findings to cite (with page numbers)

- Data: 107,000 Microsoft incidents (01/01/2020 to 09/30/2021); 102,000 used as retrieval corpus; evaluation on a random sample of 500 test incidents (p. 5). Private.
- Manual correctness: RB (k=10) and CoT 39%, ReAct S+Q BM25 35% (p. 7), on 97 labelled predictions (Table 3, p. 7).
- Hallucination rate: 4% ReAct, 12% CoT, 40% RB (k=10) (p. 7).
- 26% (10/38) of the retrieval baseline's correct predictions contain hallucinations (p. 7).
- ReAct's unique wins (4 cases) all came from filtering out lexically similar but semantically different historical incidents that misled the other two models (p. 7).
- The agent used only about 4 unique historical incidents and 2 lookups per incident on average (p. 7).
- More retrieved incidents (k=3 to 10) raise lexical metrics but BERTScore changes by less than 1 point (p. 7; Table 2, p. 6).
- Adding discussion comments: differences of ≤ 1 point, mixed sign; CoT gets worse on all lexical metrics (C-BLEU -0.13, S-BLEU -0.39, METEOR -0.7, rougeL -1) (p. 8).
- Manual comparison with vs without discussions on 20 predictions found no meaningful difference in semantic content (p. 8).
- Authors' three conjectured reasons for the null: diagnostic steps in comments cannot be replayed without the diagnostic services; sparse target reports cannot be linked to the comments; threads are noisy and filtered only by length (p. 8).
- Even the authors could not write grounded reasoning traces from title and description to the correct root cause (p. 4).
- Case study: agent solved the simple false-positive case consistently, failed the case needing one extra filtering step, and on complex incidents completed only one or two diagnostic steps before the 20-step limit (p. 10).
- Incident reports hold the outcome of diagnosis steps, not the knowledge of how to do them (p. 10).

## Quotable sentences

> "We then extend this evaluation by incorporating discussions associated with incident reports as additional inputs for the models, which surprisingly does not yield significant performance improvements." (p. 1)

> "for any incident, one of the first steps performed by OCEs is collection of novel diagnostic data that is not present in the incident report." (p. 2)

> "we found it extremely challenging to come up with reasoning traces grounded in the available information that would arrive at the correct root cause." (p. 4)

> "While automatic metrics can serve as proxies for lexical and semantic similarity, they are not able to accurately measure factual accuracy or conclusively establish semantic equivalence." (p. 6)

> "ReAct was able correctly filter out (in its reasoning steps) historical incidents that share some lexical similarity with the target incident report but ultimately are semantically quite different, whereas the other two models incorrectly include them in consideration for their final prediction." (p. 7)

> "the higher correctness rates of the RB (k=10) come at the cost of factual accuracy, despite the grounding offered by retrieval." (p. 7)

> "While these comments shed light on the troubleshooting steps that lead to incident RCA and resolution, these steps cannot be replicated by models in the general setting; models do not have access to the same diagnostic services and resources that were utilized by OCEs" (p. 8)

> "Incorporating discussion comments into the historical corpus does not clearly improve models' performance on RCA." (p. 8)

> "incident reports typically only contain the outcome of diagnosis steps (commonly in discussion comments) rather than operational knowledge of how these steps must be performed." (p. 10)

> "even if an automated approach is able to correctly predict the outcome without carrying out the proper diagnostic steps, the OCE would still have to carry them out to verify the prediction." (p. 10)

> "One of the most promising directions for future work is the construction of a simulated RCA environment." (p. 11)

## Methodology weaknesses and things glossed over

- No baseline without retrieval — every model, including CoT, gets historical incidents (p. 6). So the paper cannot say whether retrieved incidents help at all. It only compares k=3/6/10 and with/without discussions.
- No statistical test, no confidence interval, single run — the words "significant" (p. 1, p. 11) and "within the margin of error" (p. 7) rest on a citation about BLEU in machine translation [19], not on their own data. GPT-4 run-to-run variation is never measured.
- The null on discussions is measured with metrics the paper itself says are poor — lexical metrics rank the most hallucinating model first (Table 2 vs Table 3). A real effect on correctness or on hallucination could be hidden. The manual check is 20 predictions with no numbers (p. 8). The full Table 3 style labelling was not repeated with discussions.
- Unequal retrieval budgets — RB and CoT see 10 incidents; ReAct sees about 4 unique ones (p. 7). So "agent vs RAG" is mixed up with "4 vs 10 incidents". ReAct's lower hallucination could partly come from seeing fewer incidents. The "parity" claim (p. 5) does not hold in practice.
- Sample size mismatch — text says 100 predictions per model and 300 annotations (p. 6); Table 3 sums to 97 per model and the text says "28/97" (p. 7). Three examples are dropped without a word. It is also not stated whether these come from the 500 test incidents or the 100 evaluation incidents.
- Numbers in the text do not all match Table 3 — "66%" Insufficient Evidence for ReAct is 39/63 = 62%; hallucination in correct answers "< 1% for CoT" is 1/38 = 2.6% (p. 7).
- Annotators are two of the authors, not incident owners, and no agreement score (for example Cohen's kappa) is reported (p. 6). Blinding to the model is not mentioned.
- "Correct" includes answers with false facts — 10 of RB's 38 correct answers contain hallucinations (Table 3). Headline accuracy of 39% hides that.
- Split method not stated — if the split is random and not by time, the retrieval corpus can hold incidents that happened after the test incident, including duplicates and follow-ups of the same outage. That would inflate all retrieval-based scores. The paper says nothing either way (p. 5).
- "Out-of-distribution" only means GPT-4 was not trained on this data. It is not a time or service shift test.
- Retrieval quality is never measured — no Hit@k or relevance labels. So we cannot separate "retrieved the wrong incident" from "retrieved the right one and misused it". Retrieval Error is labelled only for ReAct (2 cases).
- Summaries by gpt-3.5-turbo are unverified (p. 5) — discussion summaries go through chunk, summarise, recombine. Useful details may be lost before the model sees them. The null could be a summarisation effect. It is also unclear whether the reference root causes used for scoring are original or summarised.
- The three reasons for the discussion null are conjectures (p. 8) — no ablation tests any of them (for example, better filtering, or only incidents whose discussions hold diagnostic steps).
- Why CoT gets worse with discussions is not discussed.
- Why the RAG baseline hallucinates so much is not analysed — the invented "post-hoc resolution actions" (p. 6) look like text copied from retrieved incidents, but the paper does not check this. This is my reading, not theirs.
- Only one model family (GPT-4 8k), one embedding model, zero-shot only.
- Case study has no numbers — no count of incidents, trials or success rates; "consistently" is undefined; 14 KBAs, one team, 4 weeks. The agent failed on every complex incident described. The abstract's positive tone ("how agents can overcome the limitations of prior work", p. 1) is stronger than this evidence.
- Small inconsistency: complex incidents need "> 1.5 years" (p. 9) vs "at least a year" (p. 10) of experience.
- Nothing is released: no data, code or prompts.

## Open questions the paper leaves

- Do retrieved past incidents help RCA at all, compared with none? — Yes, we can answer. A no-memory arm on public benchmarks with fault ground truth is exactly framing (a).
- When do look-alike past incidents (similar words, different cause) mislead the model, and can an agent with telemetry reject them? Seen in 4 cases only (p. 7). — Yes. We can build hard negatives from fault labels and measure harm rate per incident.
- Do discussion comments help once the agent can actually run the diagnostic steps they describe? This is their own factor 1 (p. 8), untested. — Yes, in part. On benchmarks with queryable logs, metrics and traces, the agent can replay steps. Our Jira comments are the matching field.
- Does better filtering of comments (LLM-based, p. 8) change the result? — Possibly. Cheap ablation on our Jira corpus.
- Would the null hold with correctness against fault ground truth instead of text overlap? — Yes. This is the main upgrade we can offer.
- Does extra memory change hallucination rate even when accuracy stays flat? Not measured for discussions. — Yes, if we label or judge factual errors.
- Is the RAG baseline's 40% hallucination caused by copying from retrieved incidents? — Yes. We can measure copy rate against the retrieved tickets.
- How good was retrieval, and does the result depend on retrieval quality? — Yes. We have retrieval Hit@k for several pipelines and can bucket by relevance.
- Would a time-ordered split change the numbers? — Yes. We control the split.
- Can a "simulated RCA environment" be built (their main future work, p. 11)? — Already exists now in public benchmarks; we use them, we do not need to build one.
- Can learnings from past trials be stored and retrieved as team memory (p. 10)? — Partly. This is close to our incident memory idea, but they mean agent experience, not tickets.
- Does it hold outside Microsoft and with other LLMs? — Yes for public data; other LLMs if budget allows.

## How we can use it

- **Related-work sentence (draft):** Roy et al. (2024) gave a zero-shot ReAct agent a tool that retrieves past incidents from 102,000 private Microsoft incidents. On 97 hand-labelled predictions the agent was correct about as often as plain retrieval prompting (35% vs 39%) but hallucinated far less (4% vs 40%). Adding the discussion comments of the retrieved incidents changed text-overlap scores by about one point or less with mixed sign. The study has no condition without retrieval, uses no telemetry, reports no statistical test, and scores answers by overlap with the engineer's text, so it cannot say when incident memory helps and when it misleads.
- **Method to borrow:**
  - Attach the extra content after retrieval, so the retrieved set is the same in both arms (p. 5). Use this for our with/without comment or with/without root-cause-field ablations.
  - The error coding scheme in Table 1 (p. 6), mainly the split of "correct" into precise / imprecise / correct-with-hallucination, and "insufficient evidence" as its own outcome. Good base for our human rubric.
  - Report abstention separately from wrong answers; then report accuracy over answered cases too.
  - Track unique retrieved incidents per run and make the retrieval tool stateful to avoid duplicates (p. 7).
  - Add a planning tool to the action space so the agent plans before acting (p. 9), and return tool error messages to the agent (p. 10).
  - What to add that they lack: a no-retrieval arm, equal retrieval budgets, repeated runs with intervals, fault ground truth, retrieval relevance labels, hard negatives.
- **Compare with our results:**
  - Their effect sizes (≤ 1 point for discussions; +1.1 to +2.5 for k=3 to 10) are on text overlap, ours should be on fault ground truth. Not directly comparable. Say so.
  - Their hallucination gap (4% vs 12% vs 40%) is a reference point if we measure unsupported claims.
  - Their finding that the agent abstains much more (39 of 97) is something to check in our agent runs.
  - Their result that reasoning (CoT) with the same retrieval cuts hallucination from 40% to 12% (p. 7) is worth setting beside our agent-vs-pipeline numbers.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): gives a strong gap statement. The closest prior with/without-memory test is a null on overlap metrics, on private text, with no no-retrieval arm and no statistics. "When does incident memory help or hurt, measured on fault ground truth" is still open. It also limits us: "discussions do not help in a static text-only setting" is already published, so our claim must add telemetry or ground truth.
  - R1.1 (matches may not be helpful): outside evidence for the reviewer's point. Lexically similar past incidents misled two of three models (p. 7), and more incident content did not improve answers (p. 8). It supports measuring downstream usefulness, not only Hit@k. It also shows a manual coding scheme we can reuse, done by authors with no agreement score, which we should improve on.
  - R1.5 (compare with incident-level systems): this is an incident-level system to add to the related-work table. Inputs: title and description (plus discussions). Memory: 102,000 past incidents with root causes, mpnet + MMR or BM25, k=3 per query. Output: free-text root cause. Evaluation: BLEU / rougeL / METEOR / BERTScore plus author labelling. The RB (k=10) and ReAct S+Q designs are described well enough (p. 5-6) to re-implement as baselines, though prompts are not given.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The static study (RQ1, RQ2) uses no logs, metrics or traces as separate inputs. Logs and stack traces appear only when they are pasted inside the incident description, reached through the Incident Details Q&A tool (p. 4-5). No kernel tracing link.
- The paper's main argument fits the thesis: a root cause often cannot be decided from the report, and the agent must collect "additional diagnostic information such as incident related logs, metrics or databases" (p. 1). The SettingDrift example cannot be solved without a database query (p. 9-10). The same holds for performance incidents, where the evidence is in perf, eBPF or LTTng data and not in the ticket text.
- Their explanation of the discussion null is a useful design rule for a trace-analysis agent: past incidents record what a diagnostic step found, not how to run it (p. 8, p. 10). Memory is most useful when the agent can re-run the step. An agent with tracing tools could turn a past ticket's "we saw X in the logs" into a query it can execute.
- Practical agent lessons that carry over to tracing tools (p. 9-10): a specialised query language needs trial and error, so return error messages to the agent; put a planning step in the action space; a 20-step limit is used up by one or two real diagnostic steps; a second LLM over a DataFrame is a workable way to read large tabular tool output without filling the context.
- No performance-incident breakdown is given.

## To verify

- Venue, pages, DOI: the text shows only ACM placeholders ("Conference'17", "doi.org/XXXXXXX.XXXXXXX", p. 1). Search metadata says arXiv 2403.04123 with published venue unconfirmed. Check arXiv and the ACM Digital Library, then fill the APA line and BibTeX.
- Whether a published version exists with different page numbers or changed numbers.
- Rashi Bhave's email is not printed on page 1; affiliation Microsoft, Bengaluru is.
- All cell values of Tables 2, 3 and 4: recovered from interleaved text. They agree with the numbers quoted in the running text where those exist, but compare each cited cell with the PDF.
- The delta table for discussions is my own subtraction (Table 4 minus Table 2). The paper prints only some deltas in the text.
- ReAct BR rougeL change: text says "+0.1" (p. 8), tables give +0.35. Check the PDF.
- "66%" Insufficient Evidence for ReAct (p. 7) vs 39/63 = 62% from Table 3. "< 1%" hallucination in correct CoT predictions (p. 7) vs 1/38 in Table 3. Check the PDF cells.
- 100 predictions per model (p. 6) vs 97 in Table 3 and "28/97" (p. 7): why three are missing, and which set the sample came from.
- The text on p. 7 says "ReAct variants, ReAct BR and ReAct BR"; probably ReAct BR and ReAct S+Q. Check.
- Whether Table 1 lists the rows exactly as I separated them (Hallucination appears under both Correct and Incorrect).
- Figure 2 (ReAct trajectory, p. 4): content not recoverable from the text.
- Figures 1 and 3: text only partly readable; check exact wording before quoting.
- Whether the train / evaluation / test split is random or time-ordered (p. 5 does not say).
- Whether the scored reference root causes are the original or the gpt-3.5-turbo summarised versions (p. 5).
- Whether RQ2 used the dense or the BM25 retriever for RB and CoT, and whether ReAct S+Q ST was run with discussions (it is not in Table 4).
- "ReAct has the highest precision among the 3" (p. 7): precision is not defined; my 59% vs 44% answered-accuracy numbers are my own calculation.
- Exact wording of all quotes: spaces were restored by me.
- The "Azure Fundamental Team" name (p. 8, p. 9): confirm spelling in the PDF.
