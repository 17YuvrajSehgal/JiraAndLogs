# Sampling in Software Engineering Research: A Critical Review and Guidelines (Baltes and Ralph)

## Citation

- **APA:** Baltes, S., & Ralph, P. (2022). Sampling in software engineering research: A critical review and guidelines. *Empirical Software Engineering*. https://doi.org/10.1007/s10664-021-10072-8 {volume, issue, article number: empty, see "To verify"}
- **In-text:** (Baltes & Ralph, 2022)
- **PDF:** `referenced-research-papers/Baltes_2022_SamplingSEResearch.pdf`
- **Version:** preprint (arXiv manuscript, 38 pages). The header says "Empirical Software Engineering manuscript No. (will be inserted by the editor)" and "Received: date / Accepted: date" (p. 1). It is not the typeset journal version. **All page numbers in these notes are manuscript pages and will differ from the published article.** Wording may also differ slightly from the journal version.
- **Cite key:** baltes2022sampling

```bibtex
@article{baltes2022sampling,
  author  = {Baltes, Sebastian and Ralph, Paul},
  title   = {Sampling in Software Engineering Research: A Critical Review and Guidelines},
  journal = {Empirical Software Engineering},
  year    = {2022},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {10.1007/s10664-021-10072-8}
}
```

What is confirmed from the file itself: title, both authors, affiliations (University of Adelaide; Dalhousie University), target journal name (p. 1). What comes only from the task hint and is NOT printed in the file: year 2022, the DOI, the arXiv id 2002.07764. Volume, issue and page/article number are unknown.

## Why it matters for our paper (2-4 lines)

It is the standard SE reference for how to sample and how to word generalisation limits. We use it in the method section (to justify a stratified random sample of query/retrieved-issue pairs for human rating) and in threats to validity (to limit our claim to the 27 open-source Jira projects instead of "real-world issue reports"). It also warns directly against the word "real-world" as a stand-in for "representative", which is exactly the wording risk in our paper.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Review (critical review) plus primer plus guidelines |
| Data source | Full papers from ICSE, FSE, TSE, TOSEM, metadata from DBLP (p. 15) |
| Scope (country, system, domain) | Software engineering research in four CORE A* venues, English only |
| Period | 2014 to 2019 inclusive (p. 15) |
| Sample size (N, unit) | 120 papers from a frame of 1,830 full papers; 115 had an empirical study; 144 studies; 191 samples; 210 sampling stages, 204 after dropping 6 with generated data (pp. 16-17) |
| Main method | Stratified random sample: 5 papers per venue-year (4 venues x 6 years). Manual coding by first author; second author audited ambiguous cases (pp. 16-17) |
| Evaluation (metric, baseline) | Descriptive counts only. No statistical tests, no inter-rater agreement |
| Main finding (one line, with number) | 149 of 204 sampling stages (73.0%) were purposive, 23 (11.3%) convenience, only 17 (about 8%) used probability sampling, and 11 of those 17 were random draws from a non-random set (pp. 18, 20) |

## Section-by-section notes

Note on quotes: the text extraction dropped many spaces. I restored the spaces in quotes. No words were changed.

### Abstract (p. 1)

- Claim: representative sampling is rare in empirical SE research.
- Three key findings: "(1) random sampling is rare; (2) sophisticated sampling strategies are very rare; (3) sampling, representativeness and randomness often appear misunderstood" (p. 1).
- They say this suggests SE research has a "generalizability crisis" (p. 1).
- They also say that looking down on non-probability sampling is "generally capricious" and "particularly misguided for predominately qualitative research" (p. 1). So the paper does not say "always sample randomly".

### 1. Introduction (pp. 1-2)

- Sampling matters for positivist work because "it determines external validity" (p. 2). It also matters for qualitative work, for a different reason (choosing good sites).
- Three motivating observations (p. 2):
  1. For many SE phenomena there is no suitable sampling frame (a list to draw from).
  2. Some studies use "random sampling from a non-representative surrogate population".
  3. Many papers misunderstand representativeness.
- Three purposes: an SE primer on sampling, a review of the state of sampling, and guidelines (p. 2).
- They deliberately do not cite papers that make the errors, "because our goal is to foster consensus not division" (p. 2). This means the error list later is not backed by named examples.

### 2. Sampling: A Primer (pp. 2-13)

Definitions (pp. 2-3):
- Sampling = selecting a group of items to study from a larger group of interest.
- Population = the group of interest. Sampling frame = the (usually incomplete) list of items in the population.
- Representativeness = "The degree to which a sample's properties (of interest) resemble those of the population" (p. 3).
- "There is no single best technique or hierarchy of better and worse techniques" (p. 3).

#### 2.1 Non-probability sampling (pp. 3-5)

Any technique that does not use randomness.

- **Convenience** (p. 4): items chosen because they are available or easy. Fast, cheap, needs no frame. It "threaten[s] generalizability".
- **Purposive** (p. 4): "items are selected according to some logic or strategy, carefully but not randomly". Examples given: studying GitHub projects because GitHub is popular; expert sampling; selecting projects that are as diverse as possible ("heterogeneity sampling"). Advantages: expert judgment, can ensure representativeness on one chosen dimension, no frame needed. Main problem: "it is intrinsically subjective and opportunistic" (p. 4).
- **Referral-chain / snowball** (pp. 4-5): items chosen by their link to items already selected. Good for hidden populations. Biased toward well-connected items.
- **Respondent-driven** (p. 5): a stricter snowball method with 7 steps (diverse seeds, participants recruit peers, cap of about three recruits each, many waves e.g. 20, no repeat participation, stop at equilibrium, apply a mathematical correction). Criticised as "substantially less accurate than generally acknowledged" (p. 5, quoting Goel and Salganik 2010). Only for people, not for our artifacts.

