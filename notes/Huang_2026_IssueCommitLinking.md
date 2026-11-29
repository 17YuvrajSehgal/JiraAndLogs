# Back to the Basics: issue-commit linking under a realistic distractor setting (EasyLink)

## Citation

- **APA:** Huang, H., Widyasari, R., Zhang, T., Irsan, I. C., Shi, J., Ang, H. W., Liauw, F., Ouh, E. L., Shar, L. K., Kang, H. J., & Lo, D. (2026). Back to the basics: Rethinking issue-commit linking with LLM-assisted retrieval. In *2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE '26)*, April 12-18, 2026, Rio de Janeiro, Brazil. ACM. 13 pages. https://doi.org/10.1145/3744916.3764530
- **In-text:** (Huang et al., 2026)
- **PDF:** `referenced-research-papers/Huang_2026_IssueCommitLinking.pdf`
- **Version:** Published ACM version (the copy has the ACM reference format, DOI and ISBN 979-8-4007-2025-3/26/04 on p. 1). Page numbers in these notes are pages 1-13 of this PDF, not proceedings page numbers.
- **Cite key:** huang2026backtobasics

```bibtex
@inproceedings{huang2026backtobasics,
  author    = {Huang, Huihui and Widyasari, Ratnadira and Zhang, Ting and Irsan, Ivana Clairine and Shi, Jieke and Ang, Han Wei and Liauw, Frank and Ouh, Eng Lieh and Shar, Lwin Khin and Kang, Hong Jin and Lo, David},
  title     = {Back to the Basics: Rethinking Issue-Commit Linking with LLM-Assisted Retrieval},
  booktitle = {2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE '26)},
  year      = {2026},
  address   = {Rio de Janeiro, Brazil},
  publisher = {ACM},
  pages     = {},
  doi       = {10.1145/3744916.3764530}
}
```

Fields left empty or unconfirmed: proceedings page range, track name, arXiv id. See "To verify".

## Why it matters for our paper (2-4 lines)

Our benchmark builds ground truth the same way this paper's datasets do: an issue is linked to a commit when the commit message carries the issue key. This paper is an ICSE 2026 precedent for that practice, and it also shows that the choice of distractors changes which method wins. We can use it in the method section (how we link issues to fix commits), in threats to validity (links are known to be incomplete), and as support for framing (b), the benchmark-validity study. It does NOT give a measured rate of missing or wrong links.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical replication + new evaluation setting + method (EasyLink) |
| Data source | Four earlier datasets: Zhang et al. [72] (EALink), Dong et al. [14], Lin et al. [31], Mazrae et al. [36]; commits re-fetched from cloned GitHub repositories (p. 3-4) |
| Scope (country, system, domain) | 20 open-source projects; issue-commit link recovery (software traceability) |
| Period | "over a span of 20 years" (p. 3); exact dates not given |
| Sample size (N, unit) | 9,319 issues, 20 projects; on average 1,530 false links per issue (p. 2, p. 5 Table 1) |
| Main method | RDS: all non-fix commits in the one year after issue creation are distractors. EasyLink: MiniLM embeddings + FAISS retrieval, then GPT-4o reranks the top 10 (p. 4-6) |
| Evaluation (metric, baseline) | P@1 (= Hit@1), P@10, Hit@10, Recall@10, MRR, NDCG@1, NDCG@10; baselines EALink, VSM, ReLink (p. 7, p. 9) |
| Main finding (one line, with number) | Under RDS, EALink P@1 falls from 32.52% to 14.43%; plain VSM gets 46.59%, a vector database 61.57%, EasyLink 75.03% (p. 7 Table 2, p. 8 Table 4) |

## Section-by-section notes

Note on quotes: the text extraction lost many spaces. I restored the spaces in quotes. The words are unchanged.

### Abstract (p. 1)

- Issue-commit linking connects an issue to the commits that fix it.
- Earlier evaluations test whether a tool can tell the true link from "plausible but false links". The authors say these evaluations ignore one fact: a repository with more commits has more plausible wrong commits.
- They propose the Realistic Distribution Setting (RDS) and build a dataset of 20 open-source projects.
- Under RDS the best deep learning method "drops by more than half" and the old IR method VSM beats it.
- EasyLink = vector database retrieval + LLM rerank. Average Precision@1 is 75.03%, "improving over the state-of-the-art by over four times".

### 1. Introduction (p. 1-2)

- Missing links are the motivation. The only statement is qualitative: "Prior studies [3, 53] have revealed that many issue-commit links can be missing during the development of large-scale projects" (p. 1). No rate is given. [3] is Bachmann and Bernstein 2009; [53] is Romo, Capiluppi and Hall 2014.
- Manual recovery is "time-consuming" and "error-prone, even for experienced developers [54]" (p. 1).
- Two problems in earlier evaluations (p. 1):
  1. Unrealistic time window. Some studies [4, 40, 54, 64] only take commits within 7 days. Others [14, 49] need the issue close time, which is not known when the link is missing.
  2. Unrealistic false-link distribution. Some [31, 54] use equal numbers of true and false links. Zhang et al. [72] use a fixed number of false links per issue. Neither follows the real commit volume.
