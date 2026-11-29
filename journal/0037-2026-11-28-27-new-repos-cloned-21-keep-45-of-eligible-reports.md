# 0037 · note · 27 new repos cloned; 21 keep (>=45% of eligible reports linked to a commit), 6 dropped; rebuild estimate ~47K scored reports

- **type:** note
- **date:** 2026-11-28T21:08-05:00
- **by:** claude
- **stage:** 1 Plan
- **engine:** 0.6.1

Keep: HDDS, OOZIE, WT, ARROW, NIFI, TS, OAK, LUCENE, FELIX, WFCORE, THRIFT, WICKET, OFBIZ, TEIID, DROOLS, CXF, AMQ, DAOS, KARAF, FAB, AXIS2 (14,776 eligible, 11,401 linked). Drop: FLEX 5%, JBPM 20%, MESOS 21%, SPR 25%, TRAFODION 29%, SQOOP 39%. Keys mostly in commit subjects. Repos total 21 GB; 265 GB disk free.

**Why:** Linkage below ~45% gives a biased subset of reports.

**Options rejected:** Keep all 27 (rejected: biased subsets); 70% threshold (would drop DAOS, KARAF, FAB, AXIS2).

**Evidence:** scratch/clone_and_link.json; docs/dataset-study-2026-11-28.md section 7