#### 2.2 Probability sampling (pp. 5-7)

- Random "means that each item in the population has an equal probability of selection ... not selecting items arbitrary or without logic" (pp. 5-6).
- "Practically speaking, any selection without using a random number generator is probably not random" (p. 6).
- The big obstacle in SE: "the absence of comprehensive sampling frames for common units of analysis/observation" (p. 6).
- **Whole frame** (p. 6): take everything in the frame. Worth considering "especially when data collection and analysis are largely automated".
- **Simple random** (p. 6): n items drawn by a random number generator from the frame.
- **Systematic random** (pp. 6-7): every x-th item from a random start. Risk: a repeating pattern in the data that lines up with the interval.
- **Panel** (p. 7): the same sample studied more than once.
- Repository mining example (p. 7): all four could be applied with GHTorrent as the frame.

#### 2.3 Multistage sampling (pp. 7-8)

Two or more strategies combined on purpose.

- **Stratified / quota** (pp. 7-8): the frame is divided into sub-frames (strata). The worked example: 90% of developers are white, so the researcher makes two strata and selects 10 from each. "If the developers are selected randomly, this is called stratified random sampling. If the developers are selected purposively, it is called quota sampling" (pp. 7-8).
- Important caveat they state: "This sampling strategy is interesting because it is intentionally non-representative" (p. 8). In their example the minority group is over-sampled on purpose so it can be studied.
- It is "multistage" because the researcher "purposively chooses the strata (stage 1) before selecting the people or artifacts to study (stage 2)" (p. 8).
- **Cluster** (p. 8): divide the frame into groups, pick a subset of groups, then pick items inside them. It is cluster random sampling "if and only if both selections are random". Works best when clusters are similar to each other but diverse inside.
- Adaptive cluster sampling: add more items in a cluster that looks interesting (p. 8).

Wording inconsistency to know about: Table 1 (p. 3) describes stratified as "Select items from different groups randomly but in equal proportion", while Section 2.3.1 says sub-frames "with proportional representation" (p. 7). The example uses equal counts per stratum (10 and 10), which is not proportional to population share. The paper does not separate "equal allocation" from "proportional allocation". See weaknesses.

#### 2.4 Sampling in qualitative research (pp. 8-9)

- "This paper tries to clarify that sampling does not imply statistical generalization" (p. 8).
- Qualitative studies normally use non-probability sampling to generalise from data to theory, not from sample to population.
- Theoretical sampling = choosing items based on an emerging theory (p. 9).
- They note "many quantitative studies also adopt non-probability sampling" (p. 9).

#### 2.5 Sampling frameworks and algorithms (pp. 9-10)

- The classic three-tier model (population, frame, sample) often does not fit SE studies.
- Example (p. 9): non-code documents, restricted to open source, to GitHub, to English, then 50 random projects, then up to 10 random documents each, then 20 documents removed after two owners object. Seven sets, not three.
- Key rhetorical question: "Does claiming that a sample is good because we used probability sampling make any sense if we have previously excluded 99% of the population?" (pp. 9-10).
- Their advice: treat most quantitative studies as a "multistage sampling algorithm". "Precisely defining what is the sampling frame and what is the sample is not as important as describing the sampling procedures clearly enough to enable others to replicate and understand how the sample might be biased" (p. 10).
- "Authors should identify the population they want to generalize to and papers should reflect on how each step in the sampling algorithm could bias the results" (p. 10).
- "If the sample is retrieved using a script, the script should be provided in an appropriately archived replication package" (p. 10). Manual sampling needs a step-by-step algorithm in the text or the package. Many-step studies should consider a flow diagram (PRISMA style).
- A one-sentence sampling algorithm is fine if it fits the study goal (p. 10).

#### 2.6 Representativeness (pp. 10-13)

- Five ways the word "representative" gets (mis)used, from Kruskal and Mosteller (p. 10): seal of approval; absence of selective forces; miniature of the population; typical or ideal case; claim of heterogeneity (all subgroups included, not necessarily in proportion).
- Core statement: "Representativeness is a mutual property of a sample and a population. Representativeness is not a property of a sampling technique" (p. 10).
- It is a positivist criterion: "good samples are representative, bad samples are biased" (p. 11, paraphrased from "good samples are representative—bad samples are biased").
- Kaladin and Shallan example (p. 11): frame of 10,000 projects, 70% open source. A random draw of 10 gives 4 open / 6 closed (off from 70/30). A purposive pick of 7+7+3+3 matches the 70/30 split and the two size clusters. This shows five points (p. 11):
  1. Representativeness is dimension-specific.
  2. Probability sampling does not guarantee it.
  3. Non-random samples can be representative on the dimensions of interest.
  4. Non-probability sampling can give more representative samples than probability sampling.
  5. "The representativeness of a random sample depends on sample size."