- Their observation: "approximately 97% of fix commits were made within one year from issue creation" (p. 1). So RDS takes the true commit plus all non-fix commits in the one year after issue creation (p. 2).
- Replication first: they reproduce EALink [72] with its original evaluation, then switch to RDS. EALink P@1 falls to 14.43%, below VSM at 46.59% (p. 2).
- EasyLink: stage 1 retrieves similar commits from a vector database, stage 2 asks GPT-4o to rerank (p. 2). P@1 = 75.03%. On EALink's original setup it is "more than 30%" better in P@1 (p. 2).
- Vector database alone: P@1 = 61.57%. The rerank step adds 13.46 points (p. 2).
- Four contributions (p. 2): the RDS dataset idea; the benchmark (9,319 issues, 20 projects, 1,530 false links per issue on average, "the largest in the literature"); the re-evaluation of EALink (on EALink's own six projects, P@1 53.67% falls to 28.05%); EasyLink.
- Replication package is reference [45], a figshare link (p. 2, p. 12).

### 2. Background (p. 2-3)

2.1 Issue-Commit Linking Recovery

- Links are "often incomplete [26]" because manual upkeep is costly (p. 2). [26] is Izadi et al. 2022 (LinkFormer). Again no number.
- Figure 1 (p. 3) is an example from NETBEANS-803. The wrong commit shares more keywords (it mentions nb-javac for jdk-12). The correct commit says "Uptake nb-javac 11 jars for java tests runtime". Point: keyword overlap alone is not enough.
- Earlier method families: rule and feature based [4, 40, 57, 68], and "these heuristics tend to be inadequate [5]" (p. 3); classic ML [29, 36, 49, 63, 64]; deep learning [22, 54, 70]; BERT-based T-BERT [31]; EALink [72], which uses knowledge distillation and multi-task learning.

2.2 Limitations in Evaluation

- Time window: "only 59% of issues had a corresponding fix commit within seven days of their creation" (p. 3). So a 7-day window loses about 41% of true links.
- Close time: in practice the close date is unknown, so using it to pick candidates is not realistic (p. 3).
- False-link distribution: balanced sets [31, 36, 54] are unrealistic. Zhang et al. [72] use "a fixed number of 99 false links per issue" (p. 3).
- A second problem with [72]: its false links come only from commits that are fix commits of other issues in the ground truth. Real use must consider all commits in the period, linked or not (p. 3, Figure 2 on p. 4).
- The one-year commit pool "is at least 80% larger than the constant number of 99 commits" (p. 3). This matches the smallest project in Table 1: Freemarker, 179 false links per issue (my check: 179 / 99 = 1.81).

### 3. Evaluation Dataset Construction Under the Realistic Distribution Setting (p. 3-6)

3.1 Ground Truth Dataset Selection (p. 3-4)

- This is the key passage for us: "These datasets use explicit issue tags (e.g., '#123', 'JIRA-456') in commit messages to construct the true links" (p. 3-4). The authors reuse the same issues and true links. They do not re-check the links.
- Total 9,319 issues (p. 4).
- A "manual check" was done only for missing data fields (comments, diffs, files), which they re-fetched (p. 4). It was not a check of link correctness.
- Projects by source (p. 4):
  - Zhang et al. [72]: Ambari, Calcite, Groovy, Ignite, Isis, Netbeans.
  - Dong et al. [14]: Pig, Maven, Infinispan, Drools, Derby. (Groovy is also there but already counted.)
  - Lin et al. [31]: Pgcli, Flask, Keras.
  - Mazrae et al. [36]: Beam, Flink, Freemarker, Airflow, Arrow, Cassandra (6 of its 12 projects; the other 6 overlap with [72]).

3.2 Preparing Commits (p. 4)

- Clone each GitHub repository, list all commits with `git log`, read metadata with `git show`.
- Stored per commit: id, parent ids, author, committer, commit time, message, changed files, code diffs, committed files.
- EasyLink itself only uses commit id, commit time and commit message (p. 4).

3.3 Constructing False Links (p. 4-6)

- Time-to-fix analysis: about 97% of issues have the ground truth commit within one year of creation; 7 days: 59%; 30 days: 77%; 6 months: 92% (p. 5). They say this matches Rodrigues et al. [51] and Zhang et al. [73]. Both of those are duplicate-bug-report papers, so the fit is loose.
- Rule (Equation 1, p. 5): commit C_j is a candidate for issue I_i if created(I_i) <= committed(C_j) <= created(I_i) + one year.
- Algorithm 1 (p. 4), run per project:
  1. Split the ground truth 4:1 into train and test (p. 5).
  2. Randomly sample up to 1,000 unique issue ids from the test set, as EALink did. Use all if fewer (p. 5).
  3. For each issue, take every commit in the commit pool inside the one-year window that is not the issue's fix commit. Label each pair 0.
  4. Add the true links (label 1).
- Leakage control: "issue tags (e.g., '#123', 'JIRA-456') in the issue and commit text are removed to prevent potential data leakage" (p. 5).
- Result: 1,530 false links per issue on average, minimum 179 (Freemarker), compared with 99 in EALink (p. 5-6).
- "17% of issues were fixed by multiple commits" (p. 6).
- Small wording mismatch: the text says the window is "strictly earlier than one year after" (p. 5) but Equation 1 and Algorithm 1 use <=. Not important in practice.

### 4. The EasyLink Approach (p. 6)

4.1 Vector Database Indexing and Retrieval

- Embed each commit message. Embed issue summary + description together.
- Model: `all-MiniLM-L6-v2` from Sentence-Transformers, 384 dimensions. Reason given: it is the most downloaded and most liked sentence-similarity model on Hugging Face (p. 6). That is a popularity argument, not a tuning result.
- Index and search with FAISS, cosine similarity (p. 6).

4.2 LLM-Assisted Reranking

- Top-k commits (k = 10) go to GPT-4o with the issue text and each commit's id and message. The LLM returns a reranked list of commit ids (p. 6).
- Zero-shot prompt. Output that breaks the format happens "0.1% of the time" and then the initial ranking is kept (p. 6).
- The LLM sees commit messages only, not diffs.

### 5. Experimental Setup (p. 6-7)

- RQ1: how does EALink do under RDS? RQ2: how does EasyLink do on the same data, and how fast? RQ3: effect of embedding model and of k (p. 6).
- Hardware: two Intel Xeon Platinum 8480C, 2.0 TiB memory, one NVIDIA H100 80 GB (p. 6-7).
- LLM: `gpt-4o-2024-11-20`, default settings, temperature 1.0, "sampled once per query" (p. 7).
- Baselines: EALink with its public code and the same hyperparameters; VSM implemented with Gensim (p. 7, footnotes 1-2).
- Metrics (p. 7): P@k, Hit@k, Recall@k, MRR, NDCG@k. "Hit@1 is equivalent to Precision@1" (p. 7). Recall@k is added because earlier link papers left it out.

### 6. Results (p. 7-9)

6.1 RQ1 (p. 7-8)

- Replication on EALink's six projects with 99 false links: P@1 = 53.67%, against 53.90% in the EALink paper (p. 7). So the replication is faithful.
- Same 99-false-link setting on all 20 projects: P@1 = 32.52% (p. 7). So EALink already loses about 21 points just from adding 14 other projects.
- RDS on 20 projects: P@1 = 14.43%, "a decline of 55.63%" (p. 8). Hit@10 goes from near 60% to about 30%.
- RDS on EALink's own six projects: P@1 53.67% to 28.05% (p. 8). My calculation: that is a 47.7% relative drop.
- VSM under RDS: P@1 = 46.59% and better than EALink on every metric (p. 8).

6.2 RQ2 (p. 8-9)

- Original setting (six projects, 99 false links): EasyLink P@1 = 90.04%, vector DB alone 81.83%, EALink 53.67% (p. 8).
- RDS (20 projects): vector DB 61.57%, EasyLink 75.03%, EALink 14.43%. Rerank adds 13.46 points. "a 420.0% increase compared to EALink" (p. 8).
- Statistics: Mann-Whitney U test, p < 0.01, Cohen's D > 0.8 for every metric (p. 8).
- Efficiency (p. 8, Table 5): EALink training 100.68 hours. Test time: EALink 17.78 h, vector DB 2.26 h, EasyLink 14.02 h.
- LLM cost: about 758 input tokens and 266 output tokens per issue, "an estimated cost of only $0.009 per issue" with GPT-4o (p. 9). My calculation: about $84 for all 9,319 issues.

6.3 RQ3 (p. 9)

- Embedding models: MPNet (`all-mpnet-base-v2`) gives 62.73% P@1 against 61.57% for MiniLM. OpenAI `text-embedding-ada-002` gives 70.10% but needs 28.72 h (p. 9).
- k = 5, 10, 15, 20: bigger k gives a little more P@1 and NDCG@1 but much more time and tokens. They keep k = 10 (p. 9). The exact values are only in Figure 4, which I could not read.

### 7. Discussion (p. 9-10)

7.1 Revisiting Classical Baselines (p. 9)

- ReLink [68] on the RDS data: 10.92% precision, 12.59% recall, 10.79% F1. EasyLink (top-1 as the predicted link): 75.03% precision, 50.75% recall, 58.75% F1.
- The authors admit ReLink "relies on explicit issue tags in commit messages (removed in our setup)" (p. 9). So ReLink was run without its main signal. This comparison is not fair to ReLink.

7.2 Lessons learned and Implications (p. 9-10)

- "evaluation should match practice": results depend strongly on the evaluation setup.
- "IR techniques are strong baselines": VSM was effective. They tie this to the "Easy over hard" principle of Fu and Menzies [18].
- "updating baselines": papers still compare against VSM, LDA, LSI only. Off-the-shelf FAISS with a sentence embedding already does well. New methods should be compared with up-to-date IR baselines.
- "effectiveness of LLMs in retrieval refinement": adding the LLM rerank to EALink lifts its P@1 from 14.43% to 26.04% (p. 10, Table 7).

7.3 Threats to Validity (p. 10)

- Internal: they replicated EALink before extending, so "threats to internal validity are minimal".
- Construct: standard metrics, so "minimal".
- External: largest benchmark; experiments repeated five times; "the average results exhibit standard deviations below 1%" (p. 10).
- Nothing is said about the quality of the tag-based true links, about unlabeled true fixes among the false links, or about the LLM having seen these public repositories in training.

### 8. Related Work (p. 10-11)

- Traceability link recovery with IR [7, 16, 21, 33, 43, 71] and with LLMs [19, 52].
- Traditional issue-commit linking: Bachmann et al. [4], ReLink [68], Nguyen et al. [40], Schermann et al. [57]. "These methods often miss links [5]" (p. 10). [5] is Bird et al. 2009, "Fair and balanced?: bias in bug-fix datasets".
- ML: RCLinker [29], FRLink [64], PULink [63], Rath et al. [49], Mazrae et al. [36], Dong et al. [14].
- Deep learning: DeepLink [54], Xie et al. [70], T-BERT [31], Zhu et al. [74], EALink [72].
- They call this "the first replication study of issue-commit linkers" (p. 11).

### 9. Conclusion and Future Work (p. 11)

- Repeats the main numbers: 9,319 issues, 20 projects, 1,530 false links per issue.
- Future work: apply EasyLink to other traceability tasks (features to implementation, requirements to code changes). Section 7.2 also names prompt optimization and domain fine-tuning (p. 10).
- No appendices.

## Tables and figures explained

**Table 1 (p. 5): benchmark statistics.** Columns: project, total commits in the repository, unique issue ids in the evaluation set, average false links per issue.

| Project | Source | #Commits | #Issues | Avg false links per issue |
| --- | --- | --- | --- | --- |
| Ambari | [72] | 24809 | 1000 | 3978.26 |
| Calcite | [72] | 5889 | 551 | 516.31 |
| Groovy | [72] | 20862 | 1000 | 1064.79 |
| Ignite | [72] | 28869 | 1000 | 2611.81 |
| Isis | [72] | 24945 | 652 | 1265.91 |
| Netbeans | [72] | 10501 | 159 | 1279.68 |
| Derby | [14] | 8040 | 43 | 363.93 |
| Drools | [14] | 16585 | 182 | 630.74 |
| Infinispan | [14] | 17078 | 399 | 1110.68 |
| Maven | [14] | 14685 | 61 | 377.15 |
| Pig | [14] | 3675 | 45 | 197.44 |
| Flask | [31] | 5353 | 151 | 357.88 |
| Keras | [31] | 11248 | 111 | 454.23 |
| Pgcli | [31] | 2364 | 105 | 356.92 |
| Airflow | [36] | 27123 | 961 | 1882.61 |
| Arrow | [36] | 16947 | 1000 | 2058.99 |
| Beam | [36] | 43595 | 865 | 6096.72 |
| Cassandra | [36] | 29867 | 25 | 2560.84 |
| Flink | [36] | 35767 | 1000 | 3251.68 |
| Freemarker | [36] | 2492 | 9 | 179.00 |

What it means:
- My check: the issue column sums to exactly 9,319. So the "9,319 issues" is the sampled test set (20% split, capped at 1,000 per project), not the full ground truth of the four source datasets.
- My check: the plain mean of the 20 per-project averages is 1,529.8. So "1,530 false links per issue" is a mean over projects, not over issues. Weighted by issues it would be higher, because the big projects have 1,000 issues each.
- Project sizes are very uneven. Freemarker has 9 issues, Cassandra 25, Derby 43, Pig 45, Maven 61. All headline results are "averaged over 20 projects", so 9 Freemarker issues count as much as 1,000 Ambari issues.
- The distractor pool ranges from 179 to about 6,097 per issue. That is 2 to 60 times the 99 used before.

**Table 2 (p. 7): EALink, 20 projects, 99 false links versus RDS.** All values in %.

| Metric | False links = 99 | RDS | Relative change |
| --- | --- | --- | --- |
| P@1 (Hit@1) | 32.52 | 14.43 | -55.63% |
| P@10 | 7.08 | 3.64 | -48.59% |
| Hit@10 | 59.46 | 30.76 | -48.27% |
| Recall@10 | 56.68 | 28.06 | -50.49% |
| MRR | 41.16 | 20.21 | -50.90% |
| NDCG@1 | 20.52 | 9.10 | -55.65% |
| NDCG@10 | 30.84 | 15.52 | -49.67% |

What it means: with realistic distractors EALink puts the right commit first for about 1 issue in 7, instead of 1 in 3. Its top-10 list holds a correct commit for 31% of issues instead of 59%. The percentages in brackets are relative drops, not percentage points (in points P@1 loses 18.09).

**Table 3 (p. 8): original setting, six EALink projects, 99 false links.** All values in %. Extraction merged two columns in some rows; I split them and checked each row against the printed improvement.

| Metric | EALink | Vector DB | EasyLink | EasyLink vs EALink |
| --- | --- | --- | --- | --- |
| P@1 (Hit@1) | 53.67 | 81.83 | 90.04 | +67.77% |
| P@10 | 8.94 | 11.14 | 11.14 | +24.61% |
| Hit@10 | 72.56 | 92.89 | 92.89 | +28.02% |
| Recall@10 | 69.03 | 89.93 | 89.93 | +30.28% |
| MRR | 60.13 | 85.87 | 91.38 | +51.97% |
| NDCG@1 | 33.86 | 51.63 | 56.81 | +67.78% |
| NDCG@10 | 41.33 | 56.31 | 58.07 | +40.50% |

What it means: even in EALink's own easy setting, an untrained sentence embedding + FAISS beats the trained model by 28 points of P@1. So the old benchmark was not only too easy, it also hid that a training-free baseline was better.

**Table 4 (p. 8): RDS, 20 projects.** All values in %.

| Metric | EALink | VSM | Vector DB | EasyLink | EasyLink vs EALink |
| --- | --- | --- | --- | --- | --- |
| P@1 (Hit@1) | 14.43 | 46.59 | 61.57 | 75.03 | +420.0% |
| P@10 | 3.64 | 8.70 | 10.09 | 10.09 | +177.2% |
| Hit@10 | 30.76 | 70.94 | 83.38 | 83.38 | +171.1% |
| Recall@10 | 28.06 | 67.22 | 78.84 | 78.84 | +181.0% |
| MRR | 20.21 | 55.10 | 69.21 | 78.52 | +288.5% |
| NDCG@1 | 9.10 | 29.39 | 38.85 | 46.86 | +415.0% |
| NDCG@10 | 15.52 | 39.45 | 47.98 | 51.08 | +229.1% |

What it means:
- Order of methods: EasyLink > vector DB > VSM > EALink. The two training-free methods beat the trained model by 32 and 47 points of P@1.
- "+420%" means 5.2 times EALink's value. The abstract's "over four times" is the size of the increase.
- P@10, Hit@10 and Recall@10 are equal for vector DB and EasyLink because the rerank only reorders the same 10 commits (table note, p. 8).
- Hit@10 = 83.38% is the ceiling for the rerank step. For 16.6% of issues the fix commit is not in the top 10, so the LLM can never find it.
- P@10 near 10% is close to its maximum. Most issues have one fix commit, so a perfect top-10 list scores 0.1. P@10 is not a useful metric here.
- My check: in every table NDCG@1 is P@1 multiplied by about 0.631, which is 1/log2(3) (for example 75.03 x 0.631 = 47.3, table says 46.86; 14.43 x 0.631 = 9.10). With binary relevance a standard NDCG@1 equals P@1. So the NDCG here has a shifted discount or is not normalized as Equation 8 says. NDCG@1 adds no information beyond P@1.

**Table 5 (p. 8): time cost.**

| | EALink | Vector DB | EasyLink |
| --- | --- | --- | --- |
| Train (total / per link) | 100.68 h / 4.39 s | N/A | N/A |
| Test (total / per issue) | 17.78 h / 6.87 s | 2.26 h / 0.87 s | 14.02 h / 5.42 s |

What it means: the vector DB needs no training and is about 8 times faster at test time than EALink. EasyLink is slower than the vector DB because of the API call (about 4.5 s more per issue) but still faster than EALink. These are wall-clock times on one machine; the API time depends on OpenAI latency. My check: per-issue times multiplied by 9,319 match the totals.

**Table 6 (p. 9): embedding model for the vector DB, RDS, 20 projects.**

| Metric | MiniLM | MPNet | OpenAI ada-002 |
| --- | --- | --- | --- |
| P@1 (Hit@1) | 61.57 | 62.73 | 70.10 |
| P@10 | 10.09 | 10.18 | 10.62 |
| Hit@10 | 83.38 | 83.00 | 87.08 |
| Recall@10 | 78.84 | 78.40 | 82.91 |
| MRR | 69.21 | 70.39 | 76.51 |
| NDCG@1 | 38.85 | 39.58 | 44.22 |
| NDCG@10 | 47.98 | 48.32 | 51.56 |
| Test time | 2.26 h | 3.22 h | 28.72 h |
| Model size | 22.7M params | 109M params | cloud |

What it means: the two small local models are equal within about 1 point. The OpenAI embedding adds 8.53 points of P@1 with no LLM rerank, which is more than half of what the GPT-4o rerank adds (13.46). The paper does not test OpenAI embedding + rerank together. The text says OpenAI is "approximately 11 times longer" than MiniLM (p. 9); 28.72 / 2.26 is 12.7.

**Table 7 (p. 10): EALink with the LLM rerank added, RDS, 20 projects.**

| Metric | EALink | EALink + LLM | Improvement |
| --- | --- | --- | --- |
| P@1 (Hit@1) | 14.43 | 26.04 | +80.45% |
| MRR | 20.21 | 28.55 | +41.26% |
| NDCG@1 | 9.10 | 16.96 | +86.37% |
| NDCG@10 | 15.52 | 18.79 | +21.07% |

P@10 (3.64), Hit@10 (30.76) and Recall@10 (28.06) do not change. What it means: the rerank helps any first stage, but it cannot fix a weak one. EALink's top 10 holds the fix for only 30.76% of issues, so 26.04% P@1 means the LLM picks the right one in most cases where it is available.

**Figure 1 (p. 3):** the NETBEANS-803 example. Text is recoverable and described in Section 2.1 above.

**Figure 2 (p. 4):** only the caption is recoverable. C1, C2 are the fix commits of issue I1. C3, C4 are fix commits of other issues (the only distractors in earlier work). Ca-Cd are other commits in the repository that are in no true link; the caption says "they are ensured not to be the fix commit of I1".

**Figure 3 (p. 5):** overview of EasyLink (two steps). The picture and the exact prompt text are not recoverable.

**Figure 4 (p. 10):** effect of k (5, 10, 15, 20) on P@1, MRR, NDCG@1 and test time. Values not recoverable from the text.

## Key findings to cite (with page numbers)

- The four source datasets build true links from "explicit issue tags (e.g., '#123', 'JIRA-456') in commit messages" and this paper reuses them unchanged (p. 3-4).
- Links are known to be incomplete, but only qualitatively: "many issue-commit links can be missing" [3, 53] (p. 1); "often incomplete [26]" (p. 2); traditional methods "often miss links [5]" (p. 10). No missing-link rate and no wrong-link rate is reported or quoted anywhere in the paper.
- Time from issue creation to fix commit: 59% within 7 days, 77% within 30 days, 92% within 6 months, about 97% within one year (p. 5).
- 17% of issues are fixed by more than one commit (p. 6).
- RDS distractors: all non-fix commits committed between issue creation and one year later (p. 5, Equation 1). Average 1,530 per issue, minimum 179, against a fixed 99 in EALink (p. 5-6).
- EALink P@1, 20 projects: 32.52% with 99 false links, 14.43% under RDS, a 55.63% relative drop (p. 7, Table 2). On its own six projects: 53.67% to 28.05% (p. 8).
- Under RDS: VSM 46.59%, vector DB (MiniLM + FAISS) 61.57%, EasyLink 75.03% P@1 (p. 8, Table 4).
- LLM rerank of the top 10 adds 13.46 points of P@1 and costs about $0.009 per issue (758 input, 266 output tokens) (p. 8-9).
- EALink needs 100.68 h of training; the vector DB needs none and tests in 2.26 h against 17.78 h (p. 8, Table 5).
- Issue tags are removed from issue and commit text before evaluation to avoid leakage (p. 5).
- Five repetitions, standard deviations below 1% on all metrics (p. 10).

## Quotable sentences

> "Prior studies [3, 53] have revealed that many issue-commit links can be missing during the development of large-scale projects." (p. 1)

> "Due to the high cost of manually maintaining these links, they are often incomplete [26], highlighting the need for automated methods." (p. 2)

> "These datasets use explicit issue tags (e.g., '#123', 'JIRA-456') in commit messages to construct the true links." (p. 3-4)

> "From our preliminary analysis of selected projects, we found that only 59% of issues had a corresponding fix commit within seven days of their creation." (p. 3)

> "Following prior work [54, 72], issue tags (e.g., '#123', 'JIRA-456') in the issue and commit text are removed to prevent potential data leakage." (p. 5)

> "Our results suggest that the performance of issue-commit linking approaches is sensitive to their evaluation setups, which emphasizes the importance of the evaluation of proposed techniques to reflect the conditions under real-world practices." (p. 9)

> "practitioners may find that the use of simple and fast approaches match the performance of more complex approaches." (p. 9)

> "We call for the need for newly proposed methods to be evaluated with baselines that are continuously updated to accurately measure real progress." (p. 10)

## Methodology weaknesses and things glossed over

- True links are never validated. They come from issue keys in commit messages and are reused as is. No sample was checked by hand. The paper's realism claim covers the false links only.
- Tag-linked pairs are a biased sample of all issue-commit pairs. The task exists to recover links where the developer did NOT write the key, but every test case is one where the developer did. Developers who write the key often also copy the issue title into the commit message (common in Apache projects). After the key is removed the rest of the text can still match the issue almost word for word. This would make text similarity look stronger than it is on truly missing links, and it could explain why VSM and embeddings win. The paper cites Bird et al. [5] on bias in bug-fix datasets but does not discuss this. (This is my reading, not a result in the paper.)
- False links may contain real fixes. Every commit in the window that lacks the issue's key is labeled 0. An untagged commit that also fixes the issue (follow-up fix, backport, cherry-pick, revert and re-apply) becomes a false link. Figure 2's caption says such commits "are ensured not to be the fix commit" (p. 4) but no procedure is given. Since the paper itself says links are often missing, some label noise is certain.
- The 59% / 77% / 92% / 97% time-to-fix numbers are computed on tag-linked issues only. Issues whose fix was never tagged might take longer.
- The window starts at issue creation. A fix committed before the issue was filed can never be a candidate distractor, and this case is not discussed.
- The 99-vs-RDS comparison changes two things at once: the number of distractors and their kind (random fix commits of other issues, any date, versus all commits in the following year). The paper cannot say which one causes the drop.
- The "drop under RDS" is measured cleanly only for EALink. Vector DB and EasyLink are reported on 6 projects for the 99 setting and on 20 projects for RDS, so their drop cannot be computed on the same population. VSM is reported under RDS only.
- EALink was trained with its original code on a balanced set (p. 7) and then tested under RDS. It was not retrained or tuned for the new distribution. Part of its drop may be a train-test mismatch.
- Inputs differ between methods. EALink uses code; EasyLink uses commit messages only. Results say nothing about commits with poor messages.
- Macro-averaging over 20 projects with 9 to 1,000 issues each. No per-project table is given, so we cannot see whether the result holds on each project or is driven by a few.
- "1,530 false links per issue" is the mean of project means (my check), not a per-issue mean.
- NDCG values do not behave like standard NDCG (NDCG@1 = 0.631 x P@1). Not explained.
- LLM run with temperature 1.0 and one sample per query. They report five repetitions with SD below 1%, but it is not clear whether all five include new LLM calls or which parts were repeated.
- Possible training-data leakage: GPT-4o may have seen these public repositories and their commit-issue pairs. Not mentioned in threats.
- ReLink comparison is not fair: its main signal (issue tags) was removed, and its set-level output was compared with EasyLink's top-1. EasyLink's recall of 50.75% in that comparison is not explained.
- Significance tests (Mann-Whitney U, Cohen's D) are reported without saying what the unit is (issues or projects).
- Threats to validity are all called "minimal". Label quality, the tag bias and LLM leakage are missing.
- The replication package is a figshare private-share link [45]; a permanent DOI is not given in this copy.

## Open questions the paper leaves

- How many true fix commits have no issue key (recall of tag-based links), and how many tagged commits are not real fixes (precision)? The paper gives no number. Our own data could give one: we have 18,661 of 70,999 eligible issues (26.3%, my calculation) with no key-in-subject commit. A hand-checked sample of those would be a direct measurement.
- Does a retriever that does well on tag-linked pairs also find untagged fixes? Needs a hand-labeled set of untagged links. We could build a small one.
- How much of VSM's and the embedding's success comes from commit messages that copy the issue title? A simple test is to remove pairs with high title overlap and re-score. Not done here.
- Does the method ranking hold per project, and per issue tracker (Jira vs GitHub)? No per-project results.
- What is the separate effect of distractor count versus distractor kind? A 2x2 design (99 vs all, linked-only vs all commits) would answer it. This is the same design question we face for hard negatives in incident retrieval.
- Would using diffs or changed file paths help when messages are short? Not tested.
- Does a stronger embedding plus rerank beat EasyLink? Table 6 hints yes but the combination is not run.

## How we can use it

- **Related-work sentence (draft):** "Issue-to-commit ground truth is commonly built from issue keys written in commit messages; recent benchmarks for link recovery still rely on this heuristic and acknowledge that such links are often incomplete (Huang et al., 2026). The same study shows that method rankings change when distractors follow the real commit history: a trained state-of-the-art linker loses more than half of its Precision@1 and falls below a plain VSM baseline (Huang et al., 2026)."
- **Method to borrow:**
  - Distractor rule: all commits between issue creation and one year later, instead of a fixed number. For our retrieval evaluation the analogue is "all past incidents that were visible at query time", not a fixed-size negative sample.
  - Report the easy setting and the realistic setting side by side on the same instances (they did this only for EALink; we should do it for every method).
  - Time-to-fix sanity check: compute the share of our linked issues with a fix commit within 7 days / 30 days / 6 months / 1 year and compare with 59 / 77 / 92 / 97% (p. 5). A large gap would flag a linking problem.
  - Multi-commit share: compare our 1-10 commit distribution with their 17% multi-commit issues (p. 6).
  - Recall audit of our own links: for a sample of the 18,661 unlinked issues, run an EasyLink-style retriever (MiniLM + FAISS over commits in the year after creation, optional LLM rerank at about $0.009 per issue) and hand-check the top hits. This gives a lower bound on how many untagged fixes exist.
- **Compare with our results:** no direct number to compare. Their task is issue to commit; ours is incident to past incident and issue to changed files. What transfers is the pattern: simple IR and off-the-shelf embeddings beat a trained model once distractors are realistic.
- **What it implies for a key-in-subject benchmark (my reading):**
  - Precision is probably high, but this paper gives no evidence for that. It only assumes it. We need our own hand-checked sample to claim it.
  - Recall is incomplete. The paper says so in words and cites [3], [53], [26], [5], but gives no rate. For a number we must read those sources directly, first Bachmann et al. 2010 [4] ("The missing links") and Bird et al. 2009 [5].
  - Our stricter rule (key in the subject line only) will miss commits that put the key in the body. This paper's sources match the key anywhere in the message.
  - The issues with no fix commit found are not random, so dropping them can bias the benchmark toward well-documented fixes. We should describe the benchmark as "issues with at least one explicitly tagged fix commit" and report the 26.3% exclusion.
  - Changed files as ground truth inherit link noise: a missed second commit means missed files (lower recall ceiling for a perfect localizer), and a tagged non-fix commit (refactor, test-only, version bump) adds wrong files.
- **Weakness or reviewer comment of ours it helps fix:** R3.13 (replicability: we can state the linking rule exactly and cite this as common practice, and state the known incompleteness). R1.1 (usefulness: shows that a retrieved item can look similar and still be wrong, Figure 1 on p. 3, so top-1 similarity is not usefulness). Also supports framing (b), and is relevant to R2.3 (how negatives are chosen changes conclusions).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no tracing, logs, metrics or performance content. One indirect link: any dataset of performance issues with fix commits (for example performance-fix PRs checked with perf or eBPF) is usually built with the same key-in-message linking, so the same warning about incomplete links applies.

## To verify

- Track at ICSE 2026: the PDF only says "2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE '26)". Track name is not printed.
- Proceedings page range: not in the PDF ("13 pages" only).
- arXiv id 2507.09199 from the search metadata: not printed in this copy. Not verified.
- Which issue tracker each project uses is NOT stated in the paper. From my own knowledge (not from the paper): Ambari, Calcite, Groovy, Ignite, Isis, Netbeans, Derby, Maven, Pig, Beam, Flink, Freemarker, Airflow, Arrow and Cassandra are Apache projects (15 of 20) and most used Apache Jira in the dataset period; Drools and Infinispan used Red Hat Jira; Flask, Keras and Pgcli use GitHub issues. Figure 1 shows a Jira key (NETBEANS-803) (p. 3). Check each project and the overlap with our own project list. Kafka is not in the benchmark.
- Missing-link and wrong-link rates: none in this paper. The original sources to read are [3] Bachmann and Bernstein 2009 (IWPSE-Evol), [4] Bachmann et al. 2010 (FSE, "The missing links"), [5] Bird et al. 2009 (ESEC/FSE, "Fair and balanced?"), [53] Romo et al. 2014 (OpenSym), [26] Izadi et al. 2022 (LinkFormer, arXiv), [49] Rath et al. 2018 (ICSE, "Traceability in the wild").
- Figure 4 values (P@1, MRR, NDCG@1 and test time for k = 5, 10, 15, 20) and the Figure 3 prompt text are not recoverable from the text extraction. Check the PDF.
- Table 3 and Table 4 were printed side by side and some cells were merged in extraction. I split them and every row matches the printed improvement percentage, but check against the PDF before citing a cell.
- p. 1 says "97% of fix commits" and p. 5 says "97% of all issues". Unit is unclear.
- "9,319 issues" equals the sum of the per-project evaluation samples in Table 1 (my sum). The size of the full ground truth before the 4:1 split and the 1,000 cap is not given.
- The NDCG@1 = 0.631 x P@1 pattern is my calculation. Check the replication code for the NDCG definition.
- Whether the five repetitions include fresh GPT-4o calls is not stated.
