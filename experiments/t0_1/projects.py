"""Project configs for the T0.1 re-mine (PLAN.md section 4, docs/rebuild-repo-plan.csv).

One entry = one git repo. `pool` = the memory pool (one issue tracker key set) the repo's reports search.
Several repos may share a pool: the Qt modules all fix QTBUG issues. A report whose fix commits sit in
more than one repo of its pool is dropped (counted as `fix_in_several_repos`).

link_via: "subject" (Apache convention), "fixes_trailer" (Qt: "Fixes: QTBUG-1"),
          "subject_or_body" (subject, plus body text after a fix cue: Cassandra, Fabric).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPOS = ROOT / "data/c7-repos"

JAVA = (".java",)
CPP = (".c", ".cc", ".cpp", ".h", ".hpp")


def P(prefixes, repo, ext, pool=None, via="subject", tracker="Apache"):
    prefixes = [prefixes] if isinstance(prefixes, str) else prefixes
    return dict(prefixes=prefixes, git_dir=REPOS / f"{repo}-full.git", src_ext=ext,
                pool=pool, link_via=via, tracker=tracker)


PROJECTS = {
    # ---- 27 Challenge 7 projects (same repo, extensions and link rule) ----
    "kafka": P("KAFKA", "kafka", (".java", ".scala")),
    "mariadb": P("MDEV", "mariadb", (".c", ".cc", ".cpp", ".h", ".hpp", ".ic", ".inl", ".yy"), tracker="MariaDB"),
    "mongodb": P("SERVER", "mongo", (".c", ".cpp", ".h", ".hpp", ".idl"), tracker="MongoDB"),
    "hive": P("HIVE", "hive", JAVA),
    "hadoop": P(["HADOOP", "HDFS", "YARN", "MAPREDUCE"], "hadoop", JAVA),
    "hbase": P("HBASE", "hbase", JAVA),
    "ambari": P("AMBARI", "ambari", (".java", ".py")),
    "cassandra": P("CASSANDRA", "cassandra", JAVA, via="subject_or_body"),
    "sakai": P("SAK", "sakai", JAVA, tracker="Sakai"),
    "spark": P("SPARK", "spark", (".scala", ".java")),
    "flink": P("FLINK", "flink", (".java", ".scala")),
    "groovy": P("GROOVY", "groovy", (".java", ".groovy")),
    "camel": P("CAMEL", "camel", JAVA),
    "phoenix": P("PHOENIX", "phoenix", JAVA),
    "impala": P("IMPALA", "impala", (".cc", ".h", ".java")),
    "infinispan": P("ISPN", "infinispan", JAVA, tracker="RedHat"),
    "ignite": P("IGNITE", "ignite", JAVA),
    "wildfly": P("WFLY", "wildfly", JAVA, tracker="RedHat"),
    "pdfbox": P("PDFBOX", "pdfbox", JAVA),
    "derby": P("DERBY", "derby", JAVA),
    "solr": P("SOLR", "solr", JAVA),
    "pig": P("PIG", "pig", JAVA),
    "geode": P("GEODE", "geode", JAVA),
    "drill": P("DRILL", "drill", JAVA),
    "keycloak": P("KEYCLOAK", "keycloak", JAVA, tracker="RedHat"),
    "beam": P("BEAM", "beam", (".java", ".go", ".py")),
    # Qt: QTBUG fixes land in many module repos; Challenge 7 mined qtbase only.
    "qt": P("QTBUG", "qtbase", (".cpp", ".h", ".c", ".hpp", ".mm", ".qml"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qt-qtdeclarative": P("QTBUG", "qtdeclarative", (".cpp", ".h", ".qml", ".js"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qt-qttools": P("QTBUG", "qttools", (".cpp", ".h"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qt-qtmultimedia": P("QTBUG", "qtmultimedia", (".cpp", ".h", ".mm"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qt-qtwebengine": P("QTBUG", "qtwebengine", (".cpp", ".h"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qt-qtquickcontrols2": P("QTBUG", "qtquickcontrols2", (".cpp", ".h", ".qml"), pool="qt", via="fixes_trailer", tracker="Qt"),
    "qtcreator": P("QTCREATORBUG", "qtbase_extra", (".cpp", ".h"), via="fixes_trailer", tracker="Qt"),
    # ---- 21 new projects, commit linkage >= 45% (scratch/clone_and_link.json) ----
    "fabric": P("FAB", "fab", (".go",), via="subject_or_body", tracker="Hyperledger"),
    "activemq": P("AMQ", "amq", JAVA),
    "axis2": P("AXIS2", "axis2", JAVA),
    "arrow": P("ARROW", "arrow", (".cc", ".h", ".cpp", ".c", ".java", ".py", ".pyx", ".go", ".rs", ".js", ".ts", ".rb", ".R", ".cs")),
    "daos": P("DAOS", "daos", (".c", ".h", ".go", ".py"), tracker="IntelDAOS"),
    "ozone": P("HDDS", "hdds", JAVA),
    "teiid": P("TEIID", "teiid", JAVA, tracker="RedHat"),
    "nifi": P("NIFI", "nifi", JAVA),
    "wiredtiger": P("WT", "wt", (".c", ".h", ".cpp", ".py"), tracker="MongoDB"),
    "oozie": P("OOZIE", "oozie", JAVA),
    "ofbiz": P("OFBIZ", "ofbiz", (".java", ".groovy")),
    "karaf": P("KARAF", "karaf", JAVA),
    "oak": P("OAK", "oak", JAVA),
    "cxf": P("CXF", "cxf", JAVA),
    "felix": P("FELIX", "felix", JAVA),
    "lucene": P("LUCENE", "lucene", JAVA),
    "wicket": P("WICKET", "wicket", JAVA),
    "trafficserver": P("TS", "ts", (".cc", ".h", ".c", ".cpp")),
    "drools": P("DROOLS", "drools", JAVA, tracker="RedHat"),
    "wildfly-core": P("WFCORE", "wfcore", JAVA, tracker="RedHat"),
    "thrift": P("THRIFT", "thrift", (".cpp", ".h", ".cc", ".c", ".java", ".py", ".go", ".rs", ".js", ".ts", ".rb", ".php", ".cs")),
}
for name, cfg in PROJECTS.items():
    cfg["pool"] = cfg["pool"] or name