- On size (p. 11): with a large enough unbiased random sample, the law of large numbers makes sample parameters converge to the frame's. "What constitutes 'large' depends on many factors including the strength of the effects under investigation, the type of statistical tests being used and the number of variables involved." Small samples "may differ greatly from the sampling frame".
- "Moreover, no sample size can overcome bias in the sampling frame" (p. 12). Example: wanting to learn about all Brazilian projects from a list of public-sector projects only.
- "Rather than defining representativeness, randomness is one of several possible arguments that a sample should be representative" (p. 12).
- Seven arguments (Table 2, p. 12; discussed pp. 12-13). See table explanation below.
- Parameter matching (p. 13): compare sample parameters with known population distributions, "e.g. using the chi-square goodness-of-fit test". If they match on known dimensions it is "more likely (but not guaranteed)" they match on unknown ones.
- Breadth argument supports correlations but "does not support point estimates" (p. 13).
- Do not imply a sample is representative "simply because they are professionals" (p. 13). Same logic applies to "real" projects.
- Saying "statistical generalization is not the purpose" is fine "as long as the manuscript does not imply representativeness elsewhere" (p. 13).

### 3. Method (pp. 14-17)

- Critical review, not a systematic review: it evaluates issues on a sample of primary studies instead of collecting all studies (p. 14).
- Philosophy stated: critical realist (p. 14).
- RQ1 sampling approaches used; RQ2 how authors justify them; RQ3 research methods; RQ4 units of observation (p. 14).
- **How they chose the sample size (p. 15):** "Since we only report descriptive statistics, we cannot use power analysis to work backwards from estimated effect size to required sample size. Instead, we work backwards from feasibility". Estimate: 20 minutes per paper, 120 papers, 40 hours. Real coding took 15 to 30 minutes per paper.
- Frame: full papers, main technical track, ICSE, FSE, TSE, TOSEM, 2014 to 2019. Result: 1,830 full papers (pp. 15-16).
- Sampling: "we applied stratified random sampling; that is, we used a true-random number generator to randomly select five papers from each outlet-year ... This means that each outlet and each year have equal representation in our sample" (p. 16). Tool and R script are in the replication package.
- They admit their own design is weak in the way they criticise: "Like many SE studies, we adopt a poorly-understood sampling approach." The four venues "are obviously not representative of all SE research" (p. 16). "To proceed, we must simply make reasonable choices and explain their implications" (p. 16).
- Coding: first author coded all papers; second author reviewed only the cases the first author marked ambiguous; decided by consensus; decision rules kept in the replication pack (pp. 16-17).
- Key decision rule: any filtering by criteria such as project popularity or developer experience was coded as purposive (p. 17). "Sub-sample" was used when a sample came from an earlier sample in the same paper.
- Many papers did not state their technique, so it was inferred from the text (p. 16).

### 4. Results and Discussion (pp. 17-20)

- 120 articles, 115 with an empirical study, 144 studies, 210 sampling stages (p. 17).
- Sample sizes: 1 to 819,000, **median 22**. In 2 cases the size could not be derived (p. 17).
- Frame size could be derived for only 60 stages: 3 to 2,000,000, median 395 (p. 17). Meaning: for most stages (about 70%) a reader cannot tell what the sample was drawn from.

**4.1 RQ1 (p. 18):** purposive 149, convenience 23, whole frame 14, simple random 13, stratified random 4, snowball 1 (n = 204 stages). Only 17 stages used probability sampling. "Eight of the thirteen sampling stages that involved simple random sampling, and three of the four sampling stages utilizing stratified random sampling, were sub-samples of previously derived non-random samples." They add that "random sampling from a non-random frame undermines the argument that the sample should be representative because it is random" (p. 18).

Sample origins (p. 18): existing dataset 62, unclear 49, online resources 31 (27 of these purposive), sub-sample 28, personal network 20, other 14.

**4.2 RQ2 (p. 19):** 86 of 120 articles gave some justification of sample quality, "often despite a questionable—or unexplained—sampling approach". The most common justification, in **29 articles**, was that the artifacts were "real" (as in "real-world"). Other adjectives: "large" (16), "representative" (13), "diverse" (8). Example: P17 called its sample "representative real-world ORM applications" without explaining selection.

**4.3 RQ3 (p. 19):** 126 mostly quantitative studies vs 16 mostly qualitative. 98 of the 126 were experimental evaluations of tools, models or ML approaches. 9 repository mining, 9 user studies, 6 questionnaire surveys.

**4.4 RQ4 (pp. 19-20):** code artifacts 132 (64.7%), people 37 (18.1%), non-code artifacts such as bug reports 33 (16.2%), articles 2 (1.0%).

### 5. Discussion (pp. 20-22)

- Purposive and convenience sampling dominate in both qualitative and quantitative work (p. 20).
- "the broad absence of probability sampling suggests that software engineering research has a generalizability crisis" (p. 20).
- Three possible reasons (pp. 20-21): probability sampling is hard for some methods; some research does not aim at statistical generalisation; "Good sampling frames for most SE phenomena do not exist."
- On frames: "Without good sampling frames, the randomness argument for representativeness falls apart. We can only claim that the sample represents the sampling frame, but not the population, which is, by definition, what we are trying to generalize to" (p. 21).
- Microsoft example: a random sample of Microsoft developers may represent Microsoft developers, "but this is obviously not representative of all developers in the world" (p. 21).
- "The frequency of articles not explaining where their samples came from is concerning. We cannot evaluate sampling bias without knowing the source of the sample" (p. 21).
- Seven typical rhetoric problems (pp. 21-22): using "random" to mean arbitrary; arguing a convenience sample is representative because the projects are "real-world"; assuming a small sample is representative because it is random; assuming a large random sample is representative though the frame is biased; implying results generalise with no representativeness claim; dismissing case studies over representativeness; treating qualitative work as inferior for non-probability sampling.
- Positive examples (p. 22). The one that fits us: "Some repository mining studies clearly explain that they randomly draw elements from a purposively chosen sampling frame, acknowledging that their results should statistically generalize to the sampling frame but not the theoretical population (e.g. Maalej and Robillard, 2013)."

