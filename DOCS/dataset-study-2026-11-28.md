# Dataset study: WoL v2 and PJD v7 for the ARISE revision (2026-11-28)

Read-only study on the local MongoDB (`c7-mongo`). Scripts and raw outputs: `scratch/ds_funnel.py`,
`ds_funnel_report.py`, `ds_precedent.py`, `ds_symptom.py`, `ds_baseline.py` (outputs `scratch/ds_*.json`).
Scratch is not in git; the scripts move to the artifact if any number here goes into the paper.

## 1. What the data is

| | PJD v7 (`JiraReposAnon`) | WoL v2 Jira (`WoL_v2_gh_so.JIRA`) |
|---|---|---|
| issues | 2,686,282 in 16 trackers | 489,560 (all have log messages) |
| bugs | 1,521,015 | |
| fixed bugs (Fixed/Done) | 664,435 | 213,486 with logs |
| issues with any Jira link | 840,761 | |
| log + low extraction uncertainty (<=0.05) + fixed bug | | 171,601 docs, **168,494 unique keys** |

- WoL Jira is the log-bearing part of PJD plus a second import (128,779 docs with no tracker name,
  mostly Apache keys such as HIVE, HDFS, YARN). Only 50 keys overlap, so these are extra issues, not copies.
- Largest trackers: Apache (1.01M issues), Mojang (421K, but only 750 usable: game bug reports),
  RedHat (353K), Jira (275K), Qt (149K), MongoDB (137K).
- 74 projects have >= 500 usable reports; 170 have >= 200.
- Challenge 7 used 27 projects: 70,999 eligible reports, 38,001 after the git filters (53.5% yield).
  The two main losses were "no fix commit found" and "fix changed no source file".
- The Jira development panel (Apache `customfield_12314020`) shows 0 commits even for issues with a
  known fix commit (checked on KAFKA-10010), so fix links must come from git history, as in Challenge 7.

**Scale estimate (not measured):** if the other ~45 large projects keep a similar git yield, about
85,000-90,000 scored reports are possible. Each new project needs a git clone and a check of its
commit-message convention. Memory can use every resolved issue in the tracker (millions).

## 2. How often a precedent exists at filing time

Measured on the 38,001 Challenge 7 reports. An earlier issue counts only if it was resolved (and its fix
committed) before the new report was created, and it is not in the report's duplicate cluster.

| precedent definition | share of reports with one | notes |
|---|---|---|
| an earlier fix changed at least one of the same files | **92.3%** | median 22 such earlier issues; latest one median 14 days old |
| an earlier fix covered all the gold files | 69.9% | |
| an earlier fix is nearly the same change (Jaccard >= 0.5) | 65.4% | median age 66 days |
| an engineer linked the report to an earlier resolved issue | **10.6%** | Reference 1,914; Regression 706; Related 577; Problem/Incident 469 |

- Easy and hard reports (fixed file named in the text or not) look the same: 92.5% vs 92.1%.
- A random earlier issue of the same project shares a fixed file only 2.5% of the time (3.7% among
  the 50 most recent). So a precedent at file level always exists, but it is one needle among many.

**What it means:** "the same file was fixed before" is true for almost every report. It measures how
often a file breaks (a frequency prior), not whether the same problem happened before. It cannot be the
definition of a useful precedent (Q-011).

## 3. Symptom look-alikes: same error, different fix

On all 168,494 unique eligible reports (WoL logs):

| same symptom as an earlier resolved issue | reports with that symptom | earlier match exists |
|---|---|---|
| same exception class and same top stack frame | 61,132 | **21.9%** |
| same exception class only | 73,817 | 69.2% |
| same first log line (numbers masked) | 168,494 | 16.2% |

On the 38,001 Challenge 7 reports, when such a match exists, does it point to a fixed file of the new report?

| match type | reports with a match | match shares a fixed file |
|---|---|---|
| same exception + top frame | 3,024 | **20.8%** |
| same exception class | 11,964 | 26.6% |
| same first log line | 10,778 | 44.9% |
| engineer-made Jira link | 3,930 | **74.1%** |

**What it means:**
- The same error repeating is not rare (16-22% by strict rules), but **about 4 of 5 exact-signature
  look-alikes point to different code**. A memory that retrieves by symptom will often bring a
  misleading precedent. This is the "harm" case the literature never measured.
- Engineer links are rare (about 1 in 10) but precise (3 of 4 share a fixed file). They are a good
  external label for a "true precedent".
- So real reports split naturally into three groups: **true precedent** (linked, or same symptom and
  same fix), **look-alike** (same symptom, different fix), and **no precedent**.

## 3b. When engineers find the precedent (`scratch/ds_linktime.py`)

On the 4,035 C7 reports linked to an earlier resolved issue (link-add time found for 3,751, from the Jira changelog):

- 52% of links were added within 1 hour of filing (the reporter already knew).
- 19% were added more than 7 days later; p90 = 36 days. These are precedents people found late.
- Median resolution time is about the same with or without such a link (7.8 vs 7.2 days), so links
  alone do not show time savings.
- 706 of the links are typed "Regression".

## 4. Limits of this study

