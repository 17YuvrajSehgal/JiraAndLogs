# The Power of Noise: Redefining Retrieval for RAG Systems

## Citation

- **APA:** Cuconasu, F., Trappolini, G., Siciliano, F., Filice, S., Campagnano, C., Maarek, Y., Tonellotto, N., & Silvestri, F. (2024). The power of noise: Redefining retrieval for RAG systems. In *Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '24)*. ACM. https://doi.org/10.1145/3626772.3657834
- **In-text:** (Cuconasu et al., 2024)
- **PDF:** `referenced-research-papers/Cuconasu_2024_PowerOfNoise.pdf`
- **Version:** Author copy of the SIGIR '24 paper (the file carries the ACM reference block and the "SIGIR '24, July 14-18, 2024, Washington, DC, USA" running header, p. 1). The task says it was downloaded from arXiv (2401.14887). Page numbers in these notes are 1-11 of this file, not the proceedings page range. The proceedings page range is not printed in the file.
- **Cite key:** cuconasu2024powerofnoise

```bibtex
@inproceedings{cuconasu2024powerofnoise,
  author    = {Cuconasu, Florin and Trappolini, Giovanni and Siciliano, Federico and Filice, Simone and Campagnano, Cesare and Maarek, Yoelle and Tonellotto, Nicola and Silvestri, Fabrizio},
  title     = {The Power of Noise: Redefining Retrieval for RAG Systems},
  booktitle = {Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '24)},
  year      = {2024},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  doi       = {10.1145/3626772.3657834}
}
```

Authors, title, venue, year, DOI and "11 pages" are all taken from the ACM reference block on p. 1. `pages` is left empty on purpose (see To verify).

## Why it matters for our paper (2-4 lines)

This is the design template for our planned "precedent present / no precedent / look-alike only" experiment. It shows, with a controlled prompt design, that retrieved documents that look similar to the query but do not hold the answer make the LLM worse, and worse than unrelated documents do. We can use it in the intro (motivation: similar-looking retrieved incidents can hurt), in the method (document categories, count and position sweeps, significance test against a no-extra-document baseline), and in the discussion (our look-alike tickets are the incident-domain version of their "distracting" documents). It supports N.1 (new question in our domain) and R2.3 (hard negatives).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study (controlled prompt-composition experiments) |
| Data source | Natural Questions open (NQ-open); English Wikipedia dump of 20 December 2018, cut into non-overlapping 100-word passages, plus the NQ gold passages added in (p. 3) |
| Scope (country, system, domain) | Open-domain factoid question answering, answers of at most 5 tokens (p. 4) |
| Period | Not applicable (2018 Wikipedia dump) |
| Sample size (N, unit) | Corpus 21,035,236 passages; 72,209 train queries; 2,889 test queries (p. 3). Oracle experiments use 10K train queries (p. 5). Realistic experiments use the test set (p. 8) |
| Main method | Build prompts `[Instruction, documents, Query]` from four document types (gold, relevant, distracting, random). Vary type, number (0-18) and position of gold (near / mid / far from the query). Four small open LLMs, 4-bit quantized, greedy decoding |
| Evaluation (metric, baseline) | Accuracy = at least one reference answer string appears in the output (p. 4). Baselines: gold-only prompt `[I, gold, Q]` for oracle tables; retrieved-only prompt for realistic tables. Wilcoxon test against the baseline row |
| Main finding (one line, with number) | One distracting document next to the gold drops Llama2 accuracy from 0.5642 to 0.4283 (near) or 0.4586 (far) (Table 1, p. 6). Adding random documents to retrieved ones raises Llama2 accuracy by up to 0.07 (+35%) (p. 8) |

## Section-by-section notes

### Abstract (p. 1)

- Claims the "first comprehensive and systematic examination of the retrieval strategy of RAG systems" (p. 1).
- Three factors studied: relevance of passages, their position, their number (p. 1).
- Two headline results. First: the retriever's highest-scoring documents that do not contain the answer hurt the LLM. Second: adding random documents improves accuracy "by up to 35%" (p. 1).
- Code and data: github.com/florin-git/The-Power-of-Noise (p. 1, footnote 1).

### 1. Introduction (pp. 1-2)

- Research question: "What characteristics are desirable in a retriever to optimize prompt construction for RAG systems? Are current retrievers ideal?" (p. 1).
- Introduces three document types here (relevant, distracting, random). Section 4.2 later uses four (adds gold) (p. 2).
- The example for "distracting": the question asks the colour of Napoleon's horse; a passage about the colour of Josephine's horse is highly related but does not hold the answer (p. 2). This is the same idea as our look-alike ticket: same topic, wrong content.
- Contributions listed: (1) first study of the effect of document type on the LLM, (2) retrieval heuristics that use the findings, (3) released code and data (p. 2).

### 2. Related Works (p. 2)

