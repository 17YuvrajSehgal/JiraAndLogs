# LLM-as-a-Judge in software engineering: literature review and roadmap (He et al.)

## Citation

- **APA:** He, J., Shi, J., Zhuo, T. Y., Treude, C., Sun, J., Xing, Z., Du, X., & Lo, D. ({year: to verify}). From Code to Courtroom: LLMs as the New Software Judges. {venue, volume, pages, DOI: to verify}
- **In-text:** (He et al., {year to verify})
- **PDF:** `referenced-research-papers/He_2026_LLMJudgeSESurvey.pdf`
- **Version:** Preprint / submitted manuscript. The page footer says "Manuscript submitted to ACM" (p. 1) and the last line says "Received 20 February 2025; revised ; accepted" (p. 27). Page numbers here (1-27) are the preprint's and will differ from any published version.
- **Cite key:** he2026llmjudgese

```bibtex
@article{he2026llmjudgese,
  author  = {He, Junda and Shi, Jieke and Zhuo, Terry Yue and Treude, Christoph and Sun, Jiamou and Xing, Zhenchang and Du, Xiaoning and Lo, David},
  title   = {From Code to Courtroom: {LLMs} as the New Software Judges},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Title and authors above are copied from page 1 of the file. Journal, year, volume, pages and DOI are NOT printed in this file and are left empty. See "To verify".

## Why it matters for our paper (2-4 lines)

It is an SE-specific review of 42 LLM-as-a-Judge studies. It gives us (1) citable statements that LLM judges in SE are normally checked against human judgment and that this checking is still weak, and (2) a list of what a careful judge validation should report. We use it in the method section (how we validate our judge against 2-3 lab raters) and in threats to validity. It also shows a gap: none of the 42 studies uses an LLM judge for relevance or usefulness of retrieved incidents, issues or bug reports.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Review (systematic literature review) plus vision / roadmap paper ("SE 2030" paper, p. 1) |
| Data source | DBLP title search, then backward and forward snowballing with Google Scholar (pp. 4-5) |
| Scope (country, system, domain) | Software engineering tasks that use an LLM as evaluator |
| Period | Papers from 2023 to August 2025. Search on 7 Aug 2025, snowballing 7-12 Aug 2025 (p. 5) |
| Sample size (N, unit) | 42 primary studies: 1 in 2023, 15 in 2024, 26 in 2025 up to August (pp. 5-6) |
| Main method | Inclusion/exclusion criteria, quality assessment by the first three authors, then a narrative grouping by SE activity (pp. 4-6) |
| Evaluation (metric, baseline) | None. No meta-analysis. No table of how each study validated its judge |
| Main finding (one line, with number) | 27 of the 42 studies judge generated code; only 1 touches bug reports; human-alignment checks rely on "only a few hundred samples" (pp. 7, 15) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: LLMs produce many software artifacts, and there is no scalable, reliable way to evaluate them. Human evaluation is costly. Metrics like BLEU need references and miss "readability and usefulness".
- LLM-as-a-Judge (LLM-J) is offered as the middle path.
- The paper is a "forward-looking SE 2030 paper". It gives a literature review, limitations, and a roadmap. The authors say it is "not intended to be a definitive guide".

### 1. Introduction (pp. 1-3)

- Human evaluation is called "the ideal approach" but has practical problems. A survey of SE researchers found 84% agree human evaluation is problematic (time, need for practical knowledge, cost) (p. 2). This number comes from reference [8], Buse et al. 2011, so it is old and not about LLM output.
- Human raters also get tired, which lowers quality (p. 2, citing [40]).
- Traditional metrics "frequently misalign with human judgment" (p. 2).
- Why LLMs could judge: coding ability, reasoning ability, RLHF training, no fatigue (p. 2).
- Three contributions: review of 42 studies, analysis of limitations, vision and roadmap (p. 3).

### 2. Definition of LLM-as-a-Judge (pp. 3-4)

- Formal form: E(T, C, X, R) -> (Y, E, F) (p. 3).
- Inputs: T = evaluation type (point-wise, pair-wise, list-wise). C = criteria (correctness, helpfulness, readability). X = item being judged. R = optional reference.
- Outputs: Y = result (graded score, rank order, or best choice). E = optional explanation. F = optional feedback.
- Meaning for us: our retrieval-relevance judge would be point-wise (one retrieved ticket at a time), graded, with criterion "relevance/usefulness", and reference-free or reference-based depending on whether we show ground truth. We can describe our judge with this vocabulary.

### 3. Review Methodology (pp. 4-6)

- Scope: must be SE and must use the LLM-as-a-Judge paradigm (p. 4).
- Inclusion: English, full text accessible, uses LLM-J on one or more SE tasks. Exclusion: under 5 pages, duplicates or minor extensions, books/keynotes/theses/tool demos, surveys, non-SE, and papers with no experiments that only mention LLM-J in future work (p. 4).
- Source: DBLP only. They justify this by saying DBLP covers IEEE Xplore and ACM DL and indexes arXiv (p. 4).
- Search string: ((Agent OR LLM OR "Large Language Model") AND (Judg* OR Evaluat*)) AND (Code OR Coding OR Program* OR Software OR API OR Bug OR Test). "we conduct 42 searches on DBLP on August 7th, 2025" (p. 5).
- The keyword search "was limited to paper titles". Snowballing (backward via reference lists, forward via Google Scholar) from 7 to 12 August 2025 "until saturation" (p. 5).
- Quality assessment: the text says "five Quality Assessment Criteria (QAC)" but then lists only three: QAC1 Research Contribution, QAC2 Methodological Clarity and Reproducibility, QAC3 Experimental Rigor (p. 5). The first three authors applied the checklist independently and resolved disagreements by discussion (p. 5).
- Result: 42 publications. 1 in 2023, 15 in 2024, 26 in 2025 by August (pp. 5-6). For published papers they use the acceptance year, not the arXiv year (p. 6).

### 4. Literature Review (pp. 6-14)

Four groups: requirements engineering, coding assistance, software maintenance, quality assurance (p. 6).

**4.1 Requirements Engineering (pp. 6-8)**
- Lubos et al. [55]: Llama 2 (70B) rates requirements against ISO 29148 on nine quality characteristics. Reported to find "most quality flaws" with "reliable explanations" (p. 7). No number given.
- Ahmed et al. [1]: binary judgment of whether a requirement sentence has a causal link (p. 7).
- Reinpold et al. [70]: GPT-4o and Claude 3.5 Sonnet check whether a system specification fulfils its requirements (p. 7).
- Quattrocchi et al. [69]: ten LLMs rate user stories on five criteria (p. 8).

**4.2 Coding Assistant (pp. 8-12)**
- Generated code is the biggest use. LLM-J is execution-free, reference-free and multi-facet (p. 8).
- Criteria are grouped into Code Functionality (functional correctness, fault tolerance) and Code Quality (efficiency, helpfulness, readability, style, reference similarity, minor anomalies) (pp. 8-10).
- Warning result: Crupi et al. [11] "found that even powerful models like GPT-4-turbo frequently misjudge code correctness" (p. 10).
- Methods to improve the judge: structured prompting (ICE-Score [127], CodeJudge [83]); decomposition and multi-step reasoning (HuCoSC [100], Vo et al. [84], MCTS-Judge [90]); agentic judges with tools (Agent-as-a-Judge [126], CodeVisionary [88]); multiple judges (SWE-Judge [123], AIME [63]); small distilled or fine-tuned judges (CODE-DITING [104], FLAMe [85]) (pp. 10-11).
- Findeis et al. [20]: giving the judge a code execution tool raised agreement with ground truth "from below 42% to approximately 72%" (p. 10). Meaning: a plain LLM judge was worse than a coin flip at telling correct from incorrect Python on that set, and tools added about 30 points. This is agreement with ground truth, not with humans.
- FLAMe [85]: trained on "over 5.3 million human judgments across 102 diverse quality assessment tasks"; re-ranking 10 samples raised CodeGen-16B Pass@1 from 21.2% to 31.1% on HumanEval (p. 11). About +10 points absolute from judge-based selection alone.
- Zhou et al. [125]: generic natural-language critiques from judges were "largely ineffective" for code refinement (p. 11).
- Code summary: judges align "more closely with human judgment than traditional metrics" per [1, 11, 97, 123]; Crupi et al. [11] found GPT-4 has "moderate to high agreement with human evaluators, especially when assessing content adequacy" (p. 11). No coefficient given in the survey.
- CODERPE [97] uses personas (code reviewer, author, system analyst) (p. 12).
- Translated code: Wang et al. [87] report Pearson 0.81 with human scores on CodeTransOcean, against 0.34 for the best traditional metric ChrF++ (p. 12). Meaning: for translation the judge tracks humans far better than a lexical metric.
- Answers to software questions: Zheng et al. [119] report GPT-4 "achieving over 80% agreement, which is comparable to inter-human agreement" (p. 12). Xie et al. [99] weight "Critical", "Supporting" and "Trivial" facts for Databricks documentation answers, "improving the human alignment rate by an average of 6%" (p. 12).

**4.3 Quality Assurance (pp. 12-13)**
- Bug report: Kumar et al. [40] found GPT-4o "consistently matched or exceeded human accuracy in selecting the most accurate titles and summaries for bug reports". Human raters got tired and lost accuracy; the LLM stayed stable (p. 12). This is about judging generated titles and summaries of bug reports, NOT relevance of a retrieved bug report.
- Tests: LLM4VV [79] judges compiler test suites for OpenMP and OpenACC with compiler output and run results given to the judge. RUM [89] sends objective checks to rules and subjective checks (readability, coverage) to the LLM, "achieving a high correlation with human expert scores" (p. 13). No number given.
- Vulnerability explanation: R2Vul [92] uses the judge to check whether explanations are consistent, detailed and clear, instead of making the vulnerability call itself (p. 13).

**4.4 Maintenance (pp. 13-14)**
- Commit messages: Zeng et al. [113], GPT-4 with Chain-of-Thought plus few-shot reaches "evaluation performance comparable to human experts" and beats BLEU/ROUGE. They also checked "reproducibility and robustness" of the judge and found them "acceptable" (p. 13).
- Code patches: Yadavally et al. [101] predict whether a patch passes unseen tests without running it. Ahmed et al. [1] judge patches for static-analysis warnings. Li et al. [46] (CleanVul) use LLM heuristics to find security-related patches for dataset building. SWE-Judge [123] is an ensemble metric (pp. 13-14).

### 5. The Road Ahead (pp. 14-21)

Roadmap (pp. 14-15): two short-term goals (benchmarks with a "nuanced evaluation protocol"; large empirical studies and bias analysis) and three long-term tracks (internal intelligence, external insights, robust and secure judges).

**5.1 Benchmarks and evaluation frameworks (pp. 15-19)**

- Limitation 1, lack of large human-annotated benchmarks. Studies "typically assess the alignment between LLM-as-a-Judge and human judgment" (p. 15). But they rely on "small-scale datasets to measure human alignment [87, 97], often comprising only a few hundred samples" (p. 15). Examples: Wang et al. [87] used 450 samples over three tasks; Ahmed et al. [1] used 420 samples for code summarization (p. 15); CodeVisionary [88] used 363 human-annotated samples (p. 16).
- Limitation 2, neglect of indeterminacy, uncertainty and preferences (p. 16). "Current validation practices often operate on the flawed assumption that a single, objective ground truth exists for subjective software engineering tasks." Rating indeterminacy = a task has several reasonable ratings (from vagueness or missing context). Evaluator uncertainty = experts disagree. Evaluator preferences = team or personal conventions. Aggregating to one "gold label" and forced-choice rating hide this.
- Limitation 3, inadequacy of traditional alignment metrics (pp. 16-17). Krippendorff's alpha and Spearman's rho are "possibly ill-suited" for human-LLM comparison. Four reasons: they assume a single right answer and need a majority-vote gold label; alpha assumes raters are interchangeable peers; they model random human error, but LLM errors are "consistent and reproducible"; they give no threshold ("A Spearman's correlation of 0.5 might be considered moderate, but it doesn't tell a researcher if an LLM is a valid replacement for a human evaluator", p. 17).
- Limitation 4, inconsistent findings (p. 17). Wang et al. [87] found ROUGE, METEOR and ChrF++ "significantly outperformed" LLM-J on human alignment for code summarization. Wu et al. [97] found the opposite. Cause given: different datasets, prompts and LLM settings.
- Limitation 5, little work on judge bias in SE (p. 17). Known biases: position, verbosity, egocentric. Crupi et al. [11] studied self-bias. "Auxiliary Information Induced Biases" [45] are not yet studied in SE: giving the judge a reference answer or rubric can itself bias it.
- Opportunity: benchmarks (p. 17). Expert annotators; clear annotation guidelines written first; cross-validation and consensus; more data, tasks and languages; update preferences over time.
- Opportunity: standard evaluation protocol (pp. 17-18). Three principles: keep the full distribution of expert ratings; use distribution-aware metrics (Jensen-Shannon divergence [56], Earth Mover's Distance [73]) instead of alpha or rho; report results separately on high-agreement and low-agreement subsets.
- Opportunity: empirical evaluations (pp. 18-19). Compare across tasks; study prompting strategies and LLM configurations (model, size, temperature); study biases such as "solution fixation" (judge penalises valid answers that differ from the reference); produce guidelines and reproducible baselines.

**5.2 Internal intelligence (pp. 19-20)**
- Limitation 6: LLMs lack SE domain expertise in some areas. Named areas include "software design, formal verification, distributed systems debugging" (p. 19). Also, generating correct code does not mean being able to judge alternatives [118].
- Limitation 7: judges are mono-modal (text and code only) (p. 19).
- Opportunities: train on better SE data; capture expert tacit knowledge with interviews and think-aloud protocols; multi-modal judges (pp. 19-20).

**5.3 External insights (p. 20)**
- Limitation 8: little integration of external SE tools.
- Opportunities: judge as orchestrator of tools, including "performance profilers to assess code efficiency, including execution time and memory usage". Human-in-the-loop: low-confidence ratings are flagged for human review; human corrections are fed back to tune the judge.

**5.4 Robust judges (pp. 20-21)**
- Limitation 9: little research on adversarial attacks. RobustJudge [44] covers prompt injection. Semantics-preserving attacks and backdoors are not covered.
- Opportunities: adversarial testing, adversarial fine-tuning, self-critique prompts.

### 6. A Vision for the Future (pp. 21-22)

Three wishes for 2030: calibrated expert judgment; preference-aware, multi-perspective feedback using personas; cross-modal assessment. No evidence, only vision.

### 7. Conclusion (p. 22)

Restates the 42-study review, limitations and roadmap.

### References (pp. 22-27)

128 references. No appendix. Many of the 42 primary studies are arXiv preprints.

## Tables and figures explained

- **Fig. 1 (p. 6):** papers per year. Figure is not in the text file. Values come from the prose: 1 (2023), 15 (2024), 26 (2025 to August). The growth is real but the field is tiny and very young: 41 of 42 studies are under two years old.
- **Table 1 (p. 7):** taxonomy with paper counts per artifact. The extracted text is interleaved with Table 2, but the counts are readable: Requirements Documents (2), System Specification (1), User Stories (1), Generated Code (27), Code Summary (8), Translated Code (2), Answers to Software Questions (2), Bug Report (1), Tests (3), Vulnerability Explanation (1), Commit Message (1), Code Patches (5). One paper can count for more than one artifact. Meaning: the evidence base is about code generation. Everything near our domain (bug reports) rests on one study. There is no row for issues, incidents, logs, traces or retrieval.
- **Table 2 (p. 7):** four requirements-engineering studies, all point-wise and graded.
- **Table 3 (p. 9):** about 30 coding-assistance studies with type, criteria, item, result. The criterion "Relevance" appears for Jaoua et al. [32], CODERPE [97] and Zheng et al. [119]. In all three it means relevance of a generated text (review comment, summary, answer), not relevance of a retrieved artifact. "Usefulness" appears for ICE-Score [127], CodeUltraFeedback [91] and Farchi et al. [19], again for generated code or summaries.
- **Table 4 (p. 13):** four QA studies. Kumar et al. [40] is list-wise over bug report titles and summaries, with criteria Factual Correctness, Completeness, No Hallucinations, Adequate Coverage.
- **Table 5 (p. 14):** five maintenance studies. Li et al. [46] judge "Vulnerability Relevance" of a code patch. This is the closest thing to a relevance label in the survey, and it is a classification of a patch, not a retrieval judgment.
- **Fig. 2 (p. 15):** roadmap diagram. Not in the text file. The prose on pp. 14-15 describes it.
- The tables have NO column for how the judge was validated (metric, number of raters, sample size). This is the main thing we wanted and the survey does not tabulate it.

## Key findings to cite (with page numbers)

- Systematic review of 42 primary studies on LLM-as-a-Judge in SE (p. 3, p. 5).
- 1 study in 2023, 15 in 2024, 26 in 2025 by August (pp. 5-6).
- 27 studies judge generated code; 8 code summaries; 5 code patches; 3 tests; 1 bug reports (Table 1, p. 7).
- Human-alignment checks use small samples, "often comprising only a few hundred samples": 450 (Wang et al.), 420 (Ahmed et al.), 363 (CodeVisionary) (pp. 15-16).
- GPT-4-turbo "frequently misjudge[s] code correctness" (Crupi et al., reported p. 10).
- Code translation: Pearson 0.81 for the LLM judge vs 0.34 for ChrF++ against human scores (Wang et al., reported p. 12).
- GPT-4 over 80% agreement with human preferences, "comparable to inter-human agreement" (Zheng et al., reported p. 12).
- Tool-augmented judge: agreement with ground truth from below 42% to about 72% (Findeis et al., reported p. 10).
- Two studies disagree on whether LLM-J beats classic metrics for code summarization (p. 17).
- 84% of SE researchers agree human evaluation is problematic (Buse et al. 2011, reported p. 2).

## Quotable sentences

Spaces between words were lost in the text extraction. I restored the spaces. Wording and grammar are the authors'. Check each against the PDF before use.

For "an LLM judge must be validated against human labels per task". The survey has NO sentence that says this as a rule. These are the closest, in order of usefulness:

> "These literature typically assess the alignment between LLM-as-a-Judge and human judgment." (p. 15)

> "Consequently, a critical limitation in existing literature on LLM-as-a-Judge of SE is their reliance on small-scale datasets to measure human alignment [87, 97], often comprising only a few hundred samples." (p. 15)

> "A few works reached varying conclusions due to discrepancies in dataset selection, prompting strategies, and LLM configurations." (p. 17)

> "These conflicting results highlight the need for a standardized, large-scale empirical study to enable fair and meaningful comparisons across studies." (p. 17)

> "As Zhao et al. [118] highlighted, an LLM's ability to generate correct code does not guarantee that it can effectively evaluate alternative implementations for the same task." (p. 19)

> "This broad scope will help identify where LLM judges excel and where they still fall short." (p. 18)

Other useful quotes:

> "While human evaluation by experienced developers remains the ideal approach for assessing the quality and effectiveness of these LLM-generated software artifacts, rigorous human evaluation faces significant practical hurdles." (p. 2)

> "Current validation practices often operate on the flawed assumption that a single, objective ground truth exists for subjective software engineering tasks." (p. 16)

> "A Spearman's correlation of 0.5 might be considered moderate, but it doesn't tell a researcher if an LLM is a valid replacement for a human evaluator or what specific gaps in judgment exist." (p. 17)

> "The protocol should require researchers to analyze and report performance separately on data subsets with high and low human agreement." (p. 18)

> "In the beginning, define clear annotation guidelines that describe these nuanced dimensions to eliminate ambiguity." (p. 17)

> "When a judge generates a low-confidence rating for a nuanced or high-stakes task, it should automatically flag the case for human review." (p. 20)

## Methodology weaknesses and things glossed over

- No reporting checklist. The paper gives "opportunities" and "principles", not a checklist. If we say "following the checklist of He et al." that would be wrong. We can only say we follow its recommended protocol principles (pp. 17-18).
- No extraction of validation practice. The survey never tabulates, per study, the agreement metric, number of human raters, or sample size. Only three sample sizes are given as examples (450, 420, 363). So it cannot support a claim like "X% of studies validate against humans".
- Title-only DBLP search (p. 5). A paper that uses an LLM judge as an evaluation step but does not say so in the title is found only by snowballing. Papers like ours (retrieval systems that use a judge inside the evaluation) are exactly the kind this misses. So "no study judges retrieved incidents" means "none in this sample", not "none exists".
- No selection flow numbers. It does not say how many papers the search returned, how many were screened, or how many each criterion removed. Not replicable from the text.
- "we conduct 42 searches" (p. 5) and 42 final papers. The search count is not explained (the string has 3 x 2 x 7 = 42 keyword combinations, which is probably the reason, but the paper does not say so).
- Says "five Quality Assessment Criteria" and lists three (p. 5). It does not say how many papers failed quality assessment.
- "Received 20 February 2025" (p. 27) but the search date is 7 August 2025 (p. 5). The review was clearly redone in revision. Fine, but dates need care when citing.
- Table 1 and Tables 4-5 do not fully match. Table 1 cites [33] under Tests and Code Patches, and [1], [123] under several rows, but Tables 4 and 5 do not list [33]. Counts in Table 1 may also not match the number of citations beside them (the extraction is garbled, so this needs the PDF).
- Zheng et al. [119] (MT-Bench / Chatbot Arena) is a general NLP paper counted as an SE study because it includes coding questions. The "over 80% agreement" number is not SE-specific.
- Most results are repeated from the primary papers without effect sizes or conditions ("high correlation", "comparable to human experts"). Vague words stand in for numbers.
- The critique of Krippendorff's alpha and Spearman's rho (pp. 16-17) is an argument, not an experiment. The authors hedge with "possibly ill-suited". The suggested replacements (JSD, EMD) are not tested in the paper, and they need many raters per item to estimate a distribution. With 2-3 raters this is not practical.
- Many of the 42 studies are un-reviewed arXiv preprints, yet a 5-page minimum and three quality criteria are the only filter.
- The author group cites much of its own work. Some of the primary studies are by the same lab (e.g. [123], [46], [92]).
- Judge non-determinism and repeated runs get one line (Zeng et al. checked "reproducibility and robustness", p. 13) plus "temperature" as a variable to study (p. 18). There is no recommendation on how many runs to do.

## Open questions the paper leaves

- Can an LLM judge rate relevance or usefulness of a RETRIEVED artifact (past incident, issue, bug report) for an engineer's task? Not covered at all. Our human study with 2-3 raters could give a first data point.
- How many human-labelled items are enough to trust a judge? The survey says a few hundred is too few for general claims but gives no target. Open.
- Which agreement statistic should be used for human-LLM agreement when there are only 2-3 raters? The survey rejects alpha and rho but its alternatives need a rating distribution. Open, and we must make and defend a choice.
- Does judge accuracy differ between items where humans agree and items where they disagree? Proposed as a reporting rule (p. 18), not measured. We can measure it cheaply.
- Does giving the judge the ground-truth root cause or a rubric bias it ("auxiliary information induced bias", p. 17)? Relevant if our judge sees the fault label. We could test with and without it.
- "distributed systems debugging" is named as an area where LLM expertise is limited (p. 19). No study checks a judge there. Our domain sits in this gap.

## How we can use it

- **Related-work sentence (draft):** "A recent review of 42 studies on LLM-as-a-Judge in software engineering found that such judges are typically assessed by their alignment with human judgment, that this assessment usually rests on only a few hundred samples, and that results conflict across datasets, prompts and model settings (He et al., {year}). None of the reviewed studies judges the relevance of retrieved incidents or issues, so we validate our judge against human raters on our own task."
- **Method to borrow:** (1) Describe the judge with the E(T, C, X, R) -> (Y, E, F) form: type, criteria, item, reference, output (p. 3). (2) Write the annotation guideline before rating and refine it through a consensus round (p. 17). (3) Keep each rater's label, do not only keep the majority vote (pp. 17-18). (4) Report judge-vs-human agreement separately for items where raters agreed and items where they disagreed (p. 18). (5) State the model, model size, temperature and prompting strategy (p. 18). (6) State whether the judge sees a reference or rubric, because that can bias it (p. 17). (7) Send low-confidence judge ratings to humans (p. 20).
- **Compare with our results:** Sample sizes of 363-450 human-labelled items are what published SE judge validations use, and the survey calls that small (pp. 15-16). If our study has fewer items we must say so plainly and limit the claim to our task. Agreement figures to place ours beside: Pearson 0.81 (code translation, p. 12) and "over 80% agreement" (p. 12).
- **Weakness or reviewer comment of ours it helps fix:** R3.9 (LLM-judge method): gives the vocabulary and the list of things to report. R1.10 (human judgments of usefulness): supports doing a human study and supports the claim that no prior SE judge work covers retrieved-incident relevance. R1.2: supports the general point that usefulness needs human-grounded evidence, since the survey's only bug-report study judges generated summaries and not retrieval. R3.1 / R3.12 (multiple runs): weak support only; the survey names temperature and reproducibility as variables but gives no rule.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak links only.
- The survey names "distributed systems debugging" as an area where LLM domain expertise, and so judge quality, is limited (p. 19). An LLM judge for RCA output from logs and traces would fall in this unvalidated area.
- It suggests giving the judge "performance profilers to assess code efficiency, including execution time and memory usage" as external tools (p. 20). This matches the idea of checking a performance claim with measured signals (perf, eBPF) instead of trusting the LLM's opinion.
- No study in the review judges logs, traces, metrics or incident data.

## To verify

- Title mismatch. The file's page 1 title is "From Code to Courtroom: LLMs as the New Software Judges". The search hint gave "LLM-as-a-Judge for Software Engineering: Literature Review, Vision, and the Road Ahead", TOSEM 2026, DOI 10.1145/3797276, arXiv 2510.24367. None of venue, year, DOI or arXiv id is printed in the file. The content matches the hint's subtitle (literature review, vision, road ahead), so the published title may have changed. Check the DOI page and arXiv page, then fill journal, year, volume, pages, DOI and decide which title to cite.
- Year for the in-text citation depends on the above.
- All quotes: spaces were restored by hand because the extraction removed them. Check wording against the PDF.
- Table 1 (p. 7): counts read from garbled text interleaved with Table 2. Confirm each count and its citation list in the PDF, especially "Requirements Documents (2)" which appears next to three citations [1, 55, 69], and whether [33] really belongs under Tests and Code Patches.
- Table 3 (p. 9): rows are readable but column alignment is partly broken (e.g. Wang et al. [87] and Li et al. [44] evaluation types). Confirm before quoting any single row.
- Fig. 1 and Fig. 2: images not available. Values for Fig. 1 taken from prose on pp. 5-6.
- "five Quality Assessment Criteria" vs three listed (p. 5): check whether the PDF lists two more.
- Numbers from primary studies (0.81 vs 0.34; over 80%; 42% to 72%; 21.2% to 31.1%; 450, 420, 363 samples; 5.3 million judgments; 84%) are as reported by this survey. If we cite them as facts, read the primary papers.
