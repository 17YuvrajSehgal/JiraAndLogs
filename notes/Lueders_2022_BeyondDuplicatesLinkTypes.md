# Beyond Duplicates: link types in Jira and why duplicate detectors confuse them

## Citation

- **APA:** Lüders, C. M., Bouraffa, A., & Maalej, W. (2022). Beyond duplicates: Towards understanding and predicting link types in issue tracking systems. In *19th International Conference on Mining Software Repositories (MSR '22)*, May 23–24, 2022, Pittsburgh, PA, USA. ACM. https://doi.org/10.1145/3524842.3528457
- **In-text:** (Lüders et al., 2022)
- **PDF:** `referenced-research-papers/Lueders_2022_BeyondDuplicatesLinkTypes.pdf`
- **Version:** The file is said to be the arXiv copy, but it carries the full ACM header, copyright block and "MSR '22" running head (p. 1), so the layout looks like the camera-ready. It has 13 pages, which matches "13 pages" in the ACM reference format (p. 1). The page numbers used below are pages 1-13 of this file, not the proceedings page range. The proceedings page range is not printed in the file.
- **Cite key:** lueders2022beyondduplicates

```bibtex
@inproceedings{lueders2022beyondduplicates,
  author    = {L{\"u}ders, Clara Marie and Bouraffa, Abir and Maalej, Walid},
  title     = {Beyond Duplicates: Towards Understanding and Predicting Link Types in Issue Tracking Systems},
  booktitle = {19th International Conference on Mining Software Repositories (MSR '22)},
  year      = {2022},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  numpages  = {13},
  isbn      = {978-1-4503-9303-4},
  doi       = {10.1145/3524842.3528457}
}
```

All fields above are copied from the ACM reference block and footer on p. 1. `pages` is empty on purpose (see "To verify").

## Why it matters for our paper (2–4 lines)

We want to replace our weak relevance rule ("same project + shared component") with Jira issue links made by engineers. This paper is the main descriptive source on those links for the same public Jira dataset family (Montgomery et al.): which link types exist, how often, in which repository, and how reliable they are. It also shows that a model trained with random non-links as negatives looks good but fails on harder pairs, which is the same criticism our reviewers made (R2.3). Use it in the method section (how we build relevance labels) and in threats to validity (links are incomplete and used inconsistently).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical (mining study) plus a replication-style ML experiment |
| Data source | Public Jira dataset of Montgomery et al. [27], 15 public Jira repositories (p. 2) |
| Scope (country, system, domain) | Open-source Jira instances: Apache, Hyperledger, IntelDAOS, JFrog, Jira, JiraEcosystem, MariaDB, Mindville, MongoDB, Qt, RedHat, Sakai, Sonatype, Spring, SecondLife (p. 3, Table 1) |
| Period | Not stated in this paper |
| Sample size (N, unit) | 2,103,146 issues, 607,208 links, 15 repositories (p. 3, Table 1). Abstract says 607,208 links connect 698,790 issues (p. 1). 75 raw link type names, cleaned to 30 types, grouped into 5 categories (p. 4) |
| Main method | RQ1: manual grouping of link types, then graph metrics per category. RQ2: two CNN duplicate detectors (single-channel SCCNN, dual-channel DCCNN) on Word2Vec of title + description, three training setups (p. 6-7) |
| Evaluation (metric, baseline) | Precision, recall, F1 per class, macro averages, accuracy. "Traditional" test set (Duplication vs random Non-Links) against a "new" test set that also holds Other-Links (p. 7) |
| Main finding (one line, with number) | Duplicate detectors trained on duplicates vs random non-links call 57.5% (SCCNN) and 44.2% (DCCNN) of other-type links "duplicate" (p. 7); accuracy drops by .12 and .06 (p. 8, Table 6) |

## Section-by-section notes

### Abstract (p. 1)

- Past work mostly studied Duplicate links. This paper looks at all link types.
- 607,208 links connecting 698,790 issues in 15 public Jira repositories.
- Besides the default types (Relate, Duplicate, Block, Subtask), the custom types Depend, Incorporate, Split and Cause are also common.
- 75 link types were grouped by hand into five categories: General Relation, Duplication, Composition, Temporal / Causal, Workflow.
- Graph findings: Duplication graphs are simple, often two-issue components. Composition has the most tree structures (97.7%). General Relation has higher transitivity than Duplication and Temporal / Causal, which the authors did not expect.
- Two state-of-the-art duplicate detectors confuse Duplication with other links in almost all repositories. Accuracy dropped by 6% for one and 12% for the other. Adding other link types to training partly fixes it.

### 1. Introduction (p. 1-2)

- Finding dependencies between issues is a known pain point for people using issue trackers (cites Fucci et al. [14]).
- Linking helps: it can reduce resolution time [22] and prevent defects [30]. Missing or wrong links hurt requirements analysis and release planning [35].
- Jira default link types in the Issue Links section: Relate, Duplicate, Block, Clone. Clone links are created automatically when a user clones an issue (footnote 1). Subtasks and Epics are linked in separate sections.
- Organizations add custom types. Qt uses 6 link types including Split and Replace. Apache uses 21 including Container and Breaks. (Note: Table 1 on p. 3 says Qt has 8 documented types. The two numbers do not agree; see weaknesses.)
- The same relation can have different names in different communities. Apache uses both Depend and Block; all other repositories mostly use only one of them. In Bugzilla the two are equivalent.
- Prior duplicate detection on the Bugzilla dataset of Lazar et al. [21] reports up to 97% [10, 16].
- Three contributions: (1) manual categorization of all link types into five categories with usage frequencies; (2) graph-theory comparison of the issue graphs per category (complexity, shape, transitivity, assortativity); (3) evidence that current models learn "a link exists" more than "this is a duplicate".
- Replication package: https://github.com/RegenKordel/LYNX-BeyondDuplicates (footnote 5, p. 2).

### 2. Research Setting (p. 2-3)

**2.1 Research questions and method**

- RQ1 Usage: how are the link types used, in terms of prevalence and structural properties?
- RQ2 Detection: can state-of-the-art duplicate detectors tell Duplicate from other links?
- Categorization process: the first and second author iterated several times, then two sessions with all three authors to settle the categories and decide five ambivalent types. They looked at type names, descriptions and "hundreds of random issue examples" (p. 2). No agreement score is reported.
- Issue graph: nodes are issues, edges are links. They compare the graph of each link type and category.
- Argument for RQ2: earlier models are trained on Duplicate pairs vs randomly made Non-Links, which are very dissimilar. Linked-but-not-duplicate pairs should be more similar than random pairs, so they are harder. Nobody had tested this.

**2.2 Research data**

- Table 1 gives issues, links, link types, coverage (share of issues with at least one link) and share of cross-project links for each repository.
- Sizes range from 1,865 issues (SecondLife) to Apache. The text says the largest is 960,929 issues; Table 1 prints 970,929. One of them is a typo.
- Link counts range from 44 links / 4 types (Mindville) to 242,823 links / 21 types (Apache).
- Average coverage is about 35%: "only 35% of all issues are linked" (p. 3). So about two thirds of issues have no link at all.
- Links rarely cross project boundaries. About 90% of links are inside one project, except in Jira (43.9% cross-project) and RedHat (23.4%).
- Epic and Subtask are not in the general links section; they are tied to the issue type. Apache, Qt, SecondLife and Spring have rare Subtask links that do not point to a subtask issue.
- Cleaning steps (p. 3):
  - Links where one side is a private issue were removed.
  - 97.6% of linked pairs had only one link type. The other 2.4% (multi-links) "often seemed conflicting, such as Duplicate and Block", so they were removed.
  - All links are treated as undirected.

### 3. Usage of Issue Link Types (RQ1) (p. 3-6)

**3.1 Link categories and their prevalence (p. 4)**

- 75 raw link type names. First merged by word stem (for example "Depend", "Dependency", "Dependent", "Depends"), then by meaning using descriptions and random examples. Nine repositories used synonyms for Incorporate ("includes", "contains", "incorporates"). Result: 30 distinct link types (Table 2).
- Default Jira types are the most popular. The custom types Depend, Incorporate, Split and Cause are common too.
- Relate is the biggest type at 35%. In five repositories (Jira, MariaDB, MongoDB, Sakai, Spring) more than 47% of links are Relate.
- Average shares: Subtask 21%, Epic 19%, Duplicate 13%. Every other type is below 10%.
- Depend and Block are used as alternatives: a repository uses one or the other. Only Apache uses both at a similar rate. Incorporate and Split show the same pattern, except in JiraEcosystem.
- The five categories (p. 4):
  - **General Relation (Rel):** not specific, but gives useful information to implement, fix, reproduce or plan an issue.
  - **Duplication (Dup):** two issues describe the same bug, feature or task. Intentional (Clone, Replace) or unintentional (Duplicate).
  - **Temporal / Causal (T/C):** one issue depends on the resolution of another, for causal or temporal reasons. Depend, Block, Cause are here.
  - **Composition (Com):** structural, work breakdown (Subtask, Epic, Incorporate, Split, Parent-Child).
  - **Workflow (WFl):** an issue was found, fixed, refined or documented while working on another (Bonfire Testing, Fix, Breaks, Supercede, ...).
- Some names mislead. "Break" is a regression, not a work breakdown. "Supercede" was put in Workflow. Final placement was based on how the links were really used.
- Clone vs Duplicate: Clone is made by the Jira clone feature on purpose; Duplicate happens when two people report the same thing without knowing. Both are in Duplication, but the authors say they should not be merged in a fine-grained classifier.
- Figure 1 (category shares per repository) is not recoverable from the text. The text gives the averages: Composition 36.6%, General Relation 35.3%, Duplication 16.8%, Temporal / Causal 11.4%, Workflow about 3.0%. Composition is not used by Mindville. Workflow is not used by MariaDB, Mindville and SecondLife. Sonatype is the Workflow outlier at about 13.1%.
- Their reading: about 11 link types per repository on average means either real semantic complexity, bloat with type mismatch, or ineffective linking.

**3.2 Comparison of link type structures (p. 4-6)**

- Metrics (p. 5):
  - %Isolated: share of issues with no link.
  - %2Comp: share of connected components that have exactly two issues. (The printed definition says "exactly two or more", which is a slip.)
  - %3Comp+: share of components with three or more issues.
  - Average density: links present divided by links possible, only for components with three or more issues.
  - %Trees and %Stars: share of 3+ components that are trees or stars. A star means one central issue linked to many others that are not linked to each other.
  - Assortativity: Pearson correlation of node degree at the two ends of each edge, from -1 to 1. Negative means hubs connect to small nodes (hierarchy).
  - Transitivity: 3 × triangles / triads, from 0 to 1. High means that when A-B and B-C are linked, A-C is linked too.
- Whole-repository graphs (Table 4): very disconnected. Roughly a 2/3 vs 1/3 split between two-issue components and bigger ones. 80.6% of bigger components are trees, 62.9% are stars, average density 0.505, average assortativity about -0.1.
- Their conclusion from 80.6% trees: "transitive edges might not be explicitly contained" in the trackers (p. 6).
- Per category (Table 5):
  - General Relation has the highest transitivity (.121). The authors expected stronger links to be more transitive.
  - Duplication is simple: only 17.5% of components are complex (table prints 17.2), and these are often stars (76.4%). One original issue is linked to its duplicates, and the duplicates are not linked to each other.
  - Composition is the most tree-like. The text here says 90.1% of components are cycle-free, so 9.9% contain a cycle, which "might reveal wrong link usages" (p. 6). The abstract and the table say 97.7% trees. See weaknesses.
  - Composition has the lowest assortativity (-0.260): very hierarchical.
  - Temporal / Causal is tree-like but less star-shaped, so more chain-like.
- Summary: repositories look alike structurally; categories differ, but "the differences seem not strong enough to inform a link type prediction" (p. 6).

### 4. Link vs Link Type Prediction (RQ2) (p. 6-9)

**4.1.1 Models (p. 6-7)**

- DCCNN: dual-channel CNN of He et al. [16]. It stacks the two issues into one tensor of shape (300, 20, 2), so the pair is embedded together. Original code obtained from one author.
- SCCNN: single-channel CNN in the style of Deshmukh et al. [10] and Budhiraja et al. [7]. Each issue is embedded alone with input (300, 20, 1); the two embeddings are concatenated and fed to a dense network. The original code was not shared, so the authors built an SCCNN with the same layers as the DCCNN. So this is not a replication of any published SCCNN.
- Input: title and description. Preprocessing follows He et al.: stopword removal, lowercase, stemming, Word2Vec. Same hyperparameters as He et al.
- They say BERT models now do better but they kept Word2Vec to stay comparable with the original work.
- **How non-links are made:** "We also generated Non-Links, by randomly choosing from all closed issues without the resolution 'Duplicate'" (p. 7). Nothing more is said: not whether the two issues come from the same project, not how many pairs, not how they checked that a sampled pair is really unlinked.

**4.1.2 Data (p. 7)**

- 14 repositories. Mindville is excluded (46 links, a test set of 9 points).
- A model that predicted one class for everything or had infinite loss was marked "unable to learn" and that repository was dropped for that model. SCCNN: SecondLife. DCCNN: IntelDAOS, JFrog, SecondLife, Sonatype (the text says all have fewer than 5,000 links).
- Three classes: Duplication, Other-Links, Non-Links.
- One random 80/20 train-test split. The test set is balanced over the three classes.
- "Traditional" test set = Duplication + Non-Links only. "New" test set = adds Other-Links.

**4.1.3 Training sets (p. 7)**

- DvsNL: Duplication (1) vs Non-Links (0). The setup from the literature.
- DvsOLNL: Duplication (1) vs Other-Links + Non-Links (0).
- DOLvsNL: Duplication + Other-Links (1) vs Non-Links (0). This is plain "is there a link" prediction.
- Each training set is balanced, so not all Other-Links and Non-Links are used.

**4.1.4 Metrics (p. 7)**

- Precision, recall, F1 per class, accuracy, macro averages. Results are averaged over repositories.

**4.2 Results (p. 7-9)**

- DvsNL (Table 6): macro F1 on the traditional test set is .80 (SCCNN) and .74 (DCCNN). With Other-Links in the test set it falls by .09 and .07.
- 57.5% (SCCNN) and 44.2% (DCCNN) of Other-Links were classified as Duplication. Range across repositories: 17% to 85% (SCCNN), 32% to 77% (DCCNN).
- By category, share mistaken as Duplication (p. 7):
  - DCCNN: Composition 34%, General Relation 52%, Temporal / Causal 40%, Workflow 45%.
  - SCCNN: Composition 40%, General Relation 47%, Temporal / Causal 49%, Workflow 49%.
- DvsOLNL (Table 7): worse on the traditional test set than Table 6, better on the new one. The gap between the two test sets shrinks to .02 (SCCNN) and .01 (DCCNN) macro F1.
- DOLvsNL (Table 8): best average macro F1 on the new test set, .75 for SCCNN.
- Per repository (Table 9): the SCCNN trained for "linked vs not" is often best. Exceptions where the duplicate-specific setup is better or equal: Hyperledger, IntelDAOS, JFrog, Spring.
- Their interpretation (p. 8): either the SCCNN "duplicate" models are really link detectors, or people use links unclearly and there is a lot of mislabeling and undiscovered links. They cannot tell which.
- Performance varies strongly by repository, so approaches may need to be adapted per repository.
- No setup on Jira reached the Bugzilla numbers of He et al. [16], which were above 0.94 for Open Office, Eclipse and NetBeans (p. 9).

### 5. Discussion (p. 9-10)

**5.1 Summary of findings (p. 9)**

- Jira gives dedicated sections for default and custom link types; Bugzilla has three default types; GitHub links mostly through references in comments.
- General Relation links point to useful information in other issues. The authors suggest it is sometimes a placeholder for a more specific type. Example: ZOOKEEPER-3920 in Apache has a General Relation link to ZOOKEEPER-3466 and ZOOKEEPER-3828 while the comments discuss whether it should be a Duplication link.
- Duplicates give extra context that helps resolve the issue [42].
- The categories were used in all 15 repositories except 4 of 75 cases (5 categories × 15 repositories).
- Duplication and Temporal / Causal "should be transitive by definition" but are not in the data. Their explanation: people do not add links that can be inferred, to avoid crowding the issue page.
- "A high number of isolated issues could, for instance, indicate a lot of unknown or undocumented links" (p. 9).
- Current duplicate detectors are less accurate on Jira and cannot separate duplicates from other links. DCCNN was more robust than SCCNN. SCCNN works best as a general link detector.

**5.2 Implications for practitioners (p. 9)**

- Graph metrics on the issue graph could act as an "ITS health" monitor.
- A healthy graph could have minimal edges, correct direction, correct types and no conflicting sets (for example a directed cycle of Depend edges).
- Duplication components that are not stars may be a problem: there should be one original. Duplicates of duplicates may hide information from the developer who only looks at the original.
- Unused link types could be removed; similar types in one category could be merged.

**5.3 Implications for researchers (p. 9-10)**

- State-of-the-art duplicate detectors cannot classify Other-Links as non-duplicates in most Jira repositories. This should be checked on other datasets, since Bugzilla also has other link types.
- General advice for binary classifiers: test them in more realistic settings by trying to confuse them. Negatives should include items that are similar to positives but still negative (p. 10).
- A two-step approach (first "is there a link", then "which type") may be a good trade-off.
- Link quality, meaning the chance of human mistakes when setting links and types, should be taken into account per repository.
- Transitive links are rarely written down in Jira. This could be used to down-rank implicit links in recommendations.
- They call for more replication studies across trackers, and for redoing the analysis on link types instead of categories.

**5.4 Threats to validity (p. 10)**

- Not every link type can be placed in one category with certainty. Interviews with the stakeholders would be needed. Mitigated only by discussing examples.
- Links are made by hand. Missing and undiscovered links cannot be ruled out, and people do not always agree on which type to use. Example: CONJ-740 in MariaDB is recorded as the cause of CONJ-664, but a comment says it is a duplicate and the issue is closed as a duplicate.
- Private issues could not be accessed, so the data may not represent the full repositories.
- Some repositories (for example RedHat) store links in custom fields ("customfield_number") instead of custom link types. The authors searched many issues to find these fields.
- Only two model families, both similarity-based. Not tested on Bugzilla or GitHub, so generalization to other trackers is limited.

### 6. Related Work (p. 10-11)

- Zimmermann et al. [42]: duplicates are one of the most common problems in issue trackers. Herzig et al. [17]: 33.8% of 7,000 bug reports were misclassified as bugs.
- Fucci et al. [14]: information overload is a major challenge for Jira users; people want dependency identification support.
- Duplicate detection: Deshmukh et al. [10] report accuracy near 90% and recall rate near 80%; He et al. [16] up to 97%; Rocha et al. [31] split train and test along duplicate-cluster boundaries. All three use the Lazar et al. [21] Bugzilla data (Eclipse, Mozilla, NetBeans, OpenOffice).
- Thompson et al. [35]: work-breakdown links in Jira show "little consistency in the types and naming".
- Merten et al. [26]: traceability approaches apply poorly to issue trackers because of poor quality.
- "Tomova et al. [35]" (p. 11): seven open-source systems; the reason for choosing a link type is not always clear; Clone links mean high text similarity, but Relate links have varying text similarity and need more context. The reference number [35] is Thompson et al., and no Tomova entry appears in the reference list. See "To verify".
- Li et al. [22]: GitHub link categories (Dependent, Duplicate, Relevant, Referenced, Fixed, Enhanced, Other); Duplicate links are usually marked within the day.
- Deshpande et al. [11]: Requires and Refines links, F1 at least 75%. Cheng et al. [9]: Block links, F1 81%, AUC 97.5%.

### 7. Conclusion (p. 11)

- 30 link types in 15 organizations, five categories.
- Both model families fail to recognise Other-Links as non-duplicates.
- Suggested next steps: two-step models, detailed error analysis on datasets from different trackers, and using per-repository transitivity to remove implied links from recommendations.

### Acknowledgment and appendices (p. 11)

- Thanks Lloyd Montgomery for collecting the dataset. Funded by EU Horizon 2020 OpenReq (grant 732463) and DFG (MA 6149).
- There are no appendices. Pages 12-13 are references.

## Tables and figures explained

### Table 1 (p. 3): repositories

Only the rows we care about, plus totals. %Cov. = share of issues with at least one link. %CP = share of links that join issues from two different projects in the same repository.

| Repository | #Issues | #Links | #Types | %Cov. | %CP |
| --- | --- | --- | --- | --- | --- |
| Apache | 970,929 | 242,823 | 21 | 28.3% | 5.3% |
| MariaDB | 31,229 | 14,618 | 8 | 44.5% | 2.5% |
| MongoDB | 90,629 | 37,545 | 13 | 42.6% | 11.3% |
| Qt | 140,237 | 35,855 | 8 | 28.9% | 7.2% |
| Total | 2,103,146 | 607,208 | 171 | - | - |
| Average | - | - | 11.4 | 34.8% | 9.5% |

Other rows as printed: Hyperledger 27,914 / 16,225 / 8 / 55.1% / 4.6%; IntelDAOS 5,557 / 3,222 / 10 / 55.5% / -; JFrog 14,769 / 3,206 / 11 / 29.8% / 8.2%; Jira 265,343 / 98,122 / 19 / 47.7% / 43.9%; JiraEcosystem 40,602 / 10,911 / 18 / 32.8% / 6.8%; Mindville 2,134 / 44 / 4 / 4.0% / 4.6%; RedHat 315,797 / 106,200 / 18 / 38.9% / 23.4%; Sakai 49,204 / 19,057 / 7 / 42.2% / 1.4%; Sonatype 77,837 / 4,289 / 11 / 7.5% / 1.5%; Spring 69,100 / 14,461 / 9 / 25.6% / 10.0%; SecondLife 1,865 / 630 / 6 / 39.8% / 2.4%.

What it means for us:

- In Apache and Qt only about 28-29% of issues have any link. In MariaDB and MongoDB about 43-45%. A link-based relevance set can only cover the linked issues. The rest have no label, which is not the same as "nothing relevant exists".
- 5.3% cross-project links in Apache means about 95% of Apache links stay inside one project. So the "same project" half of our old rule agrees with what engineers link. The weak half is "shared component", which this paper does not test.
- These coverage numbers count all link types, including Subtask and Epic. Coverage for the types we would use (Duplicate, Relate, Cause) is lower. Table 5 gives the pooled picture.

### Table 2 (p. 3): the 30 cleaned link types

Columns: type, description, number of repositories using it, category. The ones relevant to relevance labels:

| Type | Repos | Category | Description (short) |
| --- | --- | --- | --- |
| Relate | 15 | Rel | Related in a general way, or people are unsure what the connection is |
| Duplicate | 14 | Dup | Same issue added again by accident |
| Clone | 12 | Dup | Issue duplicated on purpose, for example an old bug comes back in a new version |
| Depend | 10 | T/C | Cannot be resolved until another issue is resolved |
| Block | 8 | T/C | Same description as Depend |
| Cause | 7 | T/C | Issue A is at least a partial root cause of issue B |
| Fix | 3 | WFl | Resolving one issue fixes another as well |
| Breaks | 2 | WFl | An issue breaks the solution of another (a regression) |
| Backport | 1 | WFl | Same issue fixed in an older version |
| Replace | 1 | Dup | Created to replace an old one, often resolution is "Duplicate" |
| Trigger | 1 | WFl | While working on an issue, another issue was triggered |

Composition types (Subtask 14 repos, Epic 9, Incorporate 8, Split 8, Parent-Child 3) describe work breakdown, not similar problems. The remaining types are Bonfire Testing (6), Finish-finish (4), Supercede (4), Finish-Start (3), Follow (3), Documented (2), Implement (2), Start-Start (2), Test (2), Derive (1), Detail (1), Precede (1), Require (1), Start-Finish (1).

What it means: the Relate definition itself includes "stakeholders are unsure about the nature of the connection". Relate is a catch-all. Cause is the closest to an RCA relation, but it is a custom type in only 7 of 15 repositories.

### Table 3 (p. 5): share of each common link type per repository (% of that repository's links)

Our four repositories, plus the mean row. "-" means the type is not used (or not listed). "Coverage" here means the share of that repository's links that the ten listed types cover. It is not the issue coverage of Table 1.

| Repository | Relate | Subtask | Duplicate | Clone | Depend | Epic | Split | Block | Incorporate | Cause | Coverage |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Apache | 28.5 | 32.5 | 10.2 | 1.7 | 5.2 | 4.9 | - | 6.2 | 4.1 | 1.0 | 94.4 |
| MariaDB | 51.1 | 6.1 | 9.4 | - | - | 6.4 | 0.2 | 13.0 | 7.9 | 6.0 | 100.0 |
| MongoDB | 49.1 | 1.6 | 17.4 | 0.2 | 18.5 | 6.3 | 0.4 | - | - | 1.7 | 95.2 |
| Qt | 22.4 | 23.8 | 10.7 | - | 16.4 | 13.2 | 6.4 | - | - | - | 92.8 |
| Mean | 35.3 | 20.6 | 13.3 | 4.9 | 8.2 | 19.0 | 1.1 | 7.3 | 4.5 | 3.2 | 96.1 |
| Std. dev. | 14.8 | 14.1 | 9.2 | 5.5 | 6.4 | 21.2 | 2.2 | 4.9 | 3.0 | 1.9 | 3.6 |

The columns were rebuilt from positional text. I checked each row by summing the cells against the Coverage cell, and the number of non-empty cells per column against the "Projects" count in Table 2 (Duplicate 14, Clone 12, Cause 7). They match, so the column assignment should be right, but check against the PDF before citing a cell.

Other rows: Hyperledger Relate 17.1, Subtask 27.6, Duplicate 3.9, Clone 2.9, Epic 39.7, Split 0.5, Block 8.3; IntelDAOS 12.1, 5.8, 3.6, 4.5, Epic 65.7, Block 6.6; JFrog 27.2, 36.3, 19.9, 0.6, Depend 8.0, Incorporate 1.3 (other: Trigger); Jira 64.0, 2.5, 21.8, 2.8, Depend 0.1, Split 0.2, Block 1.0, Incorporate 2.5, Cause 1.8; JiraEcosystem 23.3, 20.4, 15.8, 1.8, Depend 1.1, Epic 23.3, Split 1.2, Block 5.9, Incorporate 1.8, Cause 3.8; Mindville Relate 43.2, Duplicate 38.6, Clone 15.9, Block 2.3; RedHat 26.6, 20.4, 5.1, 15.6, Split 0.1, Block 15.3, Incorporate 9.1, Cause 2.8 (other: Follow); Sakai 48.7, 17.6, 9.5, 4.8, Depend 12.9, Incorporate 6.7; SecondLife Relate 29.4, Subtask 49.8, Clone 7.6, Depend 4.4, Incorporate 2.2 (other: Parent-Child); Sonatype 38.8, 31.0, 7.9, Depend 3.7, Epic 0.2, Split 0.1, Cause 5.3 (other: Bonfire Testing, Fix, Supercede); Spring 47.7, 13.4, 12.1, 0.1, Depend 12.1, Epic 11.3 (other: Supercede).

What it means:

- The mean row is the average over the repositories that use the type, not the share of all 607,208 links. I checked: the nine Epic values average to 19.0. So "Epic 19%" does not mean Epic is 19% of all links. The text on p. 4 calls these numbers shares "of all links", which is loose.
- Rough link counts for our repositories. **These are my own estimates (share × #Links from Table 1), not numbers printed in the paper.** The shares may have been computed after cleaning, so treat them as order of magnitude:

| Repository | Relate | Duplicate | Cause | Depend + Block |
| --- | --- | --- | --- | --- |
| Apache | about 69,000 | about 24,800 | about 2,400 | about 27,700 |
| MariaDB | about 7,500 | about 1,400 | about 880 | about 1,900 |
| MongoDB | about 18,400 | about 6,500 | about 640 | about 6,900 |
| Qt | about 8,000 | about 3,800 | none listed | about 5,900 |

- Cause is small everywhere and absent in Qt. A "Cause-only" relevance set would be thin: under 1,000 links in MariaDB and MongoDB.
- Duplicate is 9-17% of links in our four repositories. Relate is the biggest pool but also the vaguest.
- In Apache, Subtask is the largest single type (32.5%). In Qt, Subtask + Epic + Split is 43.4%. These must be filtered out before using "has a link" as relevance.

### Figure 1 (p. 4): share of link categories per repository

The chart itself is lost in the text extraction. Only the averages in the text are known: Composition 36.6%, General Relation 35.3%, Duplication 16.8%, Temporal / Causal 11.4%, Workflow about 3.0%. Per-repository category shares cannot be recovered here.

### Figure 2 (p. 5): example graph shapes

Two example pictures: a star for Composition in Apache and a tree for Temporal / Causal in Qt. No numbers.

### Table 4 (p. 6): whole-graph metrics per repository (all link types together)

| Repository | %Iso. | %2C | %3C+ | Den. | %Tree | %Star | Asso. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Apache | 71.7 | 63.0 | 37.0 | .500 | 82.5 | 61.8 | -.061 |
| MariaDB | 55.5 | 60.3 | 39.7 | .543 | 75.1 | 57.1 | -.061 |
| MongoDB | 57.4 | 61.8 | 38.2 | .524 | 80.0 | 54.8 | .005 |
| Qt | 71.1 | 63.8 | 36.2 | .522 | 85.6 | 65.8 | -.157 |
| Mean | 65.1 | 62.8 | 37.2 | .505 | 80.6 | 62.9 | -.107 |
| Std. dev. | 15.0 | 12.6 | 12.6 | .052 | 7.6 | 11.6 | .079 |

- %Iso. is 100 minus the coverage of Table 1 (71.7 + 28.3 = 100 for Apache). It is the same fact shown twice.
- About 60-64% of linked groups in our repositories are just pairs. So for most linked issues there is exactly one "relevant" partner. A relevance set built from direct links will mostly have one positive per query.
- 75-86% of larger groups are trees. If A-B and B-C are linked, A-C is usually not linked. Direct links alone miss these implied pairs.

### Table 5 (p. 6): metrics per link category (pooled)

| Category | %Iso. | %2C | %3C+ | Den. | #Links | %Tree | %Star | Asso. | Tran. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rel. | 85.6 | 70.7 | 29.3 | .562 | 218,833 | 81.9 | 62.8 | .025 | .121 |
| Dup. | 92.6 | 82.8 | 17.2 | .558 | 98,178 | 88.5 | 76.4 | .003 | .050 |
| T/C | 94.7 | 73.5 | 26.5 | .496 | 84,236 | 84.4 | 63.7 | -.049 | .048 |
| Com. | 85.0 | 41.2 | 58.8 | .394 | 190,913 | 97.7 | 90.1 | -.260 | .002 |
| WFl | 98.9 | 84.5 | 15.5 | .490 | 15,048 | 82.5 | 75.6 | -.098 | .003 |

The header in the extracted text is scrambled. I mapped the columns using the text: Duplication stars 76.4% and Composition assortativity -0.260 (p. 6), Composition trees 97.7% (p. 1). Check against the PDF.

What it means:

- The five #Links values add up to exactly 607,208. As shares of all links (my arithmetic): Rel 36.0%, Com 31.4%, Dup 16.2%, T/C 13.9%, WFl 2.5%. These pooled shares differ from the per-repository averages in the text (Composition 36.6%), because the text averages over repositories.
- %Iso. per category is the strongest number for us. 92.6% of issues have no Duplication link, so only about 7.4% of issues have one. About 14.4% have a General Relation link and about 5.3% a Temporal / Causal link. Whether %Iso. is pooled over all issues or averaged over repositories is not stated.
- Duplication: 82.8% of components are pairs, and 76.4% of the larger ones are stars. Duplicates of one original are usually not linked to each other. Transitivity is only .050, although duplication is transitive by meaning. For a relevance set we should use connected components of Duplicate links, not only direct edges.
- General Relation transitivity .121 is the highest but still low: about 12% of "A relates to B, B relates to C" cases also have A-C linked.
- Temporal / Causal transitivity .048. A cause chain A→B→C is almost never closed with A-C.

### Tables 6, 7, 8 (p. 8): model results averaged over repositories

Each table has two blocks per test set. The model labels were lost in extraction. From the text (macro F1 .80 for SCCNN and .74 for DCCNN on the traditional set, p. 7) the first block is SCCNN and the second is DCCNN. Numbers in brackets are the change from the traditional test set to the new one.

| Training setup | Model | Macro F1, traditional test | Macro F1, new test | Accuracy, traditional → new | Duplication (or Linked) precision on new test |
| --- | --- | --- | --- | --- | --- |
| DvsNL (Table 6) | SCCNN | .80 | .71 (-.09) | .80 → .68 (-.12) | .52 (-.26) |
| DvsNL (Table 6) | DCCNN | .74 | .67 (-.07) | .74 → .68 (-.06) | .51 (-.25) |
| DvsOLNL (Table 7) | SCCNN | .75 | .73 (-.02) | .75 → .71 (-.04) | .55 (-.18) |
| DvsOLNL (Table 7) | DCCNN | .70 | .69 (-.01) | .70 → .70 (+/-0) | .54 (-.16) |
| DOLvsNL (Table 8) | SCCNN | .77 | .75 (-.02) | .76 → .74 (-.02) | Linked .88 (+.09) |
| DOLvsNL (Table 8) | DCCNN | .70 | .69 (-.01) | .70 → .68 (-.02) | Linked .83 (+.12) |

What it means:

- In the literature setup (DvsNL), duplicate recall does not change (.85 SCCNN, .70 DCCNN) but duplicate precision falls from .78 to .52 and from .76 to .51. About half of what the model calls "duplicate" on the new test set is not a duplicate. A model that scores .80 against random negatives is close to a coin flip on precision once related-but-different pairs are present.
- The 6% and 12% accuracy drops in the abstract are the -.06 and -.12 in the Table 6 accuracy column. They are absolute points, not relative.
- Training with Other-Links as negatives (DvsOLNL) only lifts duplicate precision to .55 / .54. The task stays hard. The smaller "drop" in Table 7 comes partly from the traditional score going down (.80 → .75), not only from the new score going up (.71 → .73).
- "Is there any link" (DOLvsNL) with SCCNN reaches macro F1 .75. Text similarity predicts "linked" better than it predicts the link type.
- The new test set is balanced over three classes, so in the DOLvsNL test two thirds of the pairs are "Linked". This inflates Linked precision (.88) compared with the Duplication precision in the other tables. The tables are not directly comparable on that column.
- Absolute levels are modest. The best macro F1 is .80, far below the 0.94+ reported on Bugzilla (p. 9).

### Table 9 (p. 8): F1 per repository, DvsOLNL vs DOLvsNL

The header prints "DvsNLOL"; the text calls it DvsOLNL. Which F1 (macro, or which test set) is not stated.

| Repository | SCCNN DvsOLNL | SCCNN DOLvsNL | DCCNN DvsOLNL | DCCNN DOLvsNL |
| --- | --- | --- | --- | --- |
| Apache | .77 | .85 | .69 | .73 |
| MariaDB | .69 | .70 | .65 | .65 |
| MongoDB | .70 | .80 | .63 | .65 |
| Qt | .77 | .81 | .69 | .69 |

Other rows: Hyperledger .71 / .67 / .71 / .67; IntelDAOS .65 / .61 / - / -; JFrog .66 / .64 / - / -; Jira .81 / .92 / .76 / .84; JiraEcosystem .64 / .66 / .69 / .62; RedHat .81 / .86 / .80 / .73; Sakai .71 / .74 / .66 / .65; Sonatype .75 / .85 / - (DCCNN failed); Spring .65 / .62 / .62 / .62.

What it means: in our four repositories "linked or not" is easier than "duplicate or not" for SCCNN (+.08 Apache, +.10 MongoDB, +.04 Qt, +.01 MariaDB). MariaDB is the hardest of the four at about .65-.70. These are single runs on one split, so differences of .01-.04 should not be read as real.

## Key findings to cite (with page numbers)

- The study covers 607,208 links connecting 698,790 issues in 15 public Jira repositories (p. 1); the repositories hold 2,103,146 issues in total (p. 3, Table 1).
- On average only 34.8% of issues have at least one link; Apache 28.3%, Qt 28.9%, MongoDB 42.6%, MariaDB 44.5% (p. 3, Table 1).
- About 90% of links stay inside one project; cross-project share is 5.3% in Apache, 2.5% in MariaDB, 11.3% in MongoDB, 7.2% in Qt (p. 3, Table 1).
- 75 raw link type names reduce to 30 distinct types and five categories (p. 4).
- Relate is the most used type, about 35% on average, and more than 47% of links in Jira, MariaDB, MongoDB, Sakai and Spring (p. 4).
- Duplicate links average 13.3% of a repository's links: Apache 10.2%, MariaDB 9.4%, MongoDB 17.4%, Qt 10.7% (p. 5, Table 3).
- Cause is used in 7 of 15 repositories (p. 3, Table 2); it is 6.0% of MariaDB links, 1.7% of MongoDB, 1.0% of Apache, and not listed for Qt (p. 5, Table 3).
- 97.6% of linked pairs have exactly one link type; the rest often conflict (for example Duplicate and Block) and were removed (p. 3).
- 92.6% of issues have no Duplication link; 82.8% of Duplication components are pairs; transitivity of Duplication is .050 (p. 6, Table 5).
- 80.6% of components with three or more issues are trees, so transitive links are mostly not written down (p. 6).
- A duplicate detector trained on Duplication vs random Non-Links labels 57.5% (SCCNN) and 44.2% (DCCNN) of other-type links as duplicates; per repository 17-85% and 32-77% (p. 7).
- Macro F1 falls from .80 to .71 (SCCNN) and from .74 to .67 (DCCNN) when other links are added to the test set; duplicate precision falls to .52 and .51 (p. 8, Table 6).
- Predicting "any link vs no link" gives the best average macro F1, .75 with SCCNN (p. 8, Table 8).
- The authors state they cannot rule out missing links and inconsistent use of link types (p. 10), and give MariaDB CONJ-740 / CONJ-664 as an example of a Cause link that a comment calls a duplicate (p. 10).

## Quotable sentences

The extracted text lost many spaces between words. The quotes below were re-spaced by me. Check the exact wording in the PDF before using them.

> "Two issues are related to each other in a general way or stakeholders are unsure about the nature of the connection." (p. 3, Table 2, description of Relate)

> "Issue A describes a problem that is at least a partial root cause for Issue B." (p. 3, Table 2, description of Cause)

> "Most linked issue pairs (97.6%) had only one link type." (p. 3)

> "It seems that either the SCCNN models for duplicate detection are rather link detection models or the stakeholders' usage of links is not clear and there exist a substantial amount of mislabeling and undiscovered links." (p. 8)

> "A high number of isolated issues could, for instance, indicate a lot of unknown or undocumented links." (p. 9)

> "The idea is simple: negative classes should explicitly include similar items to the positive class, which are still negative though." (p. 10)

> "The data is manually created and labeled by stakeholders. Therefore we cannot rule out the possibility of undiscovered and missing links as well as stakeholders not always agreeing on the way to use the link types." (p. 10)

## Methodology weaknesses and things glossed over

- **Link quality is never measured.** The paper says links can be missing or mislabeled and gives two anecdotes (ZOOKEEPER-3920 on p. 9, CONJ-740 on p. 10), but there is no sample-based estimate of how many links are wrong or missing. For us this means the paper supports the statement "links are imperfect" but gives no error rate to quote.
- **Non-links are assumed to be true negatives.** They are random pairs of closed issues whose resolution is not "Duplicate" (p. 7). With about 65% of issues unlinked and admitted missing links, some sampled non-links may be unrecorded duplicates or related issues. The size of this is unknown.
- **Non-link sampling is under-described.** Not stated: same project or any project, how many pairs, whether pairs are checked against existing links, whether issues that carry a Duplicate link but another resolution can appear. Random pairs across a 970k-issue Apache repository would be trivially dissimilar.
- **Single run, single split.** One random 80/20 split, no seeds, no variance, no significance test (p. 7). Per-repository differences in Table 9 are often .01-.04 and cannot be trusted.
- **Random split, not time-based and not by component.** Issues from the same duplicate cluster can sit in both train and test. The paper cites Rocha et al. [31], who split along cluster boundaries, but does not do it.
- **The SCCNN is not a published model.** It is the DCCNN layers reused in a single-channel form (p. 7). "State of the art" is a stretch for that arm.
- **Old text models.** Word2Vec + CNN. The authors say BERT models do better (p. 7). Whether transformer encoders or LLMs confuse link types the same way is not tested.
- **Balanced test sets.** Real ratios are extremely skewed towards non-links. Precision in a real retrieval setting would be far lower than the .5-.9 reported. No ranking metric (Recall@k, MRR) is reported, so the results do not transfer directly to retrieval.
- **Averages hide failures.** Repositories where a model could not learn are dropped from that model's average (SCCNN 13 repositories, DCCNN 10). The SCCNN and DCCNN averages are over different repository sets, so the two models are not compared on the same population.
- **Removing multi-links removes the most informative disagreement cases.** The 2.4% of pairs with two link types are exactly where people disagree. They were dropped without analysis.
- **Direction is thrown away.** All links are undirected (p. 3). For Cause, Depend and Block the direction is the meaning. A paper about causal links that ignores direction cannot say anything about cause vs effect.
- **Category mapping has no agreement score.** Three authors, discussion-based, no kappa. Five types were "ambivalent" (p. 2).
- **Category-level numbers mix very different types.** Duplication includes Clone, which is auto-created and nearly identical text. Temporal / Causal mixes Cause with scheduling links like Finish-Start. Results per type are not given.
- **Internal inconsistencies in the numbers:**
  - Apache issue count: 960,929 in the text (p. 2), 970,929 in Table 1 (p. 3).
  - Highest coverage: text says Hyperledger with 55.5% (p. 3); Table 1 gives Hyperledger 55.1% and IntelDAOS 55.5%.
  - Jira coverage: text says second highest, 55% (p. 3); Table 1 says 47.7%, and Table 4 gives 52.3% isolated, which agrees with 47.7%.
  - Mindville links: 44 in Table 1 (p. 3), 46 in the text (p. 4, p. 7).
  - Qt link types: 6 in the introduction (p. 1), 8 in Table 1 (p. 3).
  - Composition trees: 97.7% in the abstract and Table 5; the text on p. 6 says 90.1% are cycle-free, but 90.1 is the star column.
  - Duplication complex components: 17.5% in the text (p. 6), 17.2 in Table 5.
  - Table 7 prints "Non-Dup. .88 (-.10)" where the traditional value is .78, so the sign should be plus. Table 8 prints Non-Links precision ".75 (-.15)", which is the unchanged traditional value with a negative delta; with recall .81 and F1 .68 the real precision should be near .59.
  - Setup names vary: DvsOLNL, DvsNLOL, DvNLOL, DOLsNL.
- **Is 607,208 before or after cleaning?** Table 1 presents it as the dataset size, and the category counts in Table 5 sum to it exactly. But private-issue links and multi-links were removed for the analysis. The paper does not say how many links were removed.
- **No data period.** The paper does not say when the data was collected or what years it covers.
- **Coverage counts all link types.** The headline "35% of issues are linked" includes Subtask and Epic, which are bookkeeping. The share of issues with a problem-similarity link is much lower and is only visible indirectly in Table 5.

## Open questions the paper leaves

- How many links are wrong, and how many true links are missing, per repository and per type? — We could estimate this on a small sample (two raters on, say, 200 linked and 200 unlinked high-similarity pairs). This would directly answer R2.1 / R2.3.
- Do linked pairs actually help an engineer resolve the new issue? The paper says duplicates give useful context [42] but does not test usefulness for Relate or Cause. — This is our R1.1 question; link type could be a factor in our "when does retrieved memory help" analysis.
- How similar are Relate pairs compared with Duplicate and Cause pairs? Only the related-work section touches it (varying similarity for Relate, p. 11). — We can compute this on our corpus cheaply.
- Do modern encoders and LLM rerankers also confuse link types? — Our pipelines can be scored per link type.
- Per-type results inside each category (Duplicate vs Clone, Cause vs Depend vs Block) are missing. — We can report retrieval metrics per link type.
- What happens with a time-based split and realistic class imbalance? — Our retrieval setup is already "query a past corpus", so we cover it.
- Are unlinked high-similarity pairs really unrelated? — Needed before we use non-links as negatives. Engineers judging hard negatives (R2.3) would answer it.
- Does link direction matter for prediction (cause vs effect)? — Relevant if we use Cause links for RCA-style evaluation.

## How we can use it

- **Related-work sentence (draft):** "Lüders et al. (2022) studied 607,208 issue links across 15 public Jira repositories and found that only about 35% of issues carry any link, that Relate is the most common type, and that duplicate detectors trained against random non-links label about half of other linked pairs as duplicates. We therefore treat each link type as a separate relevance grade and do not use random unlinked pairs as our only negatives."
- **Method to borrow:**
  - The five-category mapping of 30 link types (Table 2). Use it to decide which Jira link types count as relevance: Duplication (Duplicate, Clone, Replace) as the strong grade, Cause (and maybe Fix, Breaks, Backport) as a causal grade, Relate as a weak grade, and exclude Composition (Subtask, Epic, Incorporate, Split, Parent-Child) and scheduling links.
  - The "new test set" idea: evaluate with a third class of similar-but-not-positive pairs. In our setting: Relate-linked or same-component issues as hard negatives for a Duplicate/Cause relevance target.
  - Their cleaning steps: drop links to private issues, treat pairs with two conflicting link types separately.
  - Graph facts for building the relevance set: take connected components of Duplicate links (stars, low transitivity), not only direct edges.
- **Compare with our results:**
  - Check what share of our Apache / MariaDB / MongoDB / Qt tickets have a usable link and compare with Table 1 (28.3%, 44.5%, 42.6%, 28.9%) and Table 3 shares. A large mismatch would mean our extraction misses links (for example RedHat-style custom fields, p. 10).
  - Report how often link-based relevance agrees with our old "same project + shared component" rule. Table 1 predicts high agreement on the project half (about 90-97% of links are within one project).
- **Weakness or reviewer comment of ours it helps fix:**
  - R2.1 (weak inferred relevance labels): links are a human-made relation with documented types and frequencies; this paper is the citation for their prevalence and meaning.
  - R2.3 (hard negatives): the paper shows that random negatives inflate scores (duplicate precision .78 → .52) and recommends similar-but-negative items. It supports our plan and also shows that Other-Links are a ready-made source of hard negatives.
  - R1.1 (usefulness of retrieved incidents): only indirect support. The paper says duplicates give context that helps resolution but measures no usefulness.
  - It also gives the caveats we must state: about two thirds of issues are unlinked, links are incomplete, Relate is vague, Cause is rare and absent in Qt, and link use differs by repository. Link-based relevance gives good precision but incomplete recall, so an unlinked retrieved ticket is "unjudged", not "irrelevant".

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about issue-tracker link metadata and text classifiers. It has no telemetry, tracing or agents. The only transferable idea is the evaluation habit: test a classifier or retriever against negatives that look like positives, not random ones.

## To verify

- Proceedings page range for the MSR '22 paper. Not printed in this file; `pages` left empty.
- arXiv id 2204.12893 was given as search metadata. It does not appear in the extracted text, so it is not confirmed here.
- Whether this file is the arXiv copy or the ACM camera-ready; the layout carries the ACM header, so page numbers likely match the published layout offset only.
- Table 3 and Table 5 column assignment. Both were rebuilt from positional text and cross-checked by row sums and by Table 2 counts, but should be checked against the PDF before any cell is cited.
- Tables 6-8: which block is SCCNN and which is DCCNN. Labels were lost; assigned from the text on p. 7.
- Table 9: the header is garbled ("DCCNNDvsNLOL DOLvsNL DvsNLOL DOLvsNL"), and the Sonatype row shows only one "/" for DCCNN. Which F1 and which test set the table reports is not stated.
- Figure 1 (category shares per repository) and Figure 2 are not recoverable from text. Per-repository category shares for Apache, MariaDB, MongoDB and Qt need the PDF or the replication package.
- The link counts per type for our four repositories in the Table 3 section are my own estimates (share × total links). Get exact counts from the replication package or from our own copy of the dataset.
- "Tomova et al. [35]" on p. 11: reference [35] is Thompson et al. and there is no Tomova entry in the reference list. Find the correct source before citing the claim that Relate links have varying textual similarity.
- All quotes were re-spaced from text with missing spaces. Check wording against the PDF.
- The number inconsistencies listed under weaknesses (Apache 960,929 vs 970,929; Mindville 44 vs 46; coverage statements; 97.7% vs 90.1%) should be checked in the PDF in case some come from extraction and not from the paper.
- Data collection period: not stated here. It should be in Montgomery et al. (2022).