#### 5.1 Threats to Validity (pp. 22-23)

- Reliability: some fields needed interpretation; mitigated only by the second author auditing ambiguous cases.
- Replicability: replication pack with scripts, sample and analysis.
- External validity: results generalise to "recent, high-quality software engineering research" only to the extent the four venues represent it. Not safe to extend to other venues or other time periods (pp. 22-23).
- Measurement validity: no quantitative check. "All we can say is that the text of this paper ought to demonstrate that we have sufficient training and knowledge of sampling to be credible" (p. 23). This is an appeal to authority.
- Internal validity: not applicable. Conclusion validity: called strong because the analysis is descriptive.

### 6. Recommendations (pp. 23-30)

#### 6.1 Guidelines for researchers (pp. 23-25)

For any empirical study (pp. 23-24):
1. **Clarify your philosophical position.** One sentence is enough.
2. **Explain the purpose of sampling.** State whether you aim for a representative sample or something else.
3. **Explain how your sample was selected.** "For quantitative studies, the reader should be able to replicate your sampling approach and the size of the sample should be evident" (p. 23).
4. **Make sure your sampling strategy matches your goal, epistemology, and type of study.**
5. **Avoid defensiveness.** "Very few software engineering studies have a strong claim to representative sampling. Overselling the representativeness of your sample is unnecessary and unscientific" (p. 24). Five "do not" items:
   - "Do not misrepresent ad hoc sampling as random."
   - "Do not pretend small samples are automatically representative because they are random or because they were purposefully selected."
   - "Do not pretend random sample are representative when selected from potentially or obviously biased sampling frames"
   - "Do not pretend a sample is representative because it is 'real' (e.g. professionals instead of students, commercial projects instead of toy examples)."
   - "Do not admit to sampling bias in your limitations section only to pretend the results are near-universal in your conclusion."

If representativeness is the goal, eight more (p. 24):
1. **Identify the population** you would like to generalise to.
2. **Present your sampling algorithm**: "a replicable, concise, algorithmic account of how another person can generate the same sample". No need to name one stage "the sampling frame".
3. Provide data collection scripts.
4. Consider a diagram or flow chart for many-stage strategies.
5. If the approach was non-deterministic, describe your reasoning.
6. **Give an explicit argument for representativeness** (from Table 2) and "Admit the generalizability threats implied by this argument."
7. **Clearly explain how the sample could be biased**, step by step for complicated strategies.
8. **Publish your sample** in a replication package, unless it has sensitive data.

Extra text (pp. 24-25): for repository mining and exploratory data science, "external validity is more often a key criterion. Authors of these studies should offer an explicit argument for representativeness and clearly explain attempts to mitigate sampling bias" (p. 25). Do not pretend a few sites are representative "because they are large companies or real projects or use popular practices" (p. 25).

#### 6.2 Mitigating sampling bias in different kinds of studies (pp. 25-26)

- Bootstrapping to check stability: with 10,000 Java classes, randomly drop 1,000 and see if results change (p. 25).
- Replicate on a different frame: "The more diverse the repositories, the more likely the results generalize" (p. 25). Can be "a limited sanity check with a small sample from a different domain".
- "Sample coverage" (Nagappan et al. 2013) for heterogeneity sampling of projects (p. 25).
- Survey and literature review advice (pp. 25-26). Not relevant to us.
- **Repository mining (p. 26), the key passage for us:** "Evaluating sampling bias in software repository mining is fraught. Each repository is likely biased in unpredictable, non-obvious ways. Therefore, we cannot safely assume that random samples from one repository are representative of other repositories or software in general. Comparing samples from multiple repositories may help improve representativeness, or at least assess stability, but open source projects may differ from closed-source projects in unknown ways and the private code that companies are willing to share might systematically differ from the code they will not share (Paulson et al., 2004)."
- Long-term fix: curated corpora such as the Qualitas corpus. Building one "should be recognized as a significant research contribution in itself" (p. 26). Four ways to make a corpus more representative: diverse domains, diverse software types, large enough for heterogeneity sampling and bootstrapping, match the parameters we can discern (p. 26).
- A perfect corpus may be impossible; aim for "corpora with well-understood biases" (p. 26).

#### 6.3 Guidelines for reviewers (pp. 27-29)