- Section 2 and the second table of section 3 use only the 27 Challenge 7 projects (they need fix files).
- The signature rule is a regex for Java-style traces; C/C++ projects (MariaDB, Qt, MongoDB) are under-counted.
- "First log line" is a crude template; a real log parser (Drain) would be better.
- The 20.8% vs 2.5% comparison is not exact: the first is "any of the matching issues", the second is one random issue.
- Links were followed only inside the same tracker.
- Nothing here was rater-checked.

## 5. Suggested idea for the paper

**Working title:** *When does the past repeat? Incident memory for log-bearing bug reports at scale.*

The data says memory is not "always useful": a true precedent is a minority case, and look-alikes are
common and mostly misleading. That is the paper. ARISE becomes the memory system under test, plus a new
part that decides when to trust what it retrieved.

- **RQ1 Prevalence.** How often does a true precedent exist at filing time, how old is it, and how does
  this vary across ~70 projects? Definitions from outside our team: engineer links and fix overlap.
- **RQ2 Look-alikes.** How often do retrievers (BM25, dense, ARISE) return look-alikes instead of true
  precedents, and which report features predict it?
- **RQ3 Effect.** Localization with no memory, a frequency prior, and memory, split by true precedent /
  look-alike / none. Does memory help in the first group and hurt in the second? Retrievers on all
  reports, 2-3 open LLMs on a sample.
- **RQ4 Knowing when to trust memory.** An ARISE gate that decides from the report and the retrieved set
  whether to use memory or abstain. Scored with a risk-coverage curve against the frequency prior.
- **RQ5 Human check.** Raters label a sample of precedent / look-alike pairs; report agreement.

Why this fits the reviews: real data with ground truth from git and from engineers (R1.3, self-defined
relevance); a measured harm case and an abstention result that prior memory papers do not have
(novelty); a frequency-prior arm, which Davies 2012 showed is needed.

Main risks: the gate (RQ4) may not beat a simple rule; the true-precedent group is small per project
(pool projects); overlap with INQUEST must be kept to "memory", not "localization".

## 6. Feasibility counts on all projects (`scratch/ds_links_all.py`, `ds_repo_plan.py`)

All 168,494 eligible reports (logs, low uncertainty, fixed Bug), engineer links only, no git:

- 11,916 (7.1%) link to an issue resolved before the report was filed.
- Link added within 1 hour of filing: 5,839. Added more than 7 days later: **1,980** (RQ2 pool). No link time: 926.
- Link typed "Regression": **1,453** (RQ3 pool), almost all in Apache projects (HDFS 220, HADOOP 190,
  YARN 145, HBASE 108, HIVE 97). Qt, MongoDB, MariaDB have no Regression link type. Other signals:
  901 reports carry a "regress*" label (MDEV 139, JBEAP 137), 860 say "regression" in the summary (QTBUG 120).
  These do not name the earlier issue; git (finding the commit that introduced the bug) would.

Projects with >= 500 eligible reports (75), by repo status (`docs/rebuild-repo-plan.csv`):

| status | projects | eligible | linked earlier | late > 7 days | Regression link |
|---|---|---|---|---|---|
| clone already on disk | 31 | 70,626 | 6,694 | 1,121 | 1,061 |
| public single repo, to clone | 24 | 17,856 | 940 | 164 | 162 |
| closed source (Atlassian, Minecraft, Red Hat products) | 10 | 10,836 | 914 | 104 | 14 |
| code split over many repos | 5 | 7,610 | 484 | 74 | 24 |
| repo or convention unsure | 5 | 4,109 | 203 | 34 | 0 |

**Correction to section 1:** the 85,000-90,000 estimate was too high. Many large trackers are closed
source. With the 31 projects on disk plus 24 new single-repo projects and a ~53% git yield, the rebuild
gives roughly **45,000-50,000** scored reports (estimate), about 25% more than Challenge 7. Most of the
link signal (75% of late-found cases, 84% of regression links) is already in the 31 projects on disk.
Closed-source projects can still be used for the link-only RQs (RQ1, RQ2), which need no code.

## 7. New repos: commit linkage (`scratch/clone_and_link.py`, results `scratch/clone_and_link.json`)

27 public repos cloned (treeless, bare) into `data/c7-repos/` (21 GB in total with the old clones).
Share of eligible reports whose Jira key appears in a commit message on the default branch:

- **Keep (>= 45% linked), 21 projects:** HDDS/Ozone 94%, OOZIE 94%, WT/WiredTiger 91%, ARROW 90%,
  NIFI 90%, TS 88%, OAK 87%, LUCENE 87%, FELIX 86%, WFCORE 85%, THRIFT 83%, WICKET 81%, OFBIZ 79%,
  TEIID 78%, DROOLS 73%, CXF 73%, AMQ 70%, DAOS 64%, KARAF 56%, FAB 51%, AXIS2 45%.
  Together 14,776 eligible reports, 11,401 linked to a commit (before the source-file check).
- **Drop (< 45%), 6 projects:** FLEX 5%, JBPM 20%, MESOS 21%, SPR 25% (Spring moved to GitHub issues),
  TRAFODION 29%, SQOOP 39%. A low rate means the linked reports are a biased subset, not a sample.
- Keys sit in the commit subject in almost all projects; only FAB, MESOS and SPR use the body often.

With Challenge 7's ~85% pass rate after linkage (source file changed, snapshot found), the new projects
add roughly 9,500-10,000 scored reports, so the rebuild total is about **47,000** (estimate).
