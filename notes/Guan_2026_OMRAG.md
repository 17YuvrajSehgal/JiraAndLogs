# OM-RAG: resolved incident history as memory for LLM bug diagnosis

## Citation

- **APA:** Guan, B., Xu, H., & Rogers, J. ({year: to verify}). Leveraging resolved incident history for LLM-assisted software bug diagnosis. {venue, pages, DOI: to verify, see "To verify"}
- **In-text:** (Guan et al., {year to verify, likely 2026})
- **PDF:** `referenced-research-papers/Guan_2026_OMRAG.pdf`
- **Version:** Unknown. The extracted text has no venue header, no date, no DOI and no proceedings page numbers. It looks like an IEEE-style 6-page conference paper or its preprint. Page numbers in these notes are PDF pages 1-6 and may differ from the published version.
- **Cite key:** guan2026omrag

```bibtex
@misc{guan2026omrag,
  author  = {Guan, Boyuan and Xu, Hailu and Rogers, Jamie},
  title   = {Leveraging Resolved Incident History for {LLM}-Assisted Software Bug Diagnosis},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Authors and title are taken from page 1 of the text. Affiliations (p. 1): Guan is at the GIS Center, Florida International University (FIU). Xu is at California State University, Long Beach. Rogers is at FIU Libraries.

## Why it matters for our paper (2-4 lines)

This is the closest published design to ARISE: resolved tickets are stored as memory and retrieved to help an LLM diagnose a new problem. It already shows, on 1,172 real issues, that this memory lifts diagnosis scores a lot over no retrieval, and that structured symptom / cause / fix records beat raw chunks. We must cite it in related work and in the novelty argument (N.1), and we cannot present "resolved tickets as memory" or "structured incident records" as our idea. Its evaluation has clear gaps (no time order, text-only query, single run, weak human check) that our revision can fill.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + empirical ablation, with a deployment claim |
| Data source | Public GitHub issues of `IQSS/dataverse`, closed and labeled "Type: Bug" (p. 2) |
| Scope (country, system, domain) | One system: Dataverse (research data repository; Java/Payara, PostgreSQL, Solr, Shibboleth) (p. 3). Text-only bug reports. No logs, metrics or traces. |
| Period | Not stated for the issues. Dataverse history is "10+ years" (p. 3). The DIVA agent runs "since October 2025" (p. 1). |
| Sample size (N, unit) | 2,283 bug issues -> 1,642 with >= 2 substantive comments -> 1,641 extracted -> 1,172 benchmark issues (quality >= 3). Memory: 1,457 triples from about 1,396 issues (p. 2, p. 3) |
| Main method | LLM (gpt-4o-mini) turns each resolved issue into a symptom / root_cause / resolution triple. Symptom + root_cause are embedded (text-embedding-3-small). Top-3 by cosine go into the prompt of gpt-5.2 (p. 2-3) |
| Evaluation (metric, baseline) | LLM judge (claude-sonnet-4-6), 4 dimensions scored 0 / 0.5 / 1.0: Diagnosis Accuracy, Fix Correctness, Groundedness, Specificity. Baselines: no retrieval, chunk retrieval, documentation concept graph (p. 3-4) |
| Main finding (one line, with number) | Diagnosis Accuracy 0.931 with OM-RAG vs 0.238 with no retrieval, 0.325 with chunks, 0.526 with doc graph (Table III, p. 5) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: good diagnosis needs the right knowledge source (failure history, not documentation) and the right structure (structured records, not chunks).
- OM-RAG stores resolved issues as "symptom-root-cause-resolution triples" and retrieves the most similar one by "single-hop embedding".
- It powers an LLM administrator that "has operated a production Dataverse instance for over six months" (p. 1).
- Four-configuration ablation. LLM judge covers all 1,172 issues. Manual check covers a 123-issue subset.
- Headline: Diagnosis Accuracy 0.931, Fix Correctness 0.809. +186% over chunk retrieval, +77% over the documentation concept graph. Mean retrieval similarity 0.880 (p. 1).

### I. Introduction (p. 1-2)

- Motivation: RAG for operations fails because it retrieves "the wrong type of knowledge" (p. 1). Documentation says how the system should work. It does not say how it actually failed before.
- They name the failure mode "retrieved but wrong" (p. 1). Two causes: source mismatch (docs instead of failure history) and structure mismatch (chunking splits the symptom from the cause or the cause from the fix).
- Example: DOI minting fails silently after a config change. A docs-based agent gives a believable but wrong diagnosis (p. 1). This example is an illustration only. No data is shown for it.
- Framing through MAPE-K (Monitor, Analyze, Plan, Execute, Knowledge). They say the K part is usually filled with static models, not with records collected while the system runs (p. 1).
- DIVA (Dataverse Intelligent Virtual Assistant) is the authors' own LLM administrator for the FIU Dataverse instance, running "since October 2025" (p. 1).
- Four contributions (p. 1-2): (1) a two-dimension analysis (source x structure), (2) the OM-RAG architecture, (3) a "public benchmark" of 1,172 resolved issues "with verified ground truth", (4) production validation through DIVA.

### II. Background and Problem Framing (p. 2)

- A. Diagnosis is not only semantic matching. It needs the causal pattern. So it needs (1) failure history and (2) the symptom -> cause -> fix mapping kept together.
- B. Two dimensions. Source: theoretical (docs, specs) vs operational (resolved incidents). Structure: unstructured text vs structured records.
- C. Support from three areas: episodic vs semantic memory (Tulving), Case-Based Reasoning (Aamodt and Plaza), and MAPE-K.
- Important honest statement: OM-RAG "introduces not a new retrieval algorithm, but a new retrieval target" (p. 2). The retrieval itself is plain top-k cosine.

### III. The OM-RAG Architecture (p. 2-3)

- Phase 1, Data Collection (p. 2): GitHub REST API. All closed issues labeled "Type: Bug" in `IQSS/dataverse`: 2,283 reports. Each gets its comment thread, up to 100 comments. Keep issues with at least two "substantive" comments: 1,642 remain. "Substantive" is not defined.
- Phase 2, Knowledge Extraction (p. 2): gpt-4o-mini extracts four fields per issue:
  - `symptom`: what the reporter saw.
  - `root_cause`: the cause found in the resolution discussion.
  - `resolution`: the fix or config change.
  - `quality_score` in [1,5]: how clearly the issue defines all three fields.
  - Issues with quality < 3 are dropped. 1,641 of 1,642 extracted. 1,172 pass the filter and become the benchmark.
  - "The full KB contains 1,457 structured triples from ~1,396 unique issues (some issues produce multiple root-cause patterns)" (p. 2).
- Phase 3, Index Construction (p. 2-3): the index key is the `symptom` and `root_cause` fields joined into one string. The `resolution` is stored but is not part of the key. Embedding: OpenAI text-embedding-3-small, 1536 dimensions. Storage: SQLite. Retrieval: top-k cosine, k = 3.
  - They choose not to build a graph across incidents. Their argument: the lookup is "single-hop", the answer sits in one best-matching past record (p. 3).
  - They say adding a concept graph "reduces Diagnosis Accuracy by 43% relative to OM-RAG" (p. 3). This is (0.931 - 0.526) / 0.931, using Table III.
- Phase 4, Inference (p. 3):
  1. Embed the new issue's title + body.
  2. Retrieve the top-3 symptom-RC records.
  3. Prompt has: retrieved records as "historical precedents", the current issue description, and a structured diagnosis request.
  4. LLM (gpt-4o-mini or gpt-5.2) outputs root cause, fix recommendation, and confidence level.
  - The prompt tells the model to reason from the precedents ("the most similar past issue had this root cause; does this pattern apply here?") (p. 3).
  - The confidence output is never evaluated anywhere in the paper.

### IV. Evaluation Results (p. 3-6)

**A. Testbed and Deployment (p. 3).** Dataverse is built by Harvard IQSS. It has "10+ years" of history and "15,000+ GitHub issues". DIVA runs on the FIU instance. The KB comes from "the same issue tracker DIVA consults during live operations; each resolved incident is ingested back into the index" (p. 3). Note: the tracker is the upstream open-source project's GitHub, not FIU's own incident log.

**B. Benchmark Construction (p. 3).** Same funnel as Phase 1-2. The same LLM extractor also puts each issue in one of 13 domain buckets (api, authentication, database, deployment, doi-pid, email-notification, file-upload, harvesting, metadata, permissions, publishing, search-solr, ui-rendering). 13 issues got unrecognized labels (p. 3).
- Leakage control: "each benchmark issue's own extracted record is excluded from the index" (p. 3). This is leave-one-out.
- Ground truth: the extracted triples. The authors say they are "derived from developer-authored resolution discussions (commit references, maintainer confirmations, and accepted fix descriptions)" and are "actual human-verified resolutions, not synthesized content" (p. 3). The content was written by humans, but the triple itself is written by gpt-4o-mini. No human check of the triples is reported.

**C. System Configurations (p. 3-4, Tables I and II).** Four arms, all using gpt-5.2 for inference:
- C-zero: no knowledge base, no retrieval. So yes, one arm has no retrieval.
- C-chunk: unstructured chunks from resolved issues, 1,147 chunks, FAISS.
- C-doc-kg: a concept graph built from official Dataverse documentation, with resolved issues mapped to the doc concepts. Retrieval goes Query -> RC through the graph.
- OM-RAG: 1,457 triples, embedding top-k.
- Claimed logic: C-chunk vs OM-RAG "cleanly isolates structure". C-doc-kg vs OM-RAG "primarily targets knowledge source", but the authors admit the graph traversal also differs (p. 4).
- Footnote 2: "Results are specific to gpt-5.2 and claude-sonnet-4-6; performance may vary with different model versions" (p. 4).

**D. Evaluation Metrics (p. 4).** Adapted from RAGAS. Each dimension is scored in {0, 0.5, 1.0}:
- DA (Diagnosis Accuracy): does the response identify the root cause in the ground truth?
- FC (Fix Correctness): do the proposed steps "substantially overlap" with the ground-truth fix?
- G (Groundedness): are key claims traceable to the provided context?
- S (Specificity): does the response name concrete things (files, classes, config keys, commands)?
- Total = DA + FC + G + S, range 0 to 4.
- Judge: claude-sonnet-4-6, "treated as an approximate oracle".
- Two metrics with no LLM judge:
  - `flat_rc_score`: cosine similarity between the query embedding and the retrieved RC record embedding.
  - `gt_keyword_hit_rate`: fraction of ground-truth keywords that appear in the generated answer. How keywords are picked is not said.

**E. Knowledge Ablation (p. 4-5, Table III).** All 4 arms on all 1,172 issues. 4,688 judge calls (4 x 1,172, so one judge call per answer, one run). 95% bootstrap CIs with 10,000 resamples. See the table section below for the numbers and what they mean.
- Authors' reading: C-chunk shows the "structure mismatch" (highest-but-one Groundedness 0.865, low DA 0.325: the model follows the chunks but the chunks do not hold the cause). C-doc-kg shows the "source mismatch" (DA 0.526, Groundedness 0.684) (p. 4).
- C-zero has Specificity 0.453 and Groundedness 0.429. The authors say this is knowledge from pre-training: the model names believable files and classes but not the real fault (p. 4).

**F. Judge Reliability (p. 4-5).**
- Positional bias: 23 issues. Each "response pair" shown in normal and reversed order. Same winner in 87% (20/23) (p. 4).
- Cross-judge: the same 23 issues scored by claude-sonnet-4-6 and gpt-5.2. Spearman r = 0.943 (p < 0.001) "on per-config total scores". gpt-5.2 "confirmed OM-RAG as winner or co-winner in all cases" (p. 4).
- Verbosity: no experiment. They only argue the 4-dimension rubric reduces it (p. 4-5).
- Effect size: they say the DA gap between OM-RAG and C-chunk, "≈0.60", is bigger than judge variation in prior work, so the ranking cannot flip (p. 5).
- Human verification: 123 issues "manually reviewed, checking each judge decision against the ground-truth root cause. All decisions were confirmed as reasonable" (p. 5). In 8 of 123 (6.5%) OM-RAG was not the winner: 4 where C-doc-kg matched a technical detail better, 2 trivial tasks (version bumps) where zero-shot was enough, 2 where no arm found the cause (p. 5).

**G. Retrieval Quality at Scale (p. 5, Fig. 2).**
- Mean `flat_rc_score` = 0.880 (stdev 0.106). 55% of issues >= 0.90, 86% >= 0.80 (p. 5).
- `gt_keyword_hit_rate` mean = 0.722 (Fig. 2 caption, p. 5). By domain it goes from 0.682 (file-upload) to 0.744 (metadata) (p. 5).
- They call the 0.062 difference a "variance". It is a range (max minus min).

**H. Cost Analysis (p. 5).** Full 1,172-issue OM-RAG run cost $65.22 in API calls, mean $0.056 per issue, mostly gpt-5.2 inference and Sonnet judging. Embedding 1,457 records cost about $0.80. No latency, no token counts, no cost for the other three arms, no cost for the gpt-4o-mini extraction step.

**I. Limitations (p. 5-6).** Three stated: (1) one system only (Dataverse), (2) main scoring is an LLM judge, not blind expert annotation at full scale, (3) domain labels come from the same LLM extractor. Future work: extend to more open-source systems (p. 5-6).

### V. Related Work (p. 6)

- Graph RAG (GraphRAG, HippoRAG, LightRAG, RAPTOR). They cite GraphRAG-Bench for the point that graphs help little when the answer is in a single record.
- AIOps systems that retrieve past incidents: eARCO [17], Zhang et al. in-context GPT-4 RCA [18], Chen et al. EuroSys 2024 (RCACopilot) [19], Wang et al. EuroMLSys 2025 [20]. Their criticism: these "rely on proprietary datasets and unstructured retrieval, limiting reproducibility and cross-system comparison" (p. 6). They do not compare against any of them in experiments.
- SWE-bench is about patches, not diagnosis. Prometheus uses code graphs but no failure history.
- Self-adaptive systems: Li et al. survey [5], MAPER [24].

### VI. Conclusion (p. 6)

Restates: "operational history outperforms documentation and structured cases outperform unstructured chunks" over 1,172 issues, and DIVA has run for "over six months" (p. 6). No new information.

### Appendices

None. The paper ends with the references on page 6.

## Tables and figures explained

**Table I (p. 3), evaluated configurations.** C-zero: no source, no retrieval. C-chunk: issues, 1,147 chunks, FAISS. C-doc-kg: doc-anchored graph, Query -> RC. OM-RAG: issues, 1,457 triples, embedding top-k. What it means: the arms differ in several things at once (number of items, retrieval engine, text content), not in one factor only.

**Table II (p. 4), knowledge type per arm.** C-zero = parametric / semantic memory / no structure. C-chunk = issues / operational / episodic / chunks. C-doc-kg = doc-anchored / theoretical / semantic / graph. OM-RAG = issues / operational / episodic / triples. This is a 2x2 design with one missing cell: there is no "documentation + flat structured records" arm and no "issues + graph" arm. So source and structure are not fully separated.

**Table III (p. 5), main result. n = 1,172. Mean ± half-width of 95% bootstrap CI.**

| Config | DA | FC | G | S | Total |
| --- | --- | --- | --- | --- | --- |
| C-zero | 0.238 ± .017 | 0.184 ± .015 | 0.429 ± .011 | 0.453 ± .009 | 1.303 ± .038 |
| C-chunk | 0.325 ± .022 | 0.187 ± .016 | 0.865 ± .013 | 0.365 ± .013 | 1.742 ± .048 |
| C-doc-kg | 0.526 ± .024 | 0.373 ± .018 | 0.684 ± .014 | 0.501 ± .005 | 2.084 ± .051 |
| OM-RAG | 0.931 ± .012 | 0.809 ± .015 | 0.965 ± .007 | 0.562 ± .010 | 3.266 ± .033 |

What the numbers mean:
- DA and FC are means of 0 / 0.5 / 1 scores. 0.931 is not "93% of bugs fully diagnosed". It could be, for example, 86% full credit plus 14% half credit. The share of full-credit answers is not reported.
- Memory vs no memory: DA goes from 0.238 to 0.931 (+0.693 absolute, the "+291%" on p. 4). FC goes from 0.184 to 0.809 (+0.625). This is a very large effect.
- Raw chunks of the same issues give almost nothing: DA +0.087 over no retrieval, and FC 0.187 vs 0.184, which is no gain at all. So in this paper, "retrieve past tickets as raw text" does not help fix quality. Only the distilled triple does.
- Specificity drops with chunks (0.365) below no retrieval (0.453). Retrieved raw text made answers less concrete. This is the one place where retrieval hurts, and the authors do not discuss it.
- Specificity is near 0.5 for every arm (0.365 to 0.562). The ± .005 for C-doc-kg means almost every answer got exactly 0.5. This dimension hardly separates the systems.
- Groundedness for C-zero (0.429) is hard to interpret. There is no provided context, so "traceable to the provided context" has no clear meaning for that arm.
- The relative gains check out: 0.931 / 0.325 = +186%, 0.931 / 0.526 = +77%, 0.809 / 0.187 = +332%.
- Two statements in the text do not match the table:
  - "no interval pair overlaps, confirming that all pairwise differences are statistically significant (p<0.001)" (p. 4). False for FC: C-zero 0.184 ± .015 and C-chunk 0.187 ± .016 overlap almost fully.
  - "The ordering C-zero < C-chunk < C-doc-kg < OM-RAG holds consistently across all four dimensions" (p. 4). False for G (C-chunk 0.865 > C-doc-kg 0.684) and for S (C-chunk 0.365 < C-zero 0.453).
- The same sentence says the ordering holds in "all 13 domain categories". No per-domain table of DA is shown.

**Fig. 1 (p. 3), pipeline.** Four phases. The figure itself is not in the extracted text, only the caption. The caption says Phase 3 "embeds symptoms", while the text says symptom + root_cause are embedded together (p. 2). Small inconsistency.

**Fig. 2 (p. 5), retrieval quality, n = 1,172.** Left: `flat_rc_score` histogram, 55% of issues >= 0.90. Center: keyword hit rate histogram, mean 0.722. Right: mean `flat_rc_score` per domain, 13 categories plus "other (n=11)". The plots are not recoverable from the text. What it means: both metrics are shown for OM-RAG only. There is no value for C-chunk or C-doc-kg. So the figure cannot support the abstract's claim that model-free metrics "independently corroborate the ranking" (p. 1). It only shows that OM-RAG retrieves records that look close to the query.

## Key findings to cite (with page numbers)

- Resolved-issue memory as structured triples lifts Diagnosis Accuracy from 0.238 (no retrieval) to 0.931, and Fix Correctness from 0.184 to 0.809, on 1,172 Dataverse bug issues (Table III, p. 5).
- Chunk retrieval over the same issues reaches only DA 0.325 and FC 0.187, about the same FC as no retrieval (0.184) (Table III, p. 5).
- A documentation-anchored concept graph reaches DA 0.526, 43% below OM-RAG (p. 3, p. 5).
- Benchmark funnel: 2,283 bug issues -> 1,642 -> 1,641 -> 1,172 after LLM quality filter; memory has 1,457 triples from about 1,396 issues (p. 2).
- Judge checks on 23 issues: 87% (20/23) winner agreement under order swap; Spearman 0.943 between claude-sonnet-4-6 and gpt-5.2 on per-config totals (p. 4).
- Manual review of 123 issues: all judge decisions "confirmed as reasonable"; 8 (6.5%) had a non-OM-RAG winner (p. 5).
- Cost: $65.22 for the 1,172-issue run, $0.056 per issue; about $0.80 to embed the KB (p. 5).
- Mean cosine similarity between query and retrieved record 0.880; keyword hit rate mean 0.722 (p. 5).

## Quotable sentences

> "OM-RAG therefore introduces not a new retrieval algorithm, but a new retrieval target—operational memory encoded as structured diagnostic cases." (p. 2)

> "The missing ingredient is not more documentation. It is episodic operational memory" (p. 1) [spacing repaired from the extracted text]

> "At inference time, each benchmark issue's own extracted record is excluded from the index to prevent data leakage." (p. 3) [spacing repaired from the extracted text]

> "While effective, they rely on proprietary datasets and unstructured retrieval, limiting reproducibility and cross-system comparison." (p. 6)

> "primary scoring relies on an LLM judge rather than blind domain-expert annotation at full benchmark scale." (p. 5)

## Methodology weaknesses and things glossed over

- **No time order in memory.** The split is leave-one-out. The memory for a query issue contains issues that were opened and resolved after it. Later issues can describe the same bug, its regression, or its fix. A real on-call system only has the past. The paper never mentions this. This inflates scores by an unknown amount.
- **Duplicates and linked issues are not handled.** Only the issue's own record is removed. GitHub duplicates, follow-up issues and issues fixed by the same commit stay in the index. If a near-copy of the bug is in memory, the task becomes copying the stored root cause.
- **The 0.931 looks too easy, and the paper does not explain why.** It means almost every bug has a precedent with the same cause among the other issues. For a bug tracker, where each bug is normally fixed once, this is surprising. The mean query-to-record cosine of 0.880 with 55% >= 0.90 (p. 5) is also very high for a title + body compared with another issue's short symptom-cause string. I am not sure what causes this. Possible reasons are near-duplicate issues, a lenient judge (0.5 for partial matches), or a leak. The paper gives no analysis that would rule these out.
- **Ground truth and memory are written by the same extractor.** The retrieved records and the ground-truth triple both come from gpt-4o-mini in the same format and wording. The judge compares the answer to a triple in the same style as the retrieved precedents. This favors OM-RAG over the other arms.
- **"Verified ground truth" is not shown.** No human checked the extracted triples. The 123-issue review checks judge decisions, not the triples.
- **Multi-triple issues.** 1,457 triples come from about 1,396 issues. It is not said whether all triples of the query issue are removed or only one. Also unexplained: the KB has about 1,396 issues but only 1,172 pass the quality filter, although the text says low-quality issues "are excluded" (p. 2). So about 224 issues below the benchmark filter seem to be in the KB.
- **Quality filter removes the hard cases.** 469 of 1,641 extracted issues (29%) are dropped because the LLM found the symptom, cause or fix unclear. The benchmark only has issues with a clean answer. Real incident streams have many unclear ones.
- **C-chunk is not a clean structure ablation.** Chunk size, which text is chunked (with or without comments), the embedding model, and k are not given. 1,147 chunks is fewer than the 1,457 triples and fewer than the number of issues, so chunks and triples do not cover the same content. Whether the query issue's own chunk is removed is not stated. The triple also contains an LLM-written summary of the fix, so OM-RAG gets extra LLM processing that C-chunk does not.
- **C-doc-kg mixes two changes.** Source (docs) and structure (graph) change together. The authors admit it (p. 4). The 2x2 design has two empty cells.
- **Statements that contradict Table III.** "No interval pair overlaps" and "ordering holds across all four dimensions" are both wrong (see the table section).
- **Model-free corroboration is overstated.** `flat_rc_score` and keyword hit rate are reported only for OM-RAG. `flat_rc_score` measures how close the retrieved record is to the query, not whether the cause is right.
- **Judge validation is small and partly off-target.** 23 issues is 2% of the benchmark. The order-swap test uses response pairs, but the main scoring is one absolute score per answer (4,688 calls). Spearman on per-config totals does not tell agreement on DA or FC per item. No kappa, no per-dimension agreement.
- **Human check is weak.** Who reviewed, how many reviewers, whether they were blind to the arm, and how the 123 were sampled are not stated. "Confirmed as reasonable" is not an agreement number. There is no inter-rater agreement.
- **Single run.** One answer and one judge call per issue per arm. No repeated runs, no temperature or seed, no report of LLM non-determinism.
- **Small inconsistencies.** DA gap to C-chunk is given as "≈0.60" in F and "+0.500" in G (p. 5); Table III gives 0.606. Residual issues are 13 in the text (p. 3) and "other (n=11)" in Fig. 2 (p. 5). A range of 0.062 is called a "variance" (p. 5).
- **No retrieval metrics.** No Hit@k, recall@k or MRR. There is no label for "the right precedent", so retrieval is never scored directly.
- **Production claim has no data.** DIVA "over six months" in production, but no count of incidents, no accuracy, no operator feedback, no failure cases.
- **Bug reports are called incidents.** The data is developer bug tickets for an open-source project. There is no telemetry, no alert, no on-call setting. The query is a human-written title and body.
- **"Public benchmark" has no link in the text.** Only the DIVA URL is given (p. 1). Prompts for extraction, inference and judging are not shown.
- **No comparison with incident-level systems.** RCACopilot, eARCO and the GPT-4 in-context RCA work are cited but not run.

## Open questions the paper leaves

- Does the gain survive a time-ordered memory (only issues closed before the query was opened)? We can test this. Our tickets have timestamps.
- How much of the gain comes from near-duplicate or linked issues? We could report results with and without duplicate links removed.
- When does retrieved memory hurt? The paper has one hint (Specificity drops with chunks) and 2 of 123 cases where no retrieval was enough, but no analysis by retrieval similarity or by "no true precedent exists". This is our framing (a).
- What happens for novel failures with no precedent in memory? The paper has no such split. Our novel-recall work speaks to this.
- Does it work when the query is telemetry (logs, metrics, traces) and not a human-written bug report? Our Online Boutique and OTel Demo data can answer this.
- Is the triple structure itself the cause of the gain, or the extra LLM summarization? A fair test needs chunks and triples built from the same text with the same k and embedding.
- Does the result hold on a second system? The authors name this as future work (p. 5-6).
- How stable are the scores over repeated runs and across judges at the item level? Not measured.
- Does the model's confidence output mean anything? It is produced but never checked.

## How we can use it

- **Related-work sentence (draft):** Guan et al. (year to verify) index resolved GitHub bug issues as symptom, root-cause and resolution triples and show that retrieving them raises LLM-judged diagnosis accuracy from 0.238 without retrieval to 0.931 on 1,172 Dataverse issues. Their memory is not time-ordered, the query is a human-written bug report and not telemetry, and they do not study when retrieved memory fails.
- **What it shows that we cannot claim as new (N.1):**
  - Using resolved tickets as memory for LLM diagnosis.
  - Storing each ticket as a structured symptom / cause / fix record and showing it beats raw chunks.
  - A no-retrieval arm vs retrieval arms to show downstream value of memory.
  - An LLM judge with a second judge, an order-swap test and a manual subset.
  - A per-issue cost figure.
- **What is still open for us to claim:** time-ordered memory; telemetry as the query; conditions where memory hurts or no precedent exists; hard negatives; item-level judge agreement with humans; repeated runs; more than one system; direct retrieval metrics.
- **Method to borrow:** the four-arm design with a no-retrieval arm; the 0 / 0.5 / 1 rubric split into diagnosis and fix; bootstrap CIs with 10,000 resamples; reporting a judge-free metric next to the judge. We should fix their gaps: report per-item agreement (kappa), say who the human raters are, and run the order-swap test on the same protocol as the main scoring.
- **Compare with our results:** not directly comparable. Their task is text bug diagnosis with leave-one-out memory. Their scores are LLM-judge means, ours are Hit@k and RCA accuracy against fault-injection ground truth. We can compare the shape of the result: the size of the gain from memory over no memory, and whether raw-text retrieval helps.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: it is the nearest prior work, so we must position against it. It supports dropping "tickets as memory" as the main contribution and moving to framing (a), "when memory helps and when it hurts".
  - R1.1: it is evidence that retrieved incidents can be useful downstream, but only on a filtered text benchmark with a judge. It does not give human usefulness judgments.
  - R1.5: gives the list of incident-level systems to compare or cite (RCACopilot, eARCO, GPT-4 in-context RCA) and shows that even the closest paper did not run them.
  - R3.9: a concrete LLM-judge protocol to cite, and a list of mistakes to avoid (23-issue validation, no kappa, unblinded manual check, claims that contradict the table).
  - Also relevant: R3.1 / R3.12 (they have a single run, we should not), R2.7 (their cost is an API bill only, no tokens or latency).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper uses no logs, metrics, traces or kernel data. The query is a bug report written by a person. One loose idea carries over: a store of past diagnosed cases (symptom, cause, fix) could also hold past performance problems found with tracing, and the paper's result that raw text retrieval gave no fix gain while distilled records did is a hint for how to store such cases. That would need its own test.

## To verify

- Venue, year, pages and DOI. The extracted text has none of them. The search hint says IEEE SMC 2026, DOI 10.1109/smc63593.2026.11789199, arXiv 2607.21911. None of this is confirmed by the paper text. The year 2026 is only supported indirectly (DIVA "since October 2025" plus "over six months", and 2026 items in the reference list, p. 1 and p. 6).
- Whether the file is the published version or a preprint. Page numbers here are PDF pages 1-6.
- Whether the benchmark is really public and where. No dataset or code URL appears in the text.
- Fig. 1 and Fig. 2 contents. Only captions were extracted. The Fig. 1 caption reads "quality-filters to records" with a number missing (probably dropped in extraction). The per-domain bar values in Fig. 2 could not be read.
- Table II was garbled in extraction. The four rows (KB Source, Type, Memory, Structure) were rebuilt from the loose lines on p. 4. Check against the PDF.
- Table I column alignment for C-doc-kg ("Doc-anchored / Graph / Query->RC") was rebuilt from run-together text. Check against the PDF.
- The quotes marked "[spacing repaired]" had missing spaces in the extracted text. Check exact wording before quoting.
- Whether the two contradictions with Table III (overlapping FC intervals, ordering on G and S) are also in the PDF or come from extraction. The table values read cleanly, so they are probably in the paper.