- 2.1 and 2.2 are general background on LLMs and on sparse/dense retrieval. Nothing we need.
- 2.3 names the close prior work: refs [44, 51] on the impact of document types on cascading IR/NLP systems; [30] "Lost in the middle" (Liu et al.) on position; [7] on retriever similarity being not enough for reasoning; [25, 55] on LLM receptiveness to external evidence versus internal memory (p. 2).
- The authors say their work is the first "comprehensive analysis" of type, number and position together (p. 2). They do not discuss in detail how they differ from [30], which already varied position with distractors.

### 3. RAG (pp. 2-3)

- Formal background only: OpenQA as retriever + reasoner; dense retrieval with dot-product score; the RAG likelihood as retrieval probability times generator probability (p. 3).
- The one point used later: the generator is conditioned on the query plus the set of retrieved documents, so changing that set changes the output (p. 3). Their later "explanation" of the random-document effect goes back to this formula.

### 4. Experimental Methodology (pp. 3-5)

**4.1 Dataset (p. 3)**
- NQ-open with the 2018 Wikipedia dump, 100-word passages (DPR style).
- Problem they name: the Wikipedia dump and the question-answer pairs may not match in time, so some answers are missing from the corpus. Fix: they add the original NQ gold passages to the corpus (p. 3).
- Other passages that hold the answer exist, but they are not counted as gold (p. 3).
- Final sizes: 21,035,236 documents, 72,209 train queries, 2,889 test queries (p. 3).

**4.2 Types of documents (pp. 3-4)** — the four categories:

| Type | Definition in the paper | How obtained |
| --- | --- | --- |
| Gold | "the original context in the NQ dataset, specifically the passage of a Wikipedia page containing the answer and contextually relevant to a given query" (p. 3) | Taken from NQ annotations; one per query |
| Relevant | Passages that, like the gold one, "contain the correct answer and are contextually useful for answering the query". The gold document is a relevant document (p. 3) | Retrieved passages that hold the answer. In practice judged by presence of the answer string (p. 8 says the top-k accuracy check is "based on the presence of correct answers within documents") |
| Distracting | "semantically similar to the query but do not contain the correct answer"; "In practice, these are the top-scoring retrieved documents that are not relevant" (pp. 3-4) | Top-ranked Contriever results that do not hold the answer |
| Random | "neither related to the query nor contain the answer"; "we will randomly sample these documents from the corpus" (p. 4) | Uniform random sample from the Wikipedia corpus. Later also Reddit passages and random-word strings (p. 8) |

- A fifth symbol stands for "whatever the retriever returned" (any mix of the above). It is used in the realistic experiments (p. 4).
- Relevant documents as a separate condition are defined but never tested on their own. There is no "gold + other relevant" experiment.

**4.3 Document retrieval (p. 4)**
- Default retriever: Contriever (BERT-based dense retriever, trained without supervision, contrastive loss). FAISS IndexFlatIP over about 21 million documents. Embedding = mean of last-layer hidden states (p. 4).

**4.4 LLM input (p. 4)**
- Prompt = task instruction, then documents, then the query. Instruction always first, query always last (p. 4).
- Instruction text (Figure 1, p. 4): "You are given a question and you MUST respond by EXTRACTING the answer (max 5 tokens) from one of the provided documents. If none of the documents contain the answer, respond with NO-RES."
- Each document is shown as `Document [id](Title: ...) text` (Figures 1, 2, 4).
- So the model has an explicit "no answer" exit (NO-RES). The paper never reports how often models used it.

**4.5 LLMs tested (p. 4)**
- Llama2 7B (4096-token context), Falcon 7B (2048), Phi-2 2.7B (2048), MPT 7B (limit set to 2048) (p. 4).
- All: greedy generation, max 15 new tokens, 4-bit quantization, no few-shot examples (p. 4).
- They tested base and instruct versions and report only instruct, saying behaviour is the same and instruct is better (p. 4). The base results are not shown.

**4.6 Accuracy (pp. 4-5)**
- A response is correct if at least one of the reference answers is contained in it (binary) (p. 4).
- They admit the limit: "Roosevelt" would be marked wrong when the reference is "President Roosevelt" (p. 5). A better answer-matching method is left to future work (p. 5).

### 5. Results (pp. 5-9)

