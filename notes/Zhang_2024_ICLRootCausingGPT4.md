# In-context learning with GPT-4 for root causing cloud incidents (Zhang et al.)

## Citation

- **APA:** Zhang, X., Ghosh, S., Bansal, C., Wang, R., Ma, M., Kang, Y., & Rajmohan, S. ({year: to verify}). Automated Root Causing of Cloud Incidents using In-Context Learning with GPT-4. {venue, pages, DOI: to verify}
- **In-text:** (Zhang et al., {year to verify; search metadata says 2024})
- **PDF:** `referenced-research-papers/Zhang_2024_ICLRootCausingGPT4.pdf`
- **Version:** Preprint (arXiv version, 13 pages). The file read here prints no venue, no year, no DOI and no arXiv id. Page numbers below are the arXiv pages and may differ from the published version.
- **Cite key:** zhang2024iclrootcausing <!-- citation tooling comes later; keep the key stable -->

```bibtex
@misc{zhang2024iclrootcausing,
  author  = {Zhang, Xuchao and Ghosh, Supriyo and Bansal, Chetan and Wang, Rujia and Ma, Minghua and Kang, Yu and Rajmohan, Saravan},
  title   = {Automated Root Causing of Cloud Incidents using In-Context Learning with GPT-4},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Fields left empty on purpose. Search metadata (NOT confirmed by the text I read) says: FSE 2024 (track unconfirmed), DOI 10.1145/3663529.3663846, arXiv 2401.13810. See "To verify".

Authors and title are confirmed from page 1. All seven authors list Microsoft as affiliation (p. 1). The paper calls the company "Company X" (p. 1, p. 2), but a prompt mentions the "IcM portal" (p. 5, Figure 4).

## Why it matters for our paper (2–4 lines)

This is the closest "incident-level" prior system to ARISE: it retrieves past resolved incidents and puts them in the LLM prompt to generate a root cause. It has a with-vs-without-retrieval ablation and a relevant-vs-random ablation, but only on private data, only with text overlap metrics plus a 28-incident human study, and with no telemetry and no fault ground truth. It never tests when retrieval hurts. That gap is where our candidate contribution sits. We use it in related work, in the motivation, and as the design we extend in the method section.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study of a simple method (retrieval + few-shot prompting) |
| Data source | Private. Production incidents from "Company X" incident database. Not released (p. 2; footnote 2, p. 4) |
| Scope (country, system, domain) | Cloud services of one large provider; "over a thousand services" (p. 2); severity 0 to 4 (p. 4) |
| Period | Incidents created January 1, 2021 to September 30, 2022 (p. 3, p. 4) |
| Sample size (N, unit) | 101,308 incidents: 98,308 retrieval set, 2,000 validation, 1,000 test (p. 4, p. 6). Human study: 28 incidents, 18 incident owners, 11 services (p. 10) |
| Main method | Summarise each past incident with GPT-3.5-turbo, embed title + summary with all-mpnet-base-v2, FAISS L2 search, put top-k (20) past incidents as few-shot examples (title, summary, root cause) in the prompt of a non-fine-tuned GPT model (p. 3 to p. 6) |
| Evaluation (metric, baseline) | Text similarity to the root cause written by the engineer: ROUGE-L, ROUGE-1, METEOR, GLEU, BERTScore, NUBIA (p. 6). Human 1 to 5 scores for correctness and readability from incident owners (p. 10). Baselines: fine-tuned CodeGen, OPT, Bloom, GPT-3; zero-shot GPT models; chunked RAG (p. 6) |
| Main finding (one line, with number) | GPT-4 with 20 retrieved incidents beats zero-shot GPT-4 by 49.69% (mean of per-metric relative gains) and fine-tuned GPT-3 by 24.77% (p. 7); but mean human correctness is only 2.47 out of 5 (p. 9, Table 5) |

## Section-by-section notes

Note on the source: I read a text extraction of the PDF. Many words are glued together and all figures are missing. Tables 1 to 5 came out interleaved but I could separate the rows; I checked several of them by recomputing the paper's own percentages (see "Tables and figures explained").

### Abstract (p. 1)

- Problem: fine-tuning a very large model like GPT-4 on incident data is costly and needs to be repeated when new data arrives.
- Proposal: in-context learning (put examples in the prompt) so no fine-tuning is needed.
- Scale claim: "over 100,000 production incidents from Company X" (p. 1).
- Headline numbers: beats fine-tuned GPT-3 "by an average of 24.8% across all metrics", and gives a "49.7% improvement over the zero-shot model" (p. 1).
- Human evaluation with incident owners: "43.5% improvement in correctness and an 8.7% enhancement in readability" over the fine-tuned model (p. 1).
- What it means: the comparison in the abstract is always against fine-tuned GPT-3 or zero-shot. It is not a claim that the generated root causes are correct in absolute terms.

### 1. Introduction (p. 1 to p. 2)

- Three stated problems with fine-tuned LLMs for RCA (p. 1): (1) they hallucinate because they cannot recall training details exactly; (2) fine-tuning is expensive or not possible for GPT-4; (3) staleness, meaning new knowledge makes old knowledge wrong and the model must be re-tuned.
- Idea: "directly include relevant historical incidents as in-context examples" (p. 1).
- Six research questions (p. 1 to p. 2): RQ1 vanilla LLM vs fine-tuned; RQ2 traditional chunked retrieval augmentation; RQ3 how in-context examples help; RQ4 number of examples; RQ5 relevance of examples (relevant vs random); RQ6 order of examples.
- Dataset: "101,308 incidents across over a thousand services" (p. 2).
- Contributions (p. 2): (i) GPT-4 for RCA without fine-tuning; (ii) large study, "outperforms the fine-tuned GPT-3 model by an average of 24.7%" (p. 2; the abstract says 24.8% and Section 4.2 says 24.77%, a small inconsistency); (iii) human study with incident owners.
- Takeaway they state: in-context examples act both as task examples and as a way to bring in domain knowledge (p. 2).
- Reproducibility: code "publicly available at http://to_be_released" (p. 2). This is a placeholder, not a real link. Data cannot be released; they promise a guide to build a similar dataset and "some sample data" (p. 2).

### 2. Background (p. 2 to p. 3)

**2.1 Incident Root Cause Analysis (p. 2).** Incident life cycle has four stages: detection, triaging, diagnosis, mitigation. Figure 1 shows one sample incident with a title, a summary and a one-sentence reference root cause ("Service-A sync job was not able to handle dependent service unavailability.", p. 2). This shows what the "ground truth" is: a short free-text sentence written by an engineer.

**2.2 The Promise of LLMs (p. 2).** General background. GPT-4 has a 32,000 token limit vs 4,096 for GPT-3.5 (p. 2).

**2.3 Research Questions (p. 2 to p. 3).** Repeats the six RQs with the design of each test.
- RQ2 design: for the "traditional" retrieval baseline, they cut incident details (title, summary, root cause) into chunks and ignore the field structure, so content is the same but the format is not an example (p. 3). So RQ2 tests format, not retrieval itself.
- RQ5 design: "In-context examples typically serve two main functions": as task demonstrations and as domain knowledge (p. 3). They compare the most relevant examples with randomly selected ones.
- RQ6 design: three orders: most relevant first, most relevant last (closest to the new incident), random order of the top-k (p. 3).

### 3. Methodology (p. 3 to p. 6)

**3.1 Overall Architecture (p. 3 to p. 4).** Figure 2 (not recoverable from text). Pipeline: collect incidents, clean, summarise with GPT-3.5-turbo, embed, build FAISS index, retrieve for a new incident, build prompt, generate with GPT-4.

**3.2.1 Data Collection (p. 4).**
- 101,308 incidents created between January 1, 2021 and September 30, 2022, with non-empty summary and root cause fields (p. 4).
- Only "Resolved" or "Mitigated" incidents, severity 0 to 4, 0 is most severe (p. 4).
- The text says they "applied filters to include only incidents whose titles contained specific keywords like 'ignore,' 'test,' or 'dummy'" (p. 4). This is almost surely a typo for "exclude". The paper does not correct it.
- Split is by creation date: sorted by creation date, "first 98,308 incidents for the retrieval set, 2,000 for the validation set, and 1,000 for the testing set" (p. 4). So the test set is the newest 1,000 incidents. This is a time-ordered split, which is good practice.
- The fine-tuned baselines are trained on only "the most recent 20,000 incidents" of the retrieval set (p. 4, p. 6).

**3.2.2 Data Cleaning (p. 4).**
- They remove long stack traces with a regular expression that matches lines with a function call. Some stack traces "exceed 10,000 tokens" (p. 4).
- They remove Base64 images with BeautifulSoup (p. 4).
- Meaning for us: all machine evidence (stack traces, screenshots of dashboards) is thrown away. The model sees only human-written text.

**3.3.1 Incident Summarization (p. 4 to p. 5).**
- Reason: raw incidents are too long; if a summary is over 8K tokens "not even a single example can fit into the prompt" (p. 4). Long text also hurts the retriever (p. 4 to p. 5).
- GPT-3.5-turbo summarises both the incident summary and the root cause (Figure 4, p. 5). The summary prompt asks for symptoms, references to external services or tools, distinguishing features like error codes, and context like service name and region, in "at most 5-6 sentences" (p. 5).
- Example: an 864-token summary becomes 89 tokens (Figure 3, p. 5).
- No evaluation of summary quality is given. If the summariser drops or invents the key fact, the retrieval corpus is wrong and nobody checks.

**3.3.2 Retrieval Index Building (p. 5).**
- Encoder: Sentence Transformer "all-mpnet-bse-v2" (sic, p. 5; footnote 6 gives all-mpnet-base-v2), 768-dimensional vectors (p. 5).
- Input to the encoder: title + summarised summary, for both corpus and query (p. 5).
- FAISS with L2 distance. They say FAISS uses "a compressed representation of the vectors", which "may lead to a slightly less precise search" (p. 5). The index type is not named.
- Only dense retrieval. No BM25, no hybrid, no re-ranker, no service or time filter.

**3.3.3 In-Context Examples Retrieval (p. 5).** Top-k past incidents by embedding distance. Each example is title + summarised summary + summarised root cause.

**3.4 Root Cause Generation (p. 5 to p. 6).**
- Prompt (Figure 5, p. 6): "I want you to act as a software engineer to figure out the root cause of incidents. I will provide some examples to start with." Then the examples, then the new incident title and summary, then "Root Cause:".
- The new incident uses its ORIGINAL summary (not summarised) "allowing for the inclusion of more details" (p. 6).
- Temperature 0, completion length 200 (p. 6).

### 4. Experiment (p. 6 to p. 10)

**4.1.1 Datasets and Labels (p. 6).** Same split as above. Label = "the extracted root cause from each incident data sample" (p. 6). It is not said whether the reference is the original root cause text or the GPT-3.5 summarised one.

**4.1.2 Evaluation Metrics (p. 6).** Four lexical metrics (ROUGE-L, ROUGE-1, METEOR, GLEU) and two semantic metrics (BERTScore, NUBIA). All compare the generated text with the engineer's root cause text. No LLM judge. No fault-label ground truth.

**4.1.3 Baseline Methods (p. 6 to p. 7).**
- Fine-tuned OPT, CodeGen, Bloom, and GPT-3. Fine-tuning GPT-3 needed "16 V100-32GB GPUs" and inference needed "4 V100-32GB GPUs" (p. 6).
- Four GPT models used zero-shot and with in-context learning (ICL): GPT-35-turbo, Text-davinci-003, GPT-4, GPT-4-32K (p. 6).
- Chunked retrieval augmentation baseline (p. 6).
- Small models were fine-tuned on description + root cause; GPT-3 only on the root cause part "due to its fine-tuning pipeline limitations" (p. 7). So the fine-tuned baselines were not trained the same way.

**4.2.1 RQ1: vanilla LLM with ICL vs fine-tuned (p. 7; Table 1 on p. 8).**
- 20 examples were used because it was best on the development set (p. 7).
- GPT-4 with ICL beats CodeGen, OPT, Bloom by 63.85%, 18.15%, 18.21% and fine-tuned GPT-3 by 24.77%, averaged over six metrics (p. 7). Against fine-tuned GPT-3: +38.22% in ROUGE-L, +7.50% in NUBIA (p. 7).
- Negative result: "The performance of GPT-35-turbo still falls short of the fine-tuned model" (p. 7). Retrieval alone is not enough; the model must be strong.
- GPT-4-32K is about the same as GPT-4 because 20 examples do not fill 8K tokens (p. 7).
- OPT and Bloom "slightly surpassed GPT-3, with improvements of 5.39% and 5.44%" (p. 7). The authors attribute this to the different training method.
- Significance: only ROUGE-L is tested. p-value GPT-4 ICL vs fine-tuned GPT-3 is 1.64e-11 (p. 7). The test used is not named.

**4.2.2 RQ2: chunked retrieval vs in-context examples (p. 7; Table 2 on p. 8).**
- Chunks of 128 tokens from title + summary + root cause, same encoder; top-k chunks with k from 10 to 40 (p. 7).
- With 30 shots, ICL is about 22.37% better on average across six metrics (p. 7). Only four metrics are shown in Table 2 (footnote 9, p. 7).
- Chunked performance rises until 30 chunks and drops after (p. 7).
- Meaning: keeping each past incident whole, as symptom-to-root-cause pair, matters. Cutting it into chunks breaks the link between symptom and cause.

**4.2.3 RQ3: with vs without in-context examples (p. 7; Table 3 on p. 9).** This is the with-vs-without-retrieval ablation.
- Gains from 20 retrieved examples over zero-shot: 49.69% (GPT-4), 51.31% (GPT-4-32K), 25.53% (GPT-35-turbo), 35.56% (Text-Davinci-003) (p. 7).
- Zero-shot GPT-4 is about 18.89% below fine-tuned GPT-3; with 20 examples it is 24.77% above (p. 7).
- Semantic metrics move much less than lexical ones (p. 7).

**4.2.4 RQ4: number of examples (p. 7 to p. 8; Figure 6 on p. 8; Table 4 on p. 9).**
- Tested 0 to 40 shots with GPT-4. Best at 20 (p. 7).
- 0 to 10 shots: +46.12% on average. 5 to 10 shots: +2.12%. 10 to 20 shots: +0.18% (p. 7). So almost all the gain comes from the first 5 examples.
- "Beyond 20 shots, we noticed some performance degradation, likely due to the inclusion of more irrelevant examples" (p. 7). The cause is a guess; it is not tested.
- Full-prompt test: fill the prompt up to the token limit. All models get worse. GPT-4-32K had about 160 examples on average and lost about 10.2% (p. 7).
- For the two GPT-3.5 models the full prompt holds about 17.0 examples on average, fewer than 20 (p. 8).

**4.2.5 RQ5: relevant vs random examples (p. 8; Figure 7 on p. 10).**
- 20 most relevant vs 20 random incidents. Relevant gives about 41.2% better performance (p. 8).
- By metric: ROUGE-L +64.93%, BERTScore 1.9%, NUBIA about 17.6% (p. 8).
- Random examples vs zero-shot: only +5.9%, vs +49.7% for relevant ones (p. 8).
- Their conclusion: "the relevance of the in-context example contributes more than its functionality as a task exemplar in the RCA task" (p. 8).
- They admit that the big lexical gains are partly an artefact: lexical metrics have low base values which "can amplify the percentage change", and they favour incidents "that share more similar expressions" (p. 8).

**4.2.6 RQ6: order of examples (p. 8 to p. 9; Figure 8 on p. 10).**
- Descending, ascending, random order with 20 examples. "the order had minimal impact" (p. 9). Average spread 0.12 across six metrics; NUBIA up to 0.55; others below 0.1 (p. 9). They call it "standard variance"; it is not clear if this is variance or standard deviation.

**4.3 Human Evaluation (p. 10; Table 5 on p. 9).**
- 28 incidents chosen at random "from our incident pool", across 11 owning services, 8 countries, 18 incident owners (p. 10). It is not said that these 28 come from the 1,000 test incidents.
- Owners score correctness and readability from 1 to 5 (p. 10). Correctness means "whether the model offered helpful and relevant suggestions compared to the actual root-cause" (p. 10).
- Models compared: fine-tuned GPT-3 and three ICL models with 20 shots (Text-davinci-003, GPT-4, GPT-4-32K) (p. 10). No zero-shot model and no random-example model in the human study.
- Results (Table 5, p. 9): correctness mean 1.72 (fine-tuned GPT-3), 1.69 (Text-Davinci-003, -1.9%), 2.47 (GPT-4, +43.5%), 2.13 (GPT-4-32K, +23.6%). Medians 1, 1, 2, 2. Readability means 4.34, 4.47, 4.72, 4.59; all medians 5.
- Negative result: Text-davinci-003 with ICL is slightly worse than fine-tuned GPT-3 on correctness (p. 10).
- Odd result: GPT-4-32K scores lower than GPT-4 (2.13 vs 2.47) with the same 20 examples. The authors explain it by the 32K model not using its larger window (p. 10). That does not explain a drop; automatic metrics say the two are equal (Table 1). More likely it is noise from n=28.
- Failure analysis: "the majority of the lowest-scoring incidents are connected to incidents that have a responsible incident linked to them" (p. 10). These are incidents whose real cause is in a dependency. If these are excluded, "the average score increases to 2.95", 58.3% of incidents score "greater than 3", and 12.5% get a score of 1 (p. 10). The text calls 58.3% "nearly two-thirds", which is loose. The model and the number of excluded incidents are not stated.
- Their argument for usefulness: "even a partially correct recommendation, such as a score of 3 out of 5, would be tremendously beneficial" (p. 10). This is a claim with no evidence.

**4.4 Case Study (p. 10; Table 6 on p. 9).** One incident ("Cable Reseat is blocked", networking break-fix). Ground truth: data inherited incorrectly due to a bug. The retrieved example has nearly the same title and the same root cause sentence. The model's prediction is close to a copy of the retrieved root cause. The authors present this as success. It also shows the mechanism: the system works when the answer already exists in the corpus and the model copies it.

### 5. Discussion (limitations and future work) (p. 10 to p. 11)

- Limitation 1: the method "heavily relies on the coherence of root causes among similar incidents" and has trouble with "completely new incidents" (p. 10). Historical incidents "cannot offer the necessary support for causal reasoning, especially when online diagnosis information is unavailable" (p. 10).
- Recurrence analysis (Figure 9, p. 11): 18.8% of incidents have a top match with relevance score above 0.8; 10.7% have a best relevance score below 0.2 and are "entirely unique" (p. 11). The relevance score is not defined (retrieval uses L2 distance, p. 5). It is also not said which set this is computed on.
- They do not report model quality per relevance bucket. So we do not know how the system does on the 10.7% novel incidents, or whether retrieval is worse than zero-shot there.
- Limitation 2: the approach "does not consider the age of the incident"; an outdated root cause can be retrieved and used (p. 11).
- Future work: "incorporate online diagnosis tools into the approach and leverage LLMs to conduct step-by-step causal reasoning", and add "domain knowledge derived from the detailed diagnosis logs of historical incidents" (p. 11).
- There is no threats-to-validity section.

### 6. Related Work (p. 11)

- 6.1 LLMs in software engineering: program synthesis, log statement generation (LANCE), vulnerability repair (VulRepair).
- 6.2 Incident management: empirical incident studies; ML for triage, diagnosis, mitigation. Classic RCA systems (TraceRCA, CIRCA, DiagFusion, Eadro) locate a faulty service or a root cause category but "does not provide a detailed description of the root cause" (p. 11). This paper frames RCA as text generation instead.
- Closest prior work: Ahmed et al. [1], fine-tuned GPT models for root cause text; Chen et al. [9], a retrieval-augmented LLM for RCA "limited its application to specific service data" (p. 11). The claimed difference is scale (over 100,000 incidents) and no fine-tuning.

### 7. Conclusion (p. 11)

Repeats the headline numbers: 24.8% over fine-tuned GPT-3 across six metrics, 49.7% over zero-shot, 43.5% in human correctness (p. 11).

### References and appendices (p. 12 to p. 13)

48 references. No appendix.

## Tables and figures explained

All scores below are 0 to 100 scale similarity scores against the engineer's root cause text. Percent gains are relative, not percentage points. I recovered the rows from interleaved text and checked them: the mean of the six per-metric gains of GPT-4 ICL over fine-tuned GPT-3 computed from my recovered Table 1 is 24.77%, which matches p. 7; same for OPT vs GPT-3 (5.39%), GPT-4 ICL vs zero-shot (49.69%) and full prompt vs 20-shot for GPT-4-32K (-10.2%). Still, check against the PDF before citing a cell.

**Table 1 (p. 8): fine-tuned models vs ICL models.** Columns: ROUGE-L, ROUGE-1, METEOR, GLEU, BERTScore, NUBIA.

| Model | ROUGE-L | ROUGE-1 | METEOR | GLEU | BERTScore | NUBIA |
| --- | --- | --- | --- | --- | --- | --- |
| CodeGen (fine-tuned) | 10.32 | 14.26 | 11.78 | 3.39 | 81.45 | 35.13 |
| OPT (fine-tuned) | 15.75 | 19.12 | 16.33 | 6.14 | 83.09 | 42.65 |
| Bloom (fine-tuned) | 14.68 | 18.81 | 17.67 | 6.46 | 83.01 | 40.94 |
| GPT3 fine-tuned | 14.39 | 17.18 | 16.16 | 5.83 | 82.27 | 40.91 |
| GPT-35-turbo w/ ICL | 12.33 | 17.47 | 17.38 | 4.49 | 81.84 | 37.28 |
| Text-Davinci-003 w/ ICL | 18.01 | 23.72 | 19.51 | 5.70 | 84.50 | 43.13 |
| GPT-4 w/ ICL | 19.89 | 26.08 | 22.40 | 6.37 | 84.91 | 43.98 |
| GPT-4-32K w/ ICL | 19.86 | 26.05 | 22.41 | 6.39 | 84.96 | 44.19 |

What it means:
- The best system has ROUGE-L 19.89 and GLEU 6.37. These are low in absolute terms. On average the generated root cause shares few words with the true one.
- The gap to the best fine-tuned small model is small on the semantic metrics: GPT-4 ICL NUBIA 43.98 vs OPT 42.65 (1.3 points); BERTScore 84.91 vs 83.09 (1.8 points). GLEU is even lower than Bloom (6.37 vs 6.46). The "24.77%" headline comes mostly from ROUGE-L and ROUGE-1.
- The headline "average %" is the mean of six relative gains. Metrics with small base values (ROUGE, GLEU) dominate it. BERTScore barely moves for any system (81.45 to 84.96 across all rows), so it cannot separate good from bad here.
- GPT-35-turbo with retrieval is below fine-tuned GPT-3 on ROUGE-L, GLEU, BERTScore and NUBIA. Retrieval does not rescue a weak generator.

**Table 2 (p. 8): chunked retrieval vs in-context examples (GPT-4).** Columns: ROUGE-L, METEOR, GLEU, NUBIA.

| Setting | ROUGE-L | METEOR | GLEU | NUBIA |
| --- | --- | --- | --- | --- |
| Chunked (10) | 13.87 | 17.92 | 4.90 | 38.48 |
| Chunked (20) | 14.01 | 17.31 | 4.77 | 39.88 |
| Chunked (30) | 14.22 | 17.50 | 4.93 | 39.73 |
| Chunked (40) | 14.01 | 17.11 | 4.73 | 40.18 |
| In-context examples | 19.89 | 22.4 | 6.37 | 43.98 |

What it means: same content, different format, about 5.7 ROUGE-L points and about 4 NUBIA points lost when incidents are chunked. But the comparison is not equal in content: 20 whole incidents hold more text than 20 chunks of 128 tokens, and a chunk may hold a summary without its root cause. So part of the gap is amount and completeness of content, not only format.

**Table 3 (p. 9): zero-shot vs 20-shot ICL.** This is the with-vs-without-retrieval result.

| Model | Setting | ROUGE-L | ROUGE-1 | METEOR | GLEU | BERTScore | NUBIA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-35-turbo | zero-shot | 8.25 | 13.64 | 14.03 | 3.21 | 80.60 | 33.78 |
| GPT-35-turbo | ICL | 12.33 | 17.47 | 17.38 | 4.49 | 81.84 | 37.28 |
| GPT-35-turbo | % gain | +49.45 | +28.08 | +23.88 | +39.88 | +1.54 | +10.36 |
| Text-Davinci-003 | zero-shot | 11.08 | 16.77 | 14.39 | 3.62 | 82.63 | 37.81 |
| Text-Davinci-003 | ICL | 18.01 | 23.72 | 19.51 | 5.70 | 84.50 | 43.13 |
| Text-Davinci-003 | % gain | +62.55 | +41.44 | +35.58 | +57.46 | +2.26 | +14.07 |
| GPT-4 | zero-shot | 10.27 | 16.40 | 16.21 | 3.71 | 81.95 | 33.33 |
| GPT-4 | ICL | 19.89 | 26.08 | 22.40 | 6.37 | 84.91 | 43.98 |
| GPT-4 | % gain | +93.67 | +59.02 | +38.19 | +71.70 | +3.61 | +31.95 |
| GPT-4-32K | zero-shot | 10.13 | 16.15 | 16.10 | 3.68 | 81.93 | 32.99 |
| GPT-4-32K | ICL | 19.86 | 26.05 | 22.41 | 6.39 | 84.96 | 44.19 |
| GPT-4-32K | % gain | +96.05 | +61.30 | +39.19 | +73.64 | +3.70 | +33.95 |

What it means:
- For GPT-4, retrieval adds 9.6 ROUGE-L points (10.27 to 19.89), 10.65 NUBIA points (33.33 to 43.98) and 2.96 BERTScore points. In relative terms that is +93.67%, +31.95% and +3.61%. The "49.69%" headline is the mean of the six relative gains.
- The size of the retrieval effect depends strongly on the metric: about 94% on ROUGE-L, under 4% on BERTScore. One cannot quote "retrieval helps by 50%" without naming the metric.
- The stronger the generator, the bigger the retrieval gain (GPT-4 about 50%, GPT-35-turbo about 26%). Zero-shot GPT-4 is not better than zero-shot Text-Davinci-003 on ROUGE-L or NUBIA; the difference between models shows up only when examples are given.
- Zero-shot here is a weak baseline: the model sees only title and summary and has no idea of the house style of root cause text. Part of the gain is style and format matching, which lexical metrics reward. The random-example test (RQ5) puts that part at about +5.9%.

**Table 4 (p. 9): 20 shots vs full prompt.**

| Model | Setting | ROUGE-L | ROUGE-1 | METEOR | GLEU | BERTScore | NUBIA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-35-turbo | 20 shots | 12.33 | 17.47 | 17.38 | 4.49 | 81.84 | 37.28 |
| GPT-35-turbo | full prompt (≈17.0 shots) | 11.03 | 16.28 | 15.91 | 4.13 | 81.41 | 36.68 |
| Text-Davinci-003 | 20 shots | 18.01 | 23.72 | 19.51 | 5.70 | 84.50 | 43.13 |
| Text-Davinci-003 | full prompt (≈17.0 shots) | 17.73 | 23.49 | 19.53 | 5.45 | 84.44 | 42.41 |
| GPT-4 | 20 shots | 19.89 | 26.08 | 22.40 | 6.37 | 84.91 | 43.98 |
| GPT-4 | full prompt (≈37.6 shots) | 17.18 | 23.13 | 19.90 | 5.41 | 84.37 | 41.43 |
| GPT-4-32K | 20 shots | 19.86 | 26.05 | 22.41 | 6.39 | 84.96 | 44.19 |
| GPT-4-32K | full prompt (≈160.0 shots) | 17.13 | 23.09 | 19.66 | 5.29 | 84.36 | 41.48 |

What it means:
- Adding lower-ranked incidents hurts: GPT-4 loses 2.7 ROUGE-L points going from 20 to about 37.6 examples; GPT-4-32K loses the same going to about 160. The drop is about the same at 38 and at 160 examples, so the damage happens early and then flattens.
- This is the only evidence in the paper that retrieved memory can hurt. It is "more retrieval is worse than less retrieval". It is not "retrieval is worse than no retrieval": the full-prompt GPT-4-32K (ROUGE-L 17.13) is still far above zero-shot (10.13).
- Strange: for GPT-35-turbo the full prompt has fewer examples on average (17.0) than the 20-shot setting, yet it scores lower. The authors' explanation (some samples have many more examples, p. 8) is not checked. It is also unclear how 20 examples fit in a 4K-token model at all.

**Table 5 (p. 9): human scores from incident owners (1 to 5), n = 28 incidents.**

| Criteria | GPT3 fine-tuned mean / median | Text-Davinci-003 mean / median | GPT-4 mean / median | GPT-4-32K mean / median |
| --- | --- | --- | --- | --- |
| Correctness | 1.72 / 1 | 1.69 (-1.9%) / 1 | 2.47 (+43.5%) / 2 | 2.13 (+23.6%) / 2 |
| Readability | 4.34 / 5 | 4.47 (+3.0%) / 5 | 4.72 (+8.7%) / 5 | 4.59 (+5.8%) / 5 |

What it means:
- "+43.5% correctness" is 2.47 vs 1.72 on a 1 to 5 scale, a gain of 0.75 points. The best model's median is 2 out of 5. So in the eyes of the people who owned the incident, the typical GPT-4 answer was mostly wrong.
- Readability is near the ceiling for every model (median 5). The outputs read well and are mostly not correct. This is the risk pattern: fluent and wrong.
- No confidence intervals, no significance test, no agreement measure. Each incident seems to be rated by its own owner, so there is no second rater.
- GPT-4 and GPT-4-32K are equal on all automatic metrics (Table 1) but differ by 0.34 points here. That is a sign of how noisy n = 28 is, or of how poorly the automatic metrics track human judgment. The paper does not compute any correlation between the automatic metrics and the human scores.

**Table 6 (p. 9): case study.** One incident, its ground truth, the GPT-4 prediction and one retrieved example. The prediction is almost a copy of the retrieved example's root cause. Shows a near-duplicate hit.

**Figure 1 (p. 2).** Sample incident: title, summary, reference root cause.
**Figure 2 (p. 4).** Architecture overview. Content not recoverable from text.
**Figure 3 (p. 5).** Original (864 tokens) vs summarised (89 tokens) incident summary.
**Figure 4 (p. 5).** The two summarisation prompts (full text recovered).
**Figure 5 (p. 6).** The generation prompt template (full text recovered).
**Figure 6 (p. 8).** Performance vs number of shots (0 to 40), lexical (a) and semantic (b). Plot values not recoverable; only the percentages in the text (p. 7).
**Figure 7 (p. 10).** Relevant vs random 20 examples. Plot values not recoverable; only +41.2%, +64.93% ROUGE-L, 1.9% BERTScore, about 17.6% NUBIA (p. 8).
**Figure 8 (p. 10).** Three orderings. Plot values not recoverable; spread 0.12 on average (p. 9).
**Figure 9 (p. 11).** Distribution of the best relevance score per incident. Only two numbers recoverable: 18.8% above 0.8, 10.7% below 0.2 (p. 11).

## Key findings to cite (with page numbers)

- Data: 101,308 private production incidents, January 1, 2021 to September 30, 2022; time-ordered split 98,308 / 2,000 / 1,000 (p. 4). Dataset not released (footnote 2, p. 4).
- Retrieval: GPT-3.5-turbo summaries, all-mpnet-base-v2 embeddings of title + summary, FAISS L2, top 20 whole incidents as few-shot examples (p. 5, p. 7).
- With vs without retrieval: +49.69% for GPT-4 as the mean of six relative metric gains (p. 7); in absolute terms ROUGE-L 10.27 to 19.89 and NUBIA 33.33 to 43.98 (Table 3, p. 9).
- Relevant vs random examples: about +41.2% (p. 8). Random examples vs zero-shot: only +5.9% (p. 8).
- GPT-4 ICL vs fine-tuned GPT-3: +24.77% average over six metrics (p. 7); ROUGE-L p-value 1.64e-11 (p. 7).
- GPT-35-turbo with ICL "still falls short of the fine-tuned model" (p. 7).
- Gains saturate fast: 0 to 10 shots +46.12%, 5 to 10 shots +2.12%, 10 to 20 shots +0.18%; worse beyond 20 (p. 7).
- Filling the prompt (about 160 examples for GPT-4-32K) costs about 10.2% (p. 7).
- Example order has minimal impact (p. 9).
- Chunked RAG is about 22.37% worse than whole-incident examples at 30 shots (p. 7).
- Human study: 28 incidents, 18 owners, 11 services (p. 10). Correctness mean 2.47/5 for GPT-4 ICL vs 1.72/5 for fine-tuned GPT-3; medians 2 and 1 (Table 5, p. 9). Readability 4.72 vs 4.34 (Table 5, p. 9).
- Most of the lowest-scored incidents have a linked responsible incident (dependency-caused); without them the mean correctness is 2.95 (p. 10).
- 18.8% of incidents have a highly relevant past incident (score above 0.8); 10.7% are "entirely unique" (score below 0.2) (p. 11).
- Stated limits: weak on new incidents; ignores incident age; no online diagnosis data (p. 10 to p. 11).

## Quotable sentences

The text extraction removed many spaces. I restored the spaces. Check exact wording and punctuation against the PDF before quoting.

> "These results indicate that the relevance of the in-context example contributes more than its functionality as a task exemplar in the RCA task." (p. 8)

> "Our approach has a limitation that its effectiveness heavily relies on the coherence of root causes among similar incidents. Consequently, we face challenges in dealing with completely new incidents where the same issue has not been previously resolved in other cases." (p. 10)

> "This limitation arises from the fact that historical incident data cannot offer the necessary support for causal reasoning, especially when online diagnosis information is unavailable." (p. 10)

> "The presence of irrelevant examples had a detrimental impact, causing a performance decrease of around 10.2%." (p. 7)

> "Another limitation is that our approach does not consider the age of the incident when referencing in-context examples." (p. 11)

> "The performance of GPT-35-turbo still falls short of the fine-tuned model, indicating that the in-context learning approach still relies on the potency of the LLM to fully leverage the in-context examples." (p. 7)

> "Our goal is to provide engineers with accurate guidance, so even a partially correct recommendation, such as a score of 3 out of 5, would be tremendously beneficial." (p. 10)

> "Unfortunately, we are unable to share the incident dataset as it contains confidential information about the cloud services and infrastructure." (footnote 2, p. 4)

## Methodology weaknesses and things glossed over

- **Private data, no code.** Dataset is not released and the code link is a placeholder ("http://to_be_released", p. 2). Nothing can be reproduced. Any public-data study of the same question is new evidence.
- **No telemetry at all.** Input is the human-written title and summary. Stack traces and images are removed (p. 4). No logs, metrics or traces are queried. The model cannot check a retrieved root cause against evidence. The authors name this as a limit (p. 10).
- **Ground truth is free text, scored by text overlap.** A prediction that names the wrong component in the same style can score well; a correct one in different words scores badly. The authors admit lexical metrics favour "incidents that share more similar expressions" (p. 8). There is no fault-label ground truth and no LLM judge.
- **Headline percentages are means of relative gains.** Low-base metrics (ROUGE-L, GLEU) dominate. BERTScore moves by under 4% in every comparison. The same result can be reported as "+94%" or "+3.6%" depending on the metric (Table 3, p. 9).
- **Retrieval may reward copying near-duplicates.** 18.8% of incidents have a match with relevance above 0.8 (p. 11) and the case study is a near-copy (Table 6, p. 9). Big production systems create sibling incidents for the same outage. The paper does not remove duplicates or linked incidents from the corpus, and does not report results with near-duplicates excluded.
- **Possible time leakage.** The split is by creation date (p. 4). A retrieved incident created before the test incident may have had its root cause written after the test incident was created (for example, two tickets of one outage). The paper does not filter by resolution time.
- **Possible answer leakage in the query.** The new incident uses its full original summary (p. 6). Summaries are often edited during the incident and may already contain the cause. Not checked.
- **Fine-tuned baseline is handicapped.** It trains on 20,000 incidents (p. 4), while ICL retrieves from 98,308. It is also GPT-3 vs GPT-4. So "ICL beats fine-tuning" mixes three things: method, model generation and amount of data. The like-for-like signal is weak: Text-Davinci-003 with ICL scores below fine-tuned GPT-3 in the human study (1.69 vs 1.72, Table 5, p. 9).
- **Never tests whether retrieval hurts.** No result per relevance bucket. No per-incident comparison of with vs without retrieval (how many incidents got worse). The 10.7% novel incidents (p. 11) are not analysed. All results are averages over 1,000 test incidents.
- **Random examples are easy negatives.** RQ5 compares top-20 with fully random incidents (p. 8). There are no hard negatives: similar symptoms with a different root cause. That is the case where memory can mislead. The linked-incident failures (p. 10) hint at this but are not studied.
- **"Irrelevant examples hurt" is not isolated.** The full-prompt test changes prompt length and relevance together (p. 7). The cause is stated as "likely" (p. 7).
- **Human study is tiny and thin.** 28 incidents (p. 10). No confidence intervals, no tests, no inter-rater agreement, no blinding described, no zero-shot arm, and it is not said that the 28 are from the test set. The usefulness claim (score 3 is "tremendously beneficial", p. 10) has no data behind it. No time-to-mitigate or task study.
- **Post-hoc exclusion.** Reporting 2.95 after removing dependency-caused incidents (p. 10) removes the hard cases after seeing the scores. From 58.3% and 12.5% the remaining count looks like 24 incidents, but this is my inference, not stated.
- **Significance on one metric only.** ROUGE-L, test not named (p. 7). No tests for RQ2 to RQ6.
- **Retriever is never evaluated.** No Hit@k or recall for the retriever, no comparison of retrievers (BM25, hybrid, re-ranker). The relevance score in Figure 9 is not defined (p. 11).
- **Summariser is never evaluated.** GPT-3.5 summaries of root causes go into the corpus unchecked (p. 5). Not said if test references are original or summarised (p. 6).
- **Small errors that show weak proofreading:** filter described as "include only" test/dummy titles (p. 4); "all-mpnet-bse-v2" (p. 5); the Sentence Transformer is cited as [39] on p. 3 and as [22] on p. 5; 24.8% / 24.7% / 24.77% (p. 1, p. 2, p. 7); "nearly two-thirds (58.3%)" (p. 10).
- **18.89% not reproducible by me.** From the recovered Table 1 and Table 3 values, zero-shot GPT-4 vs fine-tuned GPT-3 gives about -14.7% as a mean of six relative changes, not the "approximately 18.89%" on p. 7. Either the table extraction is off for one cell or the paper computed it another way.
- **No cost or latency numbers** for the ICL pipeline, even though cost is the motivation.

## Open questions the paper leaves

- When does retrieved incident memory make the answer worse than no retrieval? Never tested. — Yes, this is our candidate main contribution. We can report per-incident win / tie / loss, not only averages.
- How does quality change with retrieval relevance (the 18.8% high vs 10.7% novel buckets, p. 11)? — Yes. We have novelty labels and can bucket by top-1 similarity.
- What happens with hard negatives: same symptoms, different root cause? — Yes. We can build these from fault ground truth on public data.
- Does the model copy the retrieved root cause or reason from it? — Partly. We can measure copy rate against the top retrieved ticket, and correctness when the top ticket is wrong.
- Does adding telemetry (logs, metrics, traces) let the model reject a misleading past incident? Named as future work (p. 11). — Yes, with telemetry queries on public benchmarks.
- Do text overlap scores agree with expert correctness? Not measured (automatic metrics tie GPT-4 and GPT-4-32K; humans do not). — Partly, if we have fault ground truth plus a judge and a small human check.
- How should incident age and stale root causes be handled (p. 11)? — Possibly, with a time-decay ablation; not our core.
- Does this hold outside one company, on public data? — Yes, that is the point of using public data.
- How good is the retriever itself, and does a better retriever change the result? — Yes, we have retrieval Hit@k for several pipelines.
- Is a fair fine-tuned baseline (same model, same data) still worse than ICL? — No, out of scope for us.

## How we can use it

- **Related-work sentence (draft):** Zhang et al. ({year to verify}) retrieve the 20 most similar past incidents from 98,308 private production incidents and give them to GPT-4 as in-context examples; this improves six text similarity metrics by 49.7% on average over zero-shot, yet incident owners rated correctness at only 2.47 out of 5 on 28 incidents. The study uses incident text only, scores by overlap with the engineer's root cause, and does not examine when the retrieved incidents mislead the model.
- **Method to borrow:**
  - The ablation set: zero-shot vs top-k vs random-k (p. 8), number of examples (p. 7), order (p. 9), whole incident vs chunk (p. 7). We should add what they lack: hard negatives, relevance buckets, per-incident harm rate.
  - Keep each past incident whole (symptom + root cause) in the prompt, not chunked (Table 2).
  - Small k: almost all gain is in the first 5 to 10 examples (p. 7).
  - Their finding that order does not matter (p. 9) lets us skip that ablation and cite them.
  - Bucket test incidents by top-1 relevance as in Figure 9 (p. 11), and then report quality per bucket (which they did not).
- **Compare with our results:**
  - Their gain from retrieval (+49.69% mean relative; ROUGE-L 10.27 to 19.89) is a reference point, but ours should be on fault ground truth, so the numbers are not directly comparable. Say so.
  - Their recurrence split (18.8% high relevance, 10.7% novel, p. 11) can be set beside our novel vs recurring split.
  - Their "more examples hurt" result (about -10.2%, p. 7) is the nearest prior evidence for our "when it hurts" claim. We must state clearly that it is relative to 20 examples, not to no retrieval.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): gives a clear gap statement. Prior incident-memory RCA work shows average gains on private text and does not study harm, hard negatives, or telemetry.
  - R1.1, R1.10 (usefulness, human judgments): precedent that a top-venue-style paper used a small owner-rated study (28 incidents, 1 to 5 scale, correctness and readability). Also a warning: it had no agreement measure and no statistics, so we should do better.
  - R1.3 (real vs synthetic telemetry): they have real production incidents but no telemetry and no release. We can argue the trade: public data with telemetry and fault labels vs private text without either.
  - R1.5 (comparison with incident-level systems): this is an incident-level system we can re-implement as a baseline (mpnet + FAISS + top-20 few-shot prompt). All parts are described well enough (p. 5 to p. 6).
  - R2.3 (hard negatives): they only test random negatives (p. 8). We can cite this as the gap.
  - R3.9 (LLM-judge method): they use no LLM judge. The paper is evidence that overlap metrics are weak (BERTScore range 81 to 85 for all systems; automatic metrics and human scores disagree on GPT-4 vs GPT-4-32K). It does not validate any judge method.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The paper does not use traces, logs or metrics. It removes stack traces from the input (p. 4). So there is no direct technical link to kernel tracing.
- Indirect link: the authors say history alone "cannot offer the necessary support for causal reasoning" without "online diagnosis information" (p. 10), and propose LLMs doing "step-by-step causal reasoning" with online diagnosis tools as future work (p. 11). An agent that queries logs, metrics and traces (or perf/eBPF signals) to confirm or reject a retrieved past root cause is exactly that missing step.
- Their summary prompt keeps "precise error codes, specifics from logs" (Figure 4, p. 5). That is the only way telemetry enters, and only as text inside a human-written summary.
- Performance-degradation incidents are in scope of their data (p. 1 mentions "performance degradation"), but there is no breakdown by incident type.

## To verify

- Venue, year, pages, DOI: not printed in the text I read. Search metadata says FSE 2024 (track unconfirmed), DOI 10.1145/3663529.3663846, arXiv 2401.13810. Check the ACM page; fill the APA line and BibTeX after that. Check if the published version is in the Industry track and if "Company X" is named there.
- All cell values of Tables 1 to 5: recovered from interleaved text. Several were checked by recomputing the paper's percentages, but compare each cited cell with the PDF.
- Table 6: only partly readable. Check the exact wording of prediction, ground truth and retrieved example.
- Figures 2, 6, 7, 8, 9: plots are missing from the text. Any value not in the running text is unknown (for example the absolute scores for random examples, per-shot scores, the shape of the relevance distribution).
- The "18.89%" drop of zero-shot vs fine-tuned GPT-3 (p. 7): I get about -14.7% from the recovered table values. Check the table cells in the PDF.
- "filters to include only incidents whose titles contained ... 'ignore', 'test', 'dummy'" (p. 4): confirm the wording; probably means exclude.
- Whether the 28 human-study incidents come from the 1,000 test incidents ("our incident pool", p. 10), and which model the 2.95 / 58.3% / 12.5% numbers refer to. My guess of 24 remaining incidents is an inference only.
- Whether "greater than 3" (p. 10) means > 3 or >= 3.
- How the "relevance score" in Figure 9 is defined and on which set it is computed (p. 11).
- Whether test-set reference root causes are the original text or the GPT-3.5 summarised text (p. 6).
- Exact wording of all quotes: spaces were restored by me.
- Page numbers are for the arXiv version; map to the published version before final citation.
- Whether the code and sample data were ever released (p. 2 has a placeholder URL).