- "evaluate sampling in the context of a study's philosophy, methodology, goals and practical realities" (p. 27).
- When a study aims for generalisation, "insist on reasonable attempts to mitigate sampling bias" (p. 27).
- Repository mining (pp. 27-28): "What we can say with confidence is randomness argument to representativeness is unconvincing when the sample was randomly selected from a purposively assembled subset of the repository, and there is no evidence that the software in the repository does not differ from software in general on the dimensions of interest." [sic, grammar as in the manuscript]
- For studies not aiming at representativeness, reviewers should look for over-generalisation: "Lab studies and pilot studies under ideal conditions do not show that something works in real life" (p. 28).
- "Non-representative sampling should be accompanied by acknowledging that external validity is limited. Such acknowledgments should not be followed by a sneaky implication that the results are universal. Misusing the term 'random' should not be tolerated" (p. 28).
- **Sample size (p. 28):** "reviewers should consider whether the sample is large enough. For studies using frequentist statistics to test causal hypotheses, power analysis should be used to estimate desired sample sizes (Cohen, 1988). Reviewers should also consider local norms, for example average sample sizes (Caine, 2016)."
- Eight reviewer questions (pp. 28-29): stated philosophical stance; stated goal of sampling; sample and strategy described well enough; strategy consistent with goal; strategy reasonable given constraints; limitations acknowledged; "Does the sampling strategy match the paper's knowledge claims?"; if representativeness is the goal, which argument is made, is it reasonable, and were available mitigation steps skipped.
- "When an article makes claims about a population, based on sample, or makes generic claims of the form X causes Y, we can and should question the article's argument for representativeness" (p. 29).
- Criticism should be practical: asking for probability sampling "when no reasonable sampling frame exists" is not reasonable (p. 29).

#### 6.4 A strategy for addressing the generalizability crisis (pp. 29-30)

Six prongs: (1) education; (2) larger samples, "Many studies are simply too small for their intended purposes. It is not normally possible to detect modest effect sizes with a twelve-participant experiment or to reach theoretical saturation with six interviewees"; (3) more probability sampling, "Many repository mining studies, for example, would benefit from probability sampling"; (4) more sophisticated sampling; (5) multiple sampling frames, "Drawing samples from multiple sources (e.g. countries, organizations, projects, repositories) not only increases sample heterogeneity but also provides a way to investigate whether results are source-specific"; (6) better sampling frames (pp. 29-30).

They add an "over-generalization crisis": "Anecdotally, many papers seem to overstate the representativeness of their samples and the generalizability of their findings" (p. 30). Note the word "anecdotally".

### 7. Related Work (pp. 30-31)

- Amir and Ralph (2018): probability sampling in only 13 of 236 ESEM papers, 2012 to 2016 (p. 30). About 5.5%, in line with this paper.
- Cosentino et al. (2016): purposive and convenience most common in GitHub studies. de Mello and Travassos (2015): same in questionnaire surveys (p. 30).
- Open source to closed source appears only as a pointer: "Many papers discuss the challenges of generalizing from students to professionals ... and from open-source to closed-source projects (e.g. Cosentino et al., 2016)" (p. 30).
- Nagappan et al. (2013) "sample coverage" is close to their breadth argument. Torchiano et al. (2017) is close to parameter matching (p. 31).
- Their stated addition over prior work: separating representativeness from randomness, and the list of arguments for representativeness (p. 30).

### 8. Conclusion (pp. 31-33)

- Four contributions: SE primer; review showing "probability sampling is rare, and most probability samples are drawn from unknown or non-representative sampling frames"; the arguments for representativeness; guidelines (pp. 31-32).
- "We can assume that a random sample is representative if and only if it is sufficiently large and is drawn from an unbiased sampling frame" (p. 32).
- The paradox: lack of representative sampling harms SE research, but rejecting one study for it is "capricious because virtually none of the other studies have representative samples" (p. 32).
- Own limitations (pp. 32-33): the sample "is therefore unlikely to represent the broader field"; papers published twice had a higher chance of selection; coding was hindered by confusion in the papers; "some of the guidelines suggested in this paper are not directly supported by empirical evidence. The guidelines are meta-science, and like most meta-science, are somewhat polemical".

### 9. Data Availability (p. 33)

Supplementary material on Zenodo, DOI 10.5281/zenodo.3666824 (p. 33, reference list): a spreadsheet with all articles, extracted data and analyses, and the scripts for frame and sample. Funding: NSERC grant RGPIN-2020-05001.

### References (pp. 33-38)

Read. No appendices in this version. Useful follow-ups: Nagappan, Zimmermann and Bird (2013) "Diversity in software engineering research" (sample coverage); Cosentino et al. (2016) on GitHub study limitations; Paulson et al. (2004) open vs closed source; Caine (2016) local sample-size norms; Maalej and Robillard (2013) as a model of honest "generalises to the frame" wording; Cochran (2007) for sample-size formulas, which this paper does not give.

## Tables and figures explained

The manuscript has 8 tables and no figures.

**Table 1, sampling approaches (p. 3).** Ten approaches in three types. Non-probability: convenience, purposive, referral-chain, respondent-driven. Probability: whole frame, simple random, systematic random. Multi-stage: stratified (random within groups), quota (purposive within groups), cluster. Typo in the paper: "Cluser". It is a naming scheme, not a ranking.

**Table 2, arguments for representativeness (p. 12).** Seven arguments. The "GPRS" column (guaranteed to produce a representative sample?) says "No" for every one. Meaning: no argument is proof, so a paper should pick the arguments it can defend and name the threat that comes with each.