**5.1 Impact of distracting documents (p. 5; Table 1, p. 6)**
- Oracle setup: 10K queries from the NQ-open train set, the gold document is known and always in the prompt. Distracting documents are added around it (p. 5).
- Result: accuracy falls step by step as more distracting documents are added, for all four LLMs. Largest fall "more than 0.38 (-67%)" (p. 5). In Table 1 this matches Llama2, mid position, 18 distractors: 0.5642 to 0.1795 (p. 6).
- "adding just one distracting document causes a sharp reduction in accuracy, with peaks of 0.24 (-25%)" (p. 5). The 0.24 does not match Table 1: the largest one-distractor drop there is Llama2 near, 0.5642 to 0.4283 = 0.136, which is 24% relative (p. 6). I think "0.24" is a typo, but I cannot confirm (see To verify).
- Figure 3 (p. 7): attention heatmap for one failed example. The model attends more to a distracting document (leftmost) than to the gold one (rightmost) (p. 5). This is one example, not a measured trend.
- Context limit: Llama2 fits up to 18 extra documents; the other three stop at 8 because of the 2048-token limit. Cells that would overflow are left empty, not truncated (p. 5).
- Retriever check: they repeat with ADORE, a dense retriever trained with dynamic hard negatives, to pick the distractors. Llama2, near position, 1 / 2 / 4 distractors: 0.4068 / 0.3815 / 0.3626, against 0.5642 gold-only (p. 5). With Contriever the same cells are 0.4283 / 0.3974 / 0.3795 (Table 1, p. 6). So ADORE's distractors hurt a little more. Their reading: the problem cannot be fixed just by changing the dense retriever (p. 5).

**5.2 Impact of gold positioning (pp. 5-6)**
- Near = gold right before the query `[I, distracting, gold, Q]`. Mid = gold in the middle. Far = gold first, farthest from the query `[I, gold, distracting, Q]` (p. 6).
- Order of accuracy: near > far > mid. Llama2 with 18 distractors: 0.37 (near), 0.23 (far), 0.17 (mid) (p. 6). This partly agrees with "Lost in the middle" [30] (p. 6).

**5.3 Impact of noise (pp. 6-8; Table 2, p. 6)**
- Same oracle setup, but the added documents are random Wikipedia passages (p. 6).
- Claimed: performance does not get worse; in the best setting (near) there is "an improvement of 0.08 (+36%) in the case of MPT" (p. 7). In Table 2 that is MPT near, 0.2148 to 0.2930 at 4 random documents (p. 6).
- Per model (p. 7-8, checked against Table 2):
  - Llama2 and Phi-2: improve only when the random documents are far from the query (i.e. gold near). They decline in far and mid settings, but less than with distracting documents (p. 7).
  - MPT: improves in all settings (p. 8).
  - Falcon: no improvement from noise in the oracle setup (p. 8).
  - Falcon and Llama2 do not always show "lost in the middle": with 8 random documents mid is better than far (p. 8). Table 2: Llama2 mid 0.3734 vs far 0.3106; Falcon mid 0.2767 vs far 0.2543 (p. 6).

**5.4 RAG in practice (p. 8; Table 3, p. 7)**
- Realistic setup: no oracle. Retrieve top-k with the retriever, then add random documents: `[I, random, retrieved, Q]`. Uses the NQ-open test set (2,889 queries). Llama2 only for Table 3 (p. 8).
- Claim: "adding random documents up until the context length is filled is almost always beneficial, with gains in terms of accuracy up to 0.07 (+35%) in the case of 4 retrieved documents" (p. 8). In Table 3: 4 retrieved, 0 random = 0.1866; 4 retrieved + 15 random = 0.2530 (p. 7).
- 5.4.1 BM25: same pattern, and BM25 is 3-4 percentage points better on average than Contriever (p. 8). Top-k accuracy (fraction of queries with an answer-bearing passage in top k) for k = 1, 2, 4, 10: BM25 0.2966, 0.4105, 0.5237, 0.6663; Contriever 0.2502, 0.3569, 0.4784, 0.6085 (p. 8). They note that this check is string match and can count passages that hold the answer string by chance (p. 8).
- 5.4.2 Increasing the randomness: random documents from Reddit (Webis-TLDR-17) instead of Wikipedia give a further gain of 0.023 (+9%) over the previous best score (p. 8). Nonsense "documents" made of random words also improve over the base case (p. 8; Table 4, p. 9). The text here says "when compared to the base case of Wikipedia random documents" (p. 8), which is ambiguous: it could mean better than no random documents, or better than Wikipedia random documents.
- 5.4.3 Falcon: in the oracle setup Falcon did not gain from noise. In the realistic setup with Reddit random documents it does gain (Table 5, p. 9). They conclude that outside the oracle setting "all the tested models show an improvement when a certain amount of noise is added" (p. 8). Only Llama2 and Falcon results are shown for the realistic setup; Phi-2 and MPT tables are not in the paper.

**5.5 Retriever trade-off (pp. 8-9)**
- Practical heuristic: retrieve a small set, then fill the rest of the context with random documents. "retrieving between 3 and 5 documents is the most effective choice" for these queries (p. 8). More retrieved documents bring more distractors.
- They say a formal theory "remains an open research challenge" (p. 8).
- "On the unreasonable effectiveness of random documents" (pp. 8-9): their tentative explanation is attention entropy. Prior work [3, 14, 58] links very low attention entropy ("entropy collapse") to degenerate outputs. They measure attention entropy with gold only versus gold plus random documents and find "a 3X increase" (p. 9). They say clearly: "we cannot yet answer this question in a definitive manner" (p. 9).
- No explanation is offered for why distracting documents hurt, beyond "potentially misguiding LLMs away from the correct response" and the single attention heatmap (p. 5).

