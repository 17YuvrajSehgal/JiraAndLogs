# 0029 · note · Raw data restored into a new c7-mongo container: PJD v7 (2,686,282 issues) and WoL v2 JIRA (489,560)

- **type:** note
- **date:** 2026-11-28T19:47-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.6.1

Direction B (Q-007) needs the full trackers. Old c7-mongo container was gone. New container c7-mongo (mongo:7.0.48, port 127.0.0.1:27017, volume c7-mongo-data, WiredTiger cache 4 GB, data/ mounted read-only). Restored data/c7-dumps/pjd.archive into JiraReposAnon: 16 collections, 2,686,282 documents, 0 failures (Apache 1,014,926; Mojang 420,819; RedHat 353,000; Jira 274,545). Restored only WoL_v2_gh_so.JIRA from data/WoL/WoL_v2_jira_gh_so.archive.gz: 489,560 documents, 0 failures; same count as the Trillium backup DOC_COUNTS. GitHub and SO parts skipped (not Jira issues, ~80 GB). Database names match the industry-c7 scripts.

**Why:** Feasibility counts for Q-010 need both datasets in MongoDB.

**Options rejected:** Copy WoL JIRA dump from Trillium backup (not needed: full dump is in data/WoL); restore GitHub/SO too (not needed, disk).

**Evidence:** mongorestore summary lines; WoL count matches Trillium DOC_COUNTS (489,560)