| Argument | Claim | Threat listed |
| --- | --- | --- |
| Random selection | each frame item has equal chance | assumes large sample, good frame, no coincidences |
| Size | so large that missing a subpopulation is unlikely | bias toward some subpopulations or parameters |
| Breadth | captures large variance on important parameters | point estimates unreliable; groups may not be proportional |
| Parameter matching | sample and population distributions are similar | bias outside the considered parameters; needs known population parameters |
| Universality | phenomenon affects everything equally | it may not be universal |
| Postmodern critique | sample-to-population logic is flawed | no statistical generalisation |
| Practical critique | generalising is not the purpose of this study type | no statistical generalisation |

**Table 3, properties of the 120 papers (p. 17).** Studies per paper: 5 papers with none, 92 with one, 17 with two, 6 with three, total 144 studies. Samples per study: 107 with one, 26 with two, 6 with three, 2 with four, 1 with five or more, total 191 samples. Sampling stages row: 175, 26, 9 under columns 1, 2, 3, total 210 stages (6 with generated data are excluded later, giving 204). Meaning: most papers are one study with one sample and one stage, so the unit "sampling stage" is close to "paper" but not equal. Two rows do not add up as printed; see "To verify".

**Table 4, frequency of techniques (p. 18, n = 204 stages).** Purposive 149 (73.0%), convenience 23 (11.3%), whole frame 14 (6.9%), simple random 13 (6.4%), stratified random 4 (2.0%), snowball 1 (0.5%). Meaning: about 84% of stages used no randomness and were not the whole frame. Probability sampling is 17 of 204, about 8.3% (my arithmetic). After removing the 11 that were random draws from a non-random set, only 6 stages (about 3%, my arithmetic) drew randomly from something that was not itself hand-picked. Stratified random sampling is very rare: 4 stages, and 3 of them were sub-samples of non-random samples. So a properly reported stratified random sample puts us in a small minority, in a good way.

**Table 5, origins of samples (p. 18, n = 204).** Existing sample 62 (30.4%), unclear 49 (24.0%), online resources 31 (15.2%), sub-sample 28 (13.8%), personal network 20 (9.8%), other 14 (6.9%). Meaning: in about one stage in four the reader cannot tell where the sample came from. Reusing an existing dataset is the most common origin, which is also our case if we reuse a public Jira dump. Reuse inherits the earlier dataset's selection bias.

**Table 6, method vs strategy (p. 19, n = 204).** Experimental tool evaluation: none 10, convenience 8, purposive 107, simple random 6, other 2 (133 stages, 80% purposive, my arithmetic). Mining software repositories: purposive 8, convenience 1, simple random 1. Taxonomy building is the only method where random beats purposive (5 vs 3). Meaning: tool evaluations, the category our paper falls in, almost always evaluate on hand-picked subjects. Reviewers of tool papers see purposive sampling as normal, but this paper says that norm is the problem.

**Table 7, units of observation (p. 20, n = 204).** Code artifacts 132 (64.7%), people 37 (18.1%), non-code artifacts including bug reports 33 (16.2%), articles 2 (1.0%). Meaning: our unit (bug reports / issue pairs) is in the 16% non-code group. The paper gives no sampling results specific to bug reports.

**Table 8, method vs unit (p. 20, n = 204).** Experimental tool evaluation: software 101, non-code artifacts 29, people 3. Other methods: 18 people. As extracted, the "Artifacts" column sums to 37 and "People" to 33, which is the reverse of Table 7 (people 37, non-code 33). See "To verify".

## Key findings to cite (with page numbers)

- Frame of 1,830 full papers from ICSE, FSE, TSE, TOSEM, 2014 to 2019; stratified random sample of 120 (5 per venue-year) (pp. 15-16).
- 115 of 120 articles had an empirical study; 144 studies; 210 sampling stages, 204 analysed (pp. 17-18).
- Purposive sampling: 149 of 204 stages (73.0%). Convenience: 23 (11.3%) (p. 18).
- Probability sampling: 17 stages (13 simple random, 4 stratified random) (p. 18).
- 11 of those 17 (8 of 13 simple random, 3 of 4 stratified) were sub-samples of earlier non-random samples (pp. 18, 20).
- Origin of the sample was unclear in 49 stages (24.0%) (p. 18).
- Frame size could be derived for only 60 stages (p. 17).
- Median sample size 22, range 1 to 819,000 (p. 17).
- 86 of 120 articles justified sample quality; the most common justification was "real"/"real-world" in 29 articles; "large" 16, "representative" 13, "diverse" 8 (p. 19).
- 98 of 126 quantitative studies were experimental tool/model/ML evaluations (p. 19).
- Earlier study: probability sampling in 13 of 236 ESEM papers 2012 to 2016 (Amir and Ralph 2018, cited on p. 30). Attribute this number to Amir and Ralph, not to this paper.

## Quotable sentences

To justify stratified random sampling and reporting it:

> "In stratified and quota sampling, the sampling frame is divided into sub-frames with proportional representation. ... If the developers are selected randomly, this is called stratified random sampling. If the developers are selected purposively, it is called quota sampling." (pp. 7-8)

> "Next, we applied stratified random sampling; that is, we used a true-random number generator to randomly select five papers from each outlet-year (e.g. five papers published by TOSEM in 2016). This means that each outlet and each year have equal representation in our sample." (p. 16)

> "Probability sampling is not always appropriate, but should be used more often where it is appropriate. Many repository mining studies, for example, would benefit from probability sampling." (p. 29)

> "Drawing samples from multiple sources (e.g. countries, organizations, projects, repositories) not only increases sample heterogeneity but also provides a way to investigate whether results are source-specific." (p. 29)