### 6. Conclusions (p. 9)

- Three findings restated: (1) put relevant information near the query; (2) top-scoring retrieved documents without the answer hurt; (3) random documents help "when correctly positioned within a prompt" (p. 9).
- Future work: find the mechanism; design retrievers made for the generator (p. 9).

### Threats to validity / limitations

- There is no threats or limitations section. The only stated limits are the strict string-match accuracy (p. 5), the string-match relevance check (p. 8), and the unexplained mechanism (p. 9).

### Appendices

- None. Pages 10-11 are references only.

## Tables and figures explained

All values are accuracy between 0 and 1 (fraction of queries where a reference answer string appears in the output). "pp" below means percentage points. Differences marked "my calculation" are computed by me from the table cells and are not stated in the paper.

**Table 1 (p. 6): gold + N distracting documents, oracle setup, 10K train queries.** Baseline row (0 distractors, gold only): Llama2 0.5642, MPT 0.2148, Phi-2 0.4438, Falcon 0.4330. Closed-book (no documents): Llama2 0.1123, MPT 0.1205, Phi-2 0.0488, Falcon 0.1083 (caption, p. 6).

| # distracting | Llama2 far / mid / near | MPT far / mid / near | Phi-2 far / mid / near | Falcon far / mid / near |
| --- | --- | --- | --- | --- |
| 1 | 0.4586 / n.a. / 0.4283 | 0.1976 / n.a. / 0.1791 | 0.3585 / n.a. / 0.4227 | 0.3469 / n.a. / 0.3602 |
| 2 | 0.3455 / 0.3322 / 0.3974 | 0.1913 / 0.1802 / 0.2002 | 0.3430 / 0.3375 / 0.3975 | 0.3246 / 0.2823 / 0.3111 |
| 4 | 0.2745 / 0.2857 / 0.3795 | 0.2209* / 0.1775 / 0.2059* | 0.3019 / 0.2885 / 0.3701 | 0.2670 / 0.2378 / 0.2736 |
| 6 | 0.2898 / 0.2698 / 0.3880 | 0.2171* / 0.1424 / 0.1892 | 0.2943 / 0.2625 / 0.3623 | 0.2392 / 0.2103 / 0.2656 |
| 8 | 0.2643 / 0.2268 / 0.3748 | 0.2077* / 0.1002 / 0.1944 | 0.2513 / 0.2360 / 0.3423 | 0.1878 / 0.1745 / 0.2424 |
| 18 (Llama2 only) | 0.2348 / 0.1795 / 0.3781 | - | - | - |

`*` = not significantly different from the gold-only row (Wilcoxon, p < 0.01). Llama2 also has rows 10, 12, 14, 16 (near: 0.3716, 0.3991, 0.4118, 0.3889) (p. 6).

What it means:
- One look-alike document is enough to do damage. Harm of 1 distractor, near position (my calculation): Llama2 -13.6 pp (-24%), Falcon -7.3 pp (-17%), MPT -3.6 pp (-17%), Phi-2 -2.1 pp (-5%). Far position: Llama2 -10.6 pp (-19%), Falcon -8.6 pp (-20%), Phi-2 -8.5 pp (-19%), MPT -1.7 pp (-8%).
- At 8 distractors Llama2 keeps 66% of its gold-only accuracy in near (0.3748), 47% in far, 40% in mid (my calculation). Falcon far falls to 0.1878, which is close to its closed-book 0.1083: the gold document is in the prompt but almost unused.
- The near column for Llama2 flattens after about 4 distractors (0.37-0.41 from 4 to 18). The first few distractors do most of the damage; more of them add little when the gold is next to the query.
- MPT is odd. Its gold-only accuracy is only 0.2148, far below the other three, and its far column does not change significantly. With a gold-only baseline this low, MPT's results say little about distraction.
- Even gold-only Llama2 is at 0.5642. So 44% of queries are "wrong" with the answer passage in the prompt. Part of this is the strict string metric, part is a weak 4-bit 7B model. All effects sit on top of this low ceiling.

**Table 2 (p. 6): gold + N random Wikipedia documents, oracle setup.** Same baseline row as Table 1.

| # random | Llama2 far / mid / near | MPT far / mid / near | Phi-2 far / mid / near | Falcon far / mid / near |
| --- | --- | --- | --- | --- |
| 1 | 0.4733 / n.a. / 0.4862 | 0.2447 / n.a. / 0.2125* | 0.4329 / n.a. / 0.4587 | 0.4035 / n.a. / 0.4091 |
| 2 | 0.3776 / 0.3928 / 0.5032 | 0.2639 / 0.2584 / 0.2660 | 0.4249 / 0.4293 / 0.4614 | 0.3805 / 0.3612 / 0.3912 |
| 4 | 0.3109 / 0.3998 / 0.5221 | 0.2933 / 0.2577 / 0.2930 | 0.4091 / 0.3985 / 0.4311 | 0.3468 / 0.3462 / 0.3949 |
| 6 | 0.3547 / 0.4138 / 0.5681* | 0.3036 / 0.2265 / 0.2890 | 0.4130 / 0.3891 / 0.4388 | 0.3250 / 0.3196 / 0.3908 |
| 8 | 0.3106 / 0.3734 / 0.5609* | 0.3039 / 0.1566 / 0.2911 | 0.3812 / 0.3596 / 0.4258 | 0.2543 / 0.2767 / 0.3704 |
| 18 (Llama2 only) | 0.3466 / 0.2982 / 0.5588* | - | - | - |

Llama2 near also: 10 = 0.5579*, 12 = 0.5836, 14 = 0.5859, 16 = 0.5722 (p. 6).

What it means:
- The oracle-setup "gain from random documents" is small or absent for three of four models. Llama2 near peaks at 0.5859 (14 random), only +2.2 pp (+4%) over gold-only, and with 1 to 4 random documents it is significantly worse (0.4862 at 1 = -7.8 pp). Phi-2 near peaks at 0.4614 (+1.8 pp) and falls below baseline from 4 on. Falcon is below baseline everywhere. Only MPT gains clearly (near +7.8 pp, +36%; far 0.3039 at 8 = +8.9 pp), and MPT has the strange low baseline. (All differences my calculation.)
- When random documents come after the gold (far) they hurt Llama2 a lot: 0.3106 at 8, a 25 pp drop. So unrelated text is not harmless; position decides.
- The fair measure of "look-alike harm" is distracting versus random at the same count and position, because that holds prompt length and gold position fixed. At 8 documents, near (Table 1 minus Table 2, my calculation): Llama2 0.3748 vs 0.5609 = -18.6 pp; Falcon 0.2424 vs 0.3704 = -12.8 pp; MPT 0.1944 vs 0.2911 = -9.7 pp; Phi-2 0.3423 vs 0.4258 = -8.4 pp. Far: Llama2 -4.6 pp, Falcon -6.7 pp, Phi-2 -13.0 pp, MPT -9.6 pp. Mid: Llama2 -14.7 pp. The paper never does this direct comparison or tests it; this is the number we should report in our own study.

**Table 3 (p. 7): Llama2, realistic setup, test set (2,889 queries). Rows = random Wikipedia documents added (0-18), columns = retrieved documents (1, 2, 3, 4, 5, 8, 10). Left Contriever, right BM25.** The extracted text is interleaved with a figure but the cells are recoverable.

- Base row (0 random), Contriever: 0.1620, 0.1866, 0.1876, 0.1866, 0.1921, 0.2198, 0.2108. BM25: 0.2008, 0.2208, 0.2084, 0.2028, 0.2243, 0.2492, 0.2447 (p. 7).
- 1 random added, Contriever: 0.1308, 0.1616, 0.1717, 0.1893*, 0.1987*, 0.2153*, 0.2146*. So with few retrieved documents, one random document makes it worse (0.1620 to 0.1308 with 1 retrieved) (p. 7).
- Best Contriever cells: 3 retrieved + 16 random = 0.2558; 3 + 15 = 0.2551; 4 + 15 = 0.2530 (p. 7). The paper's "+0.07 (+35%)" is 0.1866 to 0.2530 with 4 retrieved (p. 8).
- Best BM25 cell: 5 retrieved + 10 random = 0.2935 (p. 7).

What it means:
- The realistic baseline is very low: 16-22% accuracy with retrieved documents only, not far above Llama2's closed-book 0.1123. More retrieved documents alone barely help (0.1620 at k=1 to 0.2108 at k=10) even though the chance that an answer passage is in the top 10 is 0.6085 (p. 8). So the model fails to use answers that are present.
- The "+35%" is a relative gain on a small base: 7 pp. The absolute result stays poor (0.25).
- The gain needs many random documents (10+). Small amounts hurt or do nothing. The paper's wording "almost always beneficial" hides this.
- In this setup the random documents are placed first and the retrieved ones next to the query. So "adding random" also changes how far the instruction is from the retrieved documents. The gain could be a side effect of prompt length or layout for these specific small models, not of "noise" as such.

**Table 4 (p. 9): Llama2, Contriever, random documents from Reddit (left) and random-word strings (right).** The extraction merges Tables 4 and 5 into the same lines. My best reading, to be checked against the PDF:
- Reddit, best cell: 4 retrieved + 15 random = 0.2786. This is 0.023 above the Wikipedia-random best of 0.2558, which matches the text "+0.023 (+9%)" (p. 8), so the reading is probably right.
- Random words, best cell: 4 retrieved + 15 random = 0.2634 (p. 9).
- One Reddit cell reads 0.2769 at 8 retrieved + 5 random, far above its neighbours (0.2409, 0.2451). Could be real or an extraction error.