> "Practically speaking, any selection without using a random number generator is probably not random." (p. 6)

> "If the sample is retrieved using a script, the script should be provided in an appropriately archived replication package." (p. 10)

> "Authors should identify the population they want to generalize to and papers should reflect on how each step in the sampling algorithm could bias the results." (p. 10)

To word our generalisation limits:

> "We can only claim that the sample represents the sampling frame, but not the population, which is, by definition, what we are trying to generalize to." (p. 21)

> "Some repository mining studies clearly explain that they randomly draw elements from a purposively chosen sampling frame, acknowledging that their results should statistically generalize to the sampling frame but not the theoretical population (e.g. Maalej and Robillard, 2013)." (p. 22)

> "Each repository is likely biased in unpredictable, non-obvious ways. Therefore, we cannot safely assume that random samples from one repository are representative of other repositories or software in general. Comparing samples from multiple repositories may help improve representativeness, or at least assess stability, but open source projects may differ from closed-source projects in unknown ways and the private code that companies are willing to share might systematically differ from the code they will not share (Paulson et al., 2004)." (p. 26)

> "Do not pretend a sample is representative because it is 'real' (e.g. professionals instead of students, commercial projects instead of toy examples)." (p. 24)

> "Do not admit to sampling bias in your limitations section only to pretend the results are near-universal in your conclusion." (p. 24)

> "Moreover, no sample size can overcome bias in the sampling frame." (p. 12)

> "Representativeness is a mutual property of a sample and a population. Representativeness is not a property of a sampling technique." (p. 10)

> "Non-representative sampling should be accompanied by acknowledging that external validity is limited. Such acknowledgments should not be followed by a sneaky implication that the results are universal." (p. 28)

> "Does claiming that a sample is good because we used probability sampling make any sense if we have previously excluded 99% of the population?" (pp. 9-10)

On sample size:

> "Since we only report descriptive statistics, we cannot use power analysis to work backwards from estimated effect size to required sample size. Instead, we work backwards from feasibility" (p. 15)

> "What constitutes 'large' depends on many factors including the strength of the effects under investigation, the type of statistical tests being used and the number of variables involved." (p. 11)

> "For studies using frequentist statistics to test causal hypotheses, power analysis should be used to estimate desired sample sizes (Cohen, 1988). Reviewers should also consider local norms, for example average sample sizes (Caine, 2016)." (p. 28)

On the state of the field:

> "The most common justification (29 articles) was that the studied artifacts were 'real' (as in 'real-world')." (p. 19)

> "random sampling from a non-random frame undermines the argument that the sample should be representative because it is random" (p. 18)

## Methodology weaknesses and things glossed over

- **One coder, no agreement statistic.** The first author coded all 120 papers. The second author saw only cases the first author flagged (pp. 16-17). No kappa, no count of flagged cases. Many techniques were inferred, not stated. The headline 73% purposive depends on one person's reading. This matters for us too: we should not copy this design for our human rating, we need two raters and an agreement number.
- **A broad coding rule inflates "purposive".** Any filtering by popularity or experience was coded purposive (p. 17). A study that takes the whole set of projects above a star threshold would count as purposive. So 73% is partly a product of the rule.
- **No confidence intervals.** Percentages from 204 stages are given as exact. With n = 204, 73% has roughly a plus or minus 6 point 95% interval (my estimate, not in the paper). Stages are also clustered inside 115 papers, so they are not independent.
- **Equal allocation is not weighted back.** They took 5 papers per venue-year, but venues publish very different numbers of papers per year. The pooled percentages are therefore not unbiased estimates for the 1,830-paper frame. They never weight or mention this, although Section 2.3.1 itself calls this design "intentionally non-representative" (p. 8). Same trap for us if we take equal counts per project.
- **Stratified sampling is defined loosely.** Table 1 says "equal proportion", the text says "proportional representation", the example uses equal counts. Proportional vs equal vs optimal allocation, and the use of weights, are not explained. For those we need a statistics source (Cochran 2007 is in their references).
- **Thin on sample size.** No formula, no margin-of-error guidance for descriptive estimates, no advice for annotation or labelling samples. Their own n = 120 is justified by a 40-hour budget (p. 15).
- **Internal number inconsistencies.** Discussion says "Only seventeen articles employed probability sampling" (p. 20) but results say 17 sampling stages (p. 18). Text under Table 6 says "six papers that used generated data" (p. 19) but results say six stages (p. 18). Samples-per-study row in Table 3 sums to 142 studies, the total stated is 144. Tables 7 and 8 appear to swap people and non-code artifact totals.
- **The "crisis" claim goes further than the data.** The study counts techniques. It does not measure whether any finding failed to generalise. "Generalizability crisis" and "over-generalization crisis" are interpretations; the second is openly anecdotal (p. 30).
- **No named bad examples** (p. 2). The seven archetypal rhetoric problems (pp. 21-22) cannot be checked against the data, and no counts are given for them.
- **Guidelines are opinion.** They say so: "not directly supported by empirical evidence" and "somewhat polemical" (pp. 32-33).
- **Open source vs industry is treated briefly.** One sentence on p. 26 and one pointer on p. 30. No evidence on how open-source artifacts differ from industrial ones, and nothing on issue trackers or incident tickets.
- **Time-bound.** 2014 to 2019, four venues. Says nothing about LLM-era evaluation practice such as sampling items for human or LLM-judge rating.