What it means: text that is not even language (random words) gives about the same lift as Wikipedia passages. That argues against "random documents help because they carry useful corpus style" and for a model-internal effect (length, attention spread).

**Table 5 (p. 9): Falcon-7b, realistic setup, Reddit random documents. Columns appear to be 1, 2, 3, 4, 5, 9 retrieved; rows 0-8 random.** Significance level here is p < 0.05, not 0.01 (caption, p. 9). My best reading: base row 0.1568, 0.1717, 0.1855, 0.1938, 0.1942, 0.1998; best cells around 0.2108-0.2118 (4 or 5 retrieved + 3 to 5 random). Many cells with 1-2 retrieved are starred (not significant).

What it means: the Falcon gain is about 1.5-2 pp, with a weaker test threshold. The sentence "all the tested models show an improvement" (p. 8) rests on this thin result plus Llama2; Phi-2 and MPT are not shown in the realistic setup.

**Figure 1 (p. 4):** gold-only prompt example with a wrong answer ("Han Solo" instead of "Lando Calrissian"). Shows the instruction text and document format.
**Figure 2 (p. 5):** prompt with two distracting documents and the gold near the query, same wrong answer. The distractors are about Han Solo and the Millennium Falcon, so they share entities with the question.
**Figure 3 (p. 7):** attention heatmap (documents by layers) for the Figure 2 example on Llama2. The image is not in the text extraction. From the caption and text: more attention on a distracting document than on the gold (p. 5, p. 7).
**Figure 4 (p. 7):** prompt with random documents (a novelist, Android version history) and gold near the query; the answer is now correct.

## Key findings to cite (with page numbers)

- Four document categories: gold, relevant, distracting, random. Distracting = "the top-scoring retrieved documents that are not relevant", i.e. similar to the query but without the answer (pp. 3-4).
- Oracle design: gold always present, 10K NQ-open train queries, 0-18 added documents, three gold positions, four LLMs (pp. 4-6).
- Adding distracting documents lowers accuracy for all four LLMs, by "more than 0.38 (-67%)" at worst (p. 5); Llama2 mid, 18 distractors: 0.5642 to 0.1795 (Table 1, p. 6).
- One distracting document: Llama2 0.5642 to 0.4283 (near) and 0.4586 (far); Falcon 0.4330 to 0.3602 / 0.3469; Phi-2 0.4438 to 0.4227 / 0.3585; MPT 0.2148 to 0.1791 / 0.1976 (Table 1, p. 6).
- Distractors chosen by a hard-negative-trained retriever (ADORE) hurt at least as much: 0.4068 / 0.3815 / 0.3626 for 1 / 2 / 4 distractors on Llama2 (p. 5).
- Position: near > far > mid. Llama2 with 18 distractors: 0.37 / 0.23 / 0.17 (p. 6).
- Random documents in the oracle setup: best case +0.08 (+36%) for MPT in the near setting (p. 7); Falcon shows no gain (p. 8); Llama2 near reaches 0.5859 at 14 random vs 0.5642 baseline (Table 2, p. 6).
- Realistic setup (test set, Llama2): random documents added to retrieved ones give up to +0.07 (+35%), 0.1866 to 0.2530 with 4 retrieved (p. 8; Table 3, p. 7).
- Best practice claimed: retrieve 3 to 5 documents, then fill the context with random ones (p. 8).
- Attention entropy rises about 3X when random documents are added to the gold-only prompt (p. 9). Offered as a hint, not a proven cause.
- Significance: Wilcoxon test, p < 0.01, each cell against the baseline row (Tables 1-4 captions, pp. 6, 7, 9); p < 0.05 for Table 5 (p. 9).

## Quotable sentences

> "the retriever's highest-scoring documents that are not directly relevant to the query (e.g., do not contain the answer) negatively impact the effectiveness of the LLM." (p. 1)

> "Distracting documents, while not directly answering the query, are semantically or contextually linked to the topic." (p. 2)

> "adding just one distracting document causes a sharp reduction in accuracy" (p. 5)

> "introducing semantically aligned yet non-relevant documents adds a layer of complexity, potentially misguiding LLMs away from the correct response." (p. 5)

> "distinguishing between relevant and distracting information is a hard problem that cannot be mitigated simply by changing the dense retrieval method at this stage." (p. 5)

> "an overabundance of retrieved documents increases the likelihood of including distracting and non-relevant information, leading to a sharp decline in performance." (p. 8)

> "Although these experiments show a pattern, we cannot yet answer this question in a definitive manner." (p. 9)

Note: the extraction dropped many spaces between words. I restored the spaces in these quotes. Check each against the PDF before pasting into the paper.