## Open questions the paper leaves

- How large should a human-rated sample be for a descriptive estimate (for example a relevance rate)? Not answered. We have to compute the margin of error ourselves and report it.
- Should strata get equal or proportional allocation, and how to weight afterwards? Not answered. Our design must decide and state it.
- Do results on open-source issue trackers transfer to industrial incident tickets? The paper says the difference is unknown and "especially needed" research (p. 26). Our work cannot answer this with open-source Jira data alone; a small check on a different source would only "assess stability".
- What are population parameters for bug reports (length, component mix, resolution types)? Missing in SE in general (p. 13). We can report these for our 38,001-report frame so others can do parameter matching.
- Did sampling practice improve after 2019? Unknown.

## How we can use it

- **Related-work sentence (draft):** "A review of 120 papers from ICSE, FSE, TSE and TOSEM found that 73% of sampling stages were purposive, only 17 of 204 used probability sampling, and the most common quality justification was that the artifacts were 'real-world' (Baltes & Ralph, 2022). We therefore state our population, sampling algorithm and limits explicitly."
- **Method to borrow (what fits our 200 to 400 pairs from 38,001 bug reports in 27 projects):**
  - Describe the design honestly as multistage: stage 1 purposive (the 27 open-source Jira projects and our bug-report filters, the same kind of step they describe on p. 16), stage 2 stratified random sampling of query/retrieved-issue pairs. Do not call the whole thing "random".
  - Strata candidates: project, plus the dimensions we care about (for example retrieval rank or score band, and hard-negative vs positive for R2.3). Their guidance supports choosing strata on purpose (p. 8).
  - Use a seeded random generator, release the sampling script and the sampled pair ids (pp. 6, 10, 24). This directly serves R3.13.
  - State the allocation rule. Equal per stratum is "intentionally non-representative" (p. 8), so if we use it we must weight pooled estimates back to the frame or report per-stratum results only. This last step is my recommendation; the paper does not give it.
  - Give an explicit representativeness argument (guideline 6, p. 24). Ours can combine: random selection within the frame, breadth across 27 projects, and parameter matching by comparing sample vs the 38,001-report frame on known fields with a chi-square goodness-of-fit test (p. 13). State the threat of each from Table 2.
  - Add a flow diagram: all issues, bug reports only, 38,001, eligible pairs, sampled pairs, rated pairs (guideline 4, p. 24).
  - Check stability by bootstrapping or leave-one-project-out (pp. 25, 29).
  - Sample size: the paper allows a feasibility-based size for descriptive goals (p. 15), but asks for power analysis when testing hypotheses (p. 28). With 27 projects and 200 to 400 pairs we get about 7 to 15 pairs per project, so per-project estimates are not reliable ("small samples ... may differ greatly", p. 11). Report pooled or coarse-stratum estimates with confidence intervals, and say so.
- **Wording for our claims:** replace "real-world issue reports" with "bug reports from 27 open-source Jira projects". Say that results generalise statistically to this frame, not to issue reports in general or to industrial incident tickets (pp. 21, 22, 26). Do not use "real" as evidence of representativeness (pp. 19, 24). Keep the conclusion as limited as the threats section (p. 24).
- **Compare with our results:** no numbers to compare. It is a methods reference.
- **Weakness or reviewer comment of ours it helps fix:** R1.10 (human judgments of retrieved incidents: defensible sample and honest scope), R2.3 (hard negatives judged by engineers: use a hard-negative stratum and report it), R3.13 (replicability: sampling algorithm, script, seed, published sample). It also helps R1.3 and R2.8 wording about real vs synthetic data: "real" does not mean representative.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has nothing on tracing, logs, metrics or LLM agents. The only general carry-over: when we pick trace windows, log segments or benchmark faults for manual labelling or LLM-judge evaluation, the same rules apply (name the population, state the sampling algorithm, do not call a fault-injection benchmark representative of production because it runs a "real" application).

## To verify

- Year (2022), DOI 10.1007/s10664-021-10072-8 and arXiv id 2002.07764 come from the task hint. They are not printed in this manuscript. Check against the publisher page.
- Volume, issue and article/page numbers of the published version are unknown. Left empty in the BibTeX.
- All page numbers are from the 38-page arXiv manuscript. Re-check pages and exact wording against the published version before quoting in the paper.
- Quotes were re-spaced by hand because extraction removed spaces. Check each quote we actually use against the PDF.
- Table 3 (p. 17): "Samples per study" row sums to 142 studies (107+26+6+2+1), while the stated total is 144. "Sampling stages per sample" row sums to 210 entries (175+26+9), which equals the number of stages, not the 191 samples. Could be extraction damage or an error in the paper. Check the PDF.
- Table 8 (p. 20): column totals as extracted are Artifacts 37 and People 33, the reverse of Table 7 (People 37, Non-code 33). Check column alignment in the PDF.
- p. 20 says "seventeen articles" used probability sampling; p. 18 says 17 sampling stages. p. 19 says "six papers" used generated data; p. 18 says six stages. Cite the stage-level numbers from p. 18.
- Table 5 gives sub-sample as 13.8%; 28/204 is 13.7%. Minor rounding.
- The percentages 8.3% (17/204), about 3% (6/204), 80% (107/133) and the plus or minus 6 point interval are my own arithmetic, not from the paper.
- The paper has no figures in this version. Check whether the published version added any.