## Methodology weaknesses and things glossed over

- **No direct distracting-versus-random test.** Each table is tested only against its own baseline row. The key contrast (same count, same position, different document type) is never computed or tested. Readers must subtract Table 2 from Table 1 themselves.
- **The headline "random documents help" is weaker than the abstract says.** In the oracle setup only MPT gains clearly, and MPT has an abnormal gold-only baseline of 0.2148 (p. 6). Llama2 gains 2 pp at best and loses with 1-4 random documents. Falcon loses everywhere. In the realistic setup the gain appears only with roughly 10 or more random documents and only Llama2 and Falcon are shown.
- **Low ceiling.** Gold-only accuracy is 0.21-0.56 (p. 6). Realistic accuracy is 0.16-0.29 (p. 7). Effects measured on models that fail about half the time with the answer in front of them may not hold for stronger models. All four are small (2.7B-7B), 4-bit quantized, 2023-era open models. No larger or API model is tested.
- **Quantization as a hidden factor.** 4-bit quantization was chosen for memory reasons (p. 4). No check that the effects hold at full precision.
- **Single run.** Greedy decoding, one run per cell, no confidence intervals, no variance over query samples or over which random documents were drawn. The seed for the random sampling is not discussed.
- **Statistical test.** Wilcoxon on paired binary outcomes is an unusual choice (McNemar's test is the standard one for paired correct/incorrect). One-sided or two-sided is not stated. No correction for the many cells tested (Table 3 alone has over 100 cells). No effect sizes or intervals.
- **Wording / number mismatch.** "peaks of 0.24 (-25%)" for one distractor (p. 5) does not match any cell in Table 1; the largest is 0.136 (24%).
- **Distracting documents are defined by answer-string absence.** A top-ranked passage that states the answer in other words is labelled distracting; a passage that holds the string by accident is labelled relevant. The authors admit the string-match issue for top-k accuracy (p. 8) but not for how distractors were picked. The exact procedure for picking distractors in the oracle setup (which ranks, how the gold and other relevant passages are filtered out) is not described.
- **Why distractors hurt is not studied.** One attention heatmap for one example (Figure 3). No error analysis: did the model copy an entity from the distractor, or answer NO-RES? The NO-RES rate is never reported, although the instruction offers that exit (p. 4).
- **No "no gold" condition in the oracle design.** The gold is always present. The paper never measures distractors-only or random-only prompts, so we cannot tell how often the model invents an answer when no answer is there. This is the case we care about most.
- **Relevant documents never isolated.** The category is defined but no experiment adds extra answer-bearing passages.
- **Order inside the mixed prompts.** In `[I, random, retrieved, Q]` the order of the retrieved documents (best rank nearest the query or not) is not stated. For distractors in the oracle setup the rank order is also not stated.
- **Length versus content.** For Wikipedia passages, random and distracting are both 100-word passages, so length is roughly matched. For Reddit and random-word documents the length is not given.
- **Entropy explanation.** "3X increase" (p. 9) with no table, no model named, no link shown between entropy and correctness on a per-query basis. Distracting documents also add tokens and would also raise entropy, so entropy alone cannot explain why random helps and distracting hurts.
- **Different query sets.** Oracle results are on 10K train queries, realistic results on the 2,889 test queries. The two sets of numbers cannot be compared directly.
- **Unreported results.** Base (non-instruct) models are said to behave the same (p. 4) but are not shown. Phi-2 and MPT realistic-setup tables are missing.
- **One task, one dataset.** Short extractive factoid answers from Wikipedia only. No reasoning task, no long answers, no domain text.
- **No limitations section.**

## Open questions the paper leaves

- Does the look-alike harm hold for strong current models and for agents that can check evidence with tools? Our experiment can answer this for the incident domain.
- What happens when no gold document exists at all (distractors only)? Not tested here. This is exactly our "no precedent" and "look-alike only" cases.
- Is the harm from copying wrong content from the distractor, or from attention moving away from the gold? An error analysis could separate the two. In our setting: does the model name the look-alike's fix files?
- Does the random-document gain exist outside small quantized models, or is it an artifact of them? Not our question, but we should not assume the gain when designing our "random ticket" control.
- Does the effect hold when the helpful document does not contain the answer text but only an analogy (same fix location)? Open, and it is our case.
- How similar must a distractor be to hurt? The paper has only two levels (top-ranked vs random). A graded similarity sweep is missing.

## How we can use it

- **Related-work sentence (draft):** "In open-domain question answering, Cuconasu et al. (2024) showed that retrieved passages that are similar to the query but lack the answer reduce LLM accuracy, with a single such passage lowering Llama2 accuracy from 0.56 to 0.43, while unrelated passages did far less harm. Their study always kept the answer passage in the prompt and used short factoid answers; whether look-alike precedents mislead bug localization or incident diagnosis, where a precedent shares only the fix location, has not been tested."
- **Method to borrow:**
  - The four-way document taxonomy, mapped to our domain: gold = true precedent (same fix files / same root cause); relevant = other tickets with the same fix; distracting = look-alike (top-ranked by text similarity, different fix); random = uniformly sampled resolved ticket.
  - The operational definition of a distractor: top-ranked by the retriever and failing the relevance check. This gives hard negatives without human labelling, which is a partial answer to R2.3 (we should still have engineers judge a sample).
  - The sweep design: number of added documents (0, 1, 2, 4, 8 ...) crossed with gold position (near / mid / far), each cell tested against the no-extra-document baseline, plus a closed-book row.
  - Dropping cells that overflow the context instead of truncating.
  - The retriever swap (ADORE, BM25) as a check that the effect does not depend on one retriever.
  - The escalating random control (same corpus, other corpus, random words) to separate content from length.
- **What we must add that they do not have:**
  - Conditions with no gold: "no precedent" (random only or nothing) and "look-alike only". Their design cannot say anything about these.
  - A direct test of look-alike versus random at equal count and position (McNemar or paired bootstrap, with confidence intervals and multiple-comparison correction).
  - Multiple runs or seeds (R3.1, R3.12 in our plan) and stronger models.
  - Error analysis: fraction of wrong answers that copy the look-alike's fix files; abstention rate.
- **What transfers and what does not:**
  - Transfers: the concept of look-alike documents as a separate, measurable category; the design skeleton; the finding that similarity ranking alone does not protect the LLM; position and count as factors to control.
  - Does not transfer directly: their gold passage contains the answer string, so the task is extraction and the gold is sufficient by itself. Our precedent only shares fix files with the new bug; the model must reason by analogy and still locate the code. So a true precedent may help much less than their gold does, and a look-alike can mislead in a stronger way, because it offers a concrete but wrong fix location that looks like usable evidence. Their relevance check (answer string in passage) has no simple equivalent; ours is overlap of fix files, which is graded, not binary. Their accuracy is binary string match; ours is Hit@k / recall over files. Their effect sizes come from small 4-bit models with a low ceiling, so we must not quote the size of the effect as an expectation for our models, only the direction.
  - The "random documents help" result should not be carried over. It is weak in their own tables and tied to these models.
- **Compare with our results:** Report our look-alike harm as (look-alike condition minus random condition) at equal count, next to their equivalent from Tables 1-2 (for example Llama2 near, 8 documents: 0.3748 vs 0.5609, p. 6). State that theirs is with gold present.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (the "when does retrieved memory hurt" question is established in QA but open for incident and bug data, which gives us a clear gap to claim); R2.3 (a published, reproducible way to build hard negatives, and evidence that hard negatives matter for the downstream LLM, not only for retrieval metrics). Small support for R3.1 / R3.12 by contrast: this paper is single-run, and we can do better.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Only an indirect link. The paper has no systems, tracing or performance content. The transferable point is about LLM agents that are given retrieved context: past incident reports, earlier trace analyses or similar-looking log windows that match on surface text but have a different cause can lower diagnosis accuracy more than unrelated context does. Any agent pipeline that retrieves "similar past cases" for trace or log analysis should measure a look-alike condition and not only a relevant-versus-random one.

## To verify

- Proceedings page range for the SIGIR '24 version (not printed in this file; BibTeX `pages` left empty).
- Whether this file is identical to the final ACM version or an arXiv author copy with small differences. It carries the ACM reference block, DOI and ISBN 979-8-4007-0431-4 (p. 1).
- "peaks of 0.24 (-25%)" for one distracting document (p. 5): does not match Table 1, where the largest one-distractor drop is 0.136. Check the PDF and the published version for a typo.
- Tables 4 and 5 (p. 9): the text extraction merges both tables on the same lines. The cell values I give (0.2786, 0.2634, 0.2769, the Falcon base row, the Falcon column header "1, 2, 3, 4, 5, 9") are my best reading and need a check against the PDF. Bold marks for best cells were lost in all tables.
- Table 3 (p. 7): interleaved with Figure 4 text in the extraction. Cell values look consistent with the text (0.1866 to 0.2530 = +35%), but row/column alignment should be confirmed on the PDF.
- Figure 3 (attention heatmap) content is not recoverable from text; only the caption was read.
- Document-type symbols were garbled in extraction (shown as odd glyphs); I mapped them from the definitions in section 4.2.
- Exact procedure for selecting distracting documents in the oracle setup, the order of documents inside mixed prompts, the random-sampling seed, and the Wilcoxon sidedness are not stated in the paper. The released code (github.com/florin-git/The-Power-of-Noise) may answer these.
- All "my calculation" differences in this file (percentage-point drops, look-alike minus random contrasts) are derived by me from Tables 1-3 and should be rechecked before they go into our paper.
- All quotes had word spacing restored by me because the extraction removed spaces; check wording against the PDF.
