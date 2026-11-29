"""T0.1 miner: WoL v2 log-bearing bug reports x git history -> reports with fix gold; PJD -> memory pools.

Ported from the Challenge 7 miner (industry-c7/scripts/mine_benchmark.py, build_memory_pools.py) so this
artifact stands alone. Same report rule and leak guards; changes, all from PLAN.md section 4:
  * 52 Jira keys in 48 repos (projects.py), Qt modules beyond qtbase;
  * memory = EVERY issue of the pool resolved at some time (any resolution, with or without logs or fix
    commits); fix files attached when the issue links to 1..MAX_FIX_COMMITS commits in the pool's repos;
  * epoch timestamps on reports and memory, and the reports' WoL log text kept for T0.2 signatures.

Outputs in experiments/t0_1/benchmark/:
  <project>.jsonl           reports
  <pool>-memory.jsonl       memory pool
  <pool>-dupclusters.json   {key: cluster id} from Duplicate-type links (union-find)
  datasheet.json            funnel per project, memory counts per pool

Usage:  python experiments/t0_1/mine.py --project all        (resumable: a finished project is skipped)
        python experiments/t0_1/mine.py --project kafka --force
Never run two miners at once: they share the git file-list caches in data/c7-repos/.
"""
from __future__ import annotations

import argparse, json, logging, re, subprocess, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from projects import PROJECTS, REPOS  # noqa: E402

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(message)s", datefmt="%H:%M:%S", force=True)
log = logging.getLogger("t0_1")

OUT = Path(__file__).resolve().parent / "benchmark"
MONGO = "mongodb://localhost:27017"
UNCERTAINTY_MAX = 0.05      # WoL authors' guidance
MAX_FIX_COMMITS = 10
MAX_COMMIT_SPAN_DAYS = 180  # later commits only mention the key
GOLD_MAX_FILES = 50         # bulk edits, not targeted fixes
MEM_TEXT_CHARS = 4000
GIT_SHOW_BATCH = 100
GIT_WORKERS = 16

# identical to the Challenge 7 rule (case-sensitive on purpose; see the original for the history)
TEST_PATH = re.compile(
    r"(^|/)(test|tests|Test|Tests|testing|mysql-test|unittest|jtest"
    r"|itest|itests|dbtest|dbtests|testsuite|testutil|testutils)(/|$)"
    r"|(^|/)(?:unit|integration|distributed|acceptance|functional|system"
    r"|upgrade|performance|benchmark)Test(/|$)"
    r"|Test\.(java|scala|cpp|cc|py|go)$"
    r"|(^|/)Test[A-Z]\w*\.(java|scala)$"
    r"|[_-][Tt]est\.(cpp|cc|c|py|go|js|ts)$"
    r"|(^|/)test_\w+\.(py|cpp|cc|go)$")
TRACE_PATTERNS = (
    re.compile(r"^\s+at [\w.$<>]+\(", re.M),
    re.compile(r"\.(?:c|cc|cpp|h|hpp|ic)\s*:\s*\d+"),
    re.compile(r"^#\d+\s+0x[0-9a-f]+", re.M),
    re.compile(r"mysqld got signal|stack_bottom", re.I),
    re.compile(r"^Traceback \(most recent call last\)", re.M),
    re.compile(r"^goroutine \d+ \[", re.M),
)
BODY_FIX_CUE = re.compile(
    r"(?:\bpatch\s+by\b[^\n]*?\bfor\b"
    r"|^[ \t]*(?:fixes|fix|closes|close|resolves|resolve)\b[:\s]+)"
    r"\s*((?:[A-Za-z]+-\d+[\s,]*(?:and\s+)?)+)", re.I | re.M)


def ts(s) -> int | None:
    """Jira time string or datetime -> epoch seconds (UTC)."""
    if not s:
        return None
    if isinstance(s, datetime):
        from calendar import timegm
        return timegm(s.timetuple())
    return int(datetime.strptime(s, "%Y-%m-%dT%H:%M:%S.%f%z").timestamp())


def run_git(git_dir: Path, *args: str, tries: int = 3) -> str:
    for attempt in range(tries):
        r = subprocess.run(["git", "--git-dir", str(git_dir), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode == 0:
            return r.stdout
        time.sleep(0.25 * (attempt + 1))
    raise RuntimeError(f"git {' '.join(args[:3])}: {r.stderr[:300]}")


def link_commits(cfg: dict) -> tuple[dict, Counter]:
    """key -> [{sha, ts, parent, subject}] on the default branch; reverts and merges dropped."""
    key_re = re.compile(r"\b((?:" + "|".join(cfg["prefixes"]) + r")-\d+)\b")
    dropped, linked = Counter(), defaultdict(list)
    out = run_git(cfg["git_dir"], "log", "--format=%H%x01%ct%x01%P%x01%s%x01"
                  "%(trailers:key=Fixes,valueonly,separator=;)%x01%b%x02")
    for rec in out.split("\x02"):
        if not rec.strip():
            continue
        try:
            sha, t, parents, subj, trailers, body = rec.strip("\n").split("\x01", 5)
        except ValueError:
            continue
        via = cfg["link_via"]
        src = subj if via == "subject" else trailers if via == "fixes_trailer" else \
            subj + " " + " ".join(BODY_FIX_CUE.findall(body))
        keys = set(key_re.findall(src))
        if not keys:
            continue
        if "revert" in subj.lower():
            dropped["revert_commits"] += 1
            continue
        if len(parents.split()) > 1:
            dropped["merge_commits"] += 1
            continue
        for k in keys:
            linked[k].append({"sha": sha, "ts": int(t), "parent": parents.split()[0] if parents.strip() else "",
                              "subject": subj})
    return linked, dropped


def clean_commits(commits: list) -> tuple[list | None, int]:
    """(sorted, capped, span-trimmed fix commits or None if over the cap, number trimmed by the span rule)."""
    commits = sorted(commits, key=lambda c: c["ts"])
    if not commits or len(commits) > MAX_FIX_COMMITS:
        return None, 0
    kept = [c for c in commits if c["ts"] - commits[0]["ts"] <= MAX_COMMIT_SPAN_DAYS * 86400]
    return kept, len(commits) - len(kept)


def is_src(path: str, ext: tuple) -> bool:
    """Source file of the project's languages, not a test (extension match is case-insensitive, as in C7)."""
    return path.lower().endswith(tuple(e.lower() for e in ext)) and not TEST_PATH.search(path)


def repo_owner(key: str, name: str, linked_by_repo: dict, members: list) -> str:
    """'ok' if this repo owns the key's fix; 'shared_history' if an earlier-listed repo has the identical commits
    (a repo merged into another, e.g. qtquickcontrols2 into qtdeclarative); 'several' if other repos hold
    different fix commits for the key."""
    mine = {c["sha"] for c in linked_by_repo[name][0].get(key, [])}
    for o in members:
        if o == name or key not in linked_by_repo[o][0]:
            continue
        other = {c["sha"] for c in linked_by_repo[o][0][key]}
        if other != mine:
            return "several"
        if members.index(o) < members.index(name):
            return "shared_history"
    return "ok"


def fetch_file_lists(git_dir: Path, shas: list[str], cache_path: Path) -> dict:
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    todo = [s for s in dict.fromkeys(shas) if s not in cache]
    log.info("  file lists: %d cached, %d to fetch", len(shas) - len(todo), len(todo))
    for i in range(0, len(todo), GIT_SHOW_BATCH):
        out = run_git(git_dir, "show", "--name-status", "--no-renames", "--format=%x02%H", *todo[i:i + GIT_SHOW_BATCH])
        for section in out.split("\x02"):
            lines = section.strip().splitlines()
            if lines:
                cache[lines[0].strip()] = [fl.split("\t", 1) for fl in lines[1:] if "\t" in fl]
        if (i // GIT_SHOW_BATCH) % 20 == 0:
            cache_path.write_text(json.dumps(cache), encoding="utf-8")
    cache_path.write_text(json.dumps(cache), encoding="utf-8")
    return cache


def gold_of(commits: list, cache: dict, ext: tuple) -> tuple[set, int]:
    gold, changed = set(), set()
    for c in commits:
        for status, path in cache.get(c["sha"], []):
            changed.add(path)
            if status.strip() == "M" and is_src(path, ext):
                gold.add(path)
    return gold, len(changed)


def topo_first(git_dir: Path, shas: list[str]) -> str | None:
    """A fix commit that no other fix commit precedes (timestamps lie after rebases). A DAG always has one,
    so this never returns None; for commits on divergent branches it picks the first in time order, and
    check (a) still guarantees no fix commit is inside the snapshot."""
    if len(shas) == 1:
        return shas[0]
    for c in shas:
        if not any(o != c and subprocess.run(["git", "--git-dir", str(git_dir), "merge-base", "--is-ancestor", o, c],
                                             capture_output=True).returncode == 0 for o in shas):
            return c
    return None


def scan_snapshot(git_dir: Path, sha: str, gold: frozenset, ext: tuple) -> tuple[int, frozenset] | None:
    try:
        paths = run_git(git_dir, "ls-tree", "-r", "--name-only", sha).splitlines()
    except RuntimeError:
        return None
    if not paths:
        return None
    n = sum(1 for p in paths if is_src(p, ext))
    return n, frozenset(gold - set(paths))


def mongo():
    from pymongo import MongoClient
    return MongoClient(MONGO)


def load_reports(cfg: dict) -> tuple[dict, Counter]:
    """Eligible reports: WoL v2, Bug, Fixed/Done, log-bearing, pred_uncertainty a real number <= 0.05,
    and the issue's own project key is one of the configured prefixes (tracker guard).
    NaN uncertainty is excluded: 'nan > 0.05' is False in Python, which silently kept 467 HIVE reports in
    the first run (and in the Challenge 7 miner); the Mongo query of the dataset study excluded them."""
    import math
    from urllib.parse import urlparse
    jira = mongo()["WoL_v2_gh_so"]["JIRA"]
    out, st = {}, Counter()
    # Different trackers reuse keys (MongoDB's KAFKA-145 vs Apache's KAFKA-145; Red Hat's HIVE-1372 vs Apache's),
    # and WoL holds both. Keep only the issue that lives on the project's own tracker host.
    host = urlparse(mongo()["JiraReposAnon"][cfg["tracker"]].find_one({}, {"self": 1})["self"]).netloc
    for d in jira.find({"key": {"$regex": "^(?:" + "|".join(cfg["prefixes"]) + ")-"},
                        "fields.issuetype.name": "Bug", "fields.resolution.name": {"$in": ["Fixed", "Done"]}},
                       {"key": 1, "has_log_msg": 1, "log_msg_count": 1, "pred_uncertainty": 1, "log_msgs.text": 1,
                        "fields.summary": 1, "fields.description": 1, "fields.created": 1,
                        "fields.resolutiondate": 1, "fields.components.name": 1, "fields.priority.name": 1,
                        "fields.project.key": 1, "self": 1}):
        if urlparse(d.get("self") or "").netloc != host:
            st["other_tracker_same_key"] += 1
            continue
        if not (d.get("has_log_msg") or (d.get("log_msg_count") or 0) > 0):
            st["no_log"] += 1
            continue
        u = d.get("pred_uncertainty")
        if not isinstance(u, (int, float)) or not math.isfinite(u):
            st["uncertainty_missing_or_nan"] += 1
            continue
        if u > UNCERTAINTY_MAX:
            st["uncertainty_over_max"] += 1
            continue
        f = d.get("fields") or {}
        if ((f.get("project") or {}).get("key")) not in cfg["prefixes"]:
            st["project_key_mismatch"] += 1
            continue
        if d["key"] in out:
            st["duplicate_key_in_wol"] += 1
            continue
        out[d["key"]] = dict(
            query_text=f"{f.get('summary') or ''}\n\n{f.get('description') or ''}",
            log_text="\n".join(m.get("text", "") for m in d.get("log_msgs") or []),
            created=f.get("created"), resolutiondate=f.get("resolutiondate"),
            priority=(f.get("priority") or {}).get("name"),
            components=[c.get("name") for c in f.get("components") or []])
    return out, st


def find_collection(cfg: dict) -> str:
    """The configured tracker, checked: it must hold the most issues of the prefix. Probing 'first collection
    with any match' picked wrong trackers for HIVE- and TS- (other trackers reuse those prefixes)."""
    db = mongo()["JiraReposAnon"]
    q = {"key": {"$regex": f"^{cfg['prefixes'][0]}-"}}
    counts = {c: db[c].count_documents(q) for c in db.list_collection_names()}
    best = max(counts, key=counts.get)
    if best != cfg["tracker"]:
        raise RuntimeError(f"{cfg['prefixes'][0]}: configured tracker {cfg['tracker']} but most issues are in {best} {counts}")
    return best


def mine_project(name: str, linked_by_repo: dict) -> dict:
    cfg = PROJECTS[name]
    funnel, extra = Counter(), Counter()
    reports, load_stats = load_reports(cfg)
    funnel["eligible_reports"] = len(reports)
    linked, dropped_commits = linked_by_repo[name]
    members = [n for n in PROJECTS if PROJECTS[n]["pool"] == cfg["pool"]]
    cands = {}
    for key in reports:
        raw = linked.get(key, [])
        if not raw:
            funnel["no_fix_commit"] += 1
            continue
        owner = repo_owner(key, name, linked_by_repo, members)
        if owner == "several":
            funnel["fix_in_several_repos"] += 1
            continue
        if owner == "shared_history":
            funnel["fix_in_shared_history_repo"] += 1
            continue
        commits, n_span = clean_commits(raw)
        extra["commits_dropped_span"] += n_span
        if commits is None:
            funnel[f"over_{MAX_FIX_COMMITS}_fix_commits"] += 1
            continue
        if not commits[0]["parent"]:
            funnel["root_commit_fix"] += 1
            continue
        cands[key] = commits
    funnel["linked"] = len(cands)

    cache = fetch_file_lists(cfg["git_dir"], [c["sha"] for cs in cands.values() for c in cs],
                             REPOS / f"cache-{name}.json")
    prepared = []
    with ThreadPoolExecutor(GIT_WORKERS) as ex:
        firsts = list(ex.map(lambda cs: topo_first(cfg["git_dir"], [c["sha"] for c in cs]), cands.values()))
    for (key, commits), first in zip(cands.items(), firsts):
        head = next(c for c in commits if c["sha"] == first)
        commits = [head] + [c for c in commits if c is not head]
        gold, n_changed = gold_of(commits, cache, cfg["src_ext"])
        prepared.append((key, commits, frozenset(gold), n_changed))
    with ThreadPoolExecutor(GIT_WORKERS) as ex:
        scans = list(ex.map(lambda p: scan_snapshot(cfg["git_dir"], p[1][0]["parent"], p[2], cfg["src_ext"]), prepared))

    rows = []
    for (key, commits, gold_all, n_changed), scan in zip(prepared, scans):
        if scan is None:
            funnel["snapshot_unreadable"] += 1
            continue
        n_universe, absent = scan
        gold = set(gold_all) - absent
        if not gold:
            funnel["no_source_gold"] += 1
            continue
        if len(gold) > GOLD_MAX_FILES:
            funnel[f"gold_over_{GOLD_MAX_FILES}_files"] += 1
            continue
        r = reports[key]
        text = r["query_text"] + "\n" + r["log_text"]
        rows.append(dict(
            project=name, pool=cfg["pool"], repo=cfg["git_dir"].name, issue_key=key,
            query_text=r["query_text"], log_text=r["log_text"],
            created=r["created"], created_ts=ts(r["created"]),
            resolutiondate=r["resolutiondate"], resolved_ts=ts(r["resolutiondate"]),
            priority=r["priority"], components=r["components"],
            n_fix_commits=len(commits), fix_sha=commits[0]["sha"], fix_shas=[c["sha"] for c in commits],
            fix_time=min(c["ts"] for c in commits), fix_subject=commits[0]["subject"],
            snapshot_sha=commits[0]["parent"], gold_files=sorted(gold), n_gold_absent=len(absent),
            n_all_changed_files=n_changed, n_universe=n_universe,
            has_stack_trace=any(p.search(text) for p in TRACE_PATTERNS),
            gold_named_in_text=any(Path(g).stem in text for g in gold)))
    funnel["final_reports"] = len(rows)
    extra["retroactive_fix_before_created"] = sum(1 for r in rows if r["fix_time"] < r["created_ts"])
    linkage = round(funnel["linked"] / max(funnel["eligible_reports"], 1), 4)
    with (OUT / f"{name}.jsonl").open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    log.info("%s: %d reports  %s", name, len(rows), dict(funnel))
    return dict(project=name, pool=cfg["pool"], prefixes=cfg["prefixes"], git_dir=cfg["git_dir"].name,
                git_head=run_git(cfg["git_dir"], "rev-parse", "HEAD").strip(), link_via=cfg["link_via"],
                funnel=dict(funnel), loader=dict(load_stats), extra=dict(extra), linkage_rate=linkage,
                dropped_commits=dict(dropped_commits),
                strata=dict(trace=sum(r["has_stack_trace"] for r in rows),
                            gold_named=sum(r["gold_named_in_text"] for r in rows),
                            single_commit=sum(r["n_fix_commits"] == 1 for r in rows)))


def union_find(pairs) -> dict:
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    return {k: find(k) for k in parent}


def build_pool(pool: str, linked_by_repo: dict) -> dict:
    """Every resolved issue of the pool's tracker keys. Fix files are stored PER COMMIT, so visible_memory() can
    attach only commits made before a report was filed. resolved_ts = FIRST resolution (Jira changelog), so an
    issue reopened later (typical for regressions) stays visible from its first fix on."""
    members = [n for n in PROJECTS if PROJECTS[n]["pool"] == pool]
    cfg0 = PROJECTS[members[0]]
    coll = mongo()["JiraReposAnon"][find_collection(cfg0)]
    # which repo fixed which key (a key linked in several repos gets no fix files)
    where = defaultdict(list)
    for n in members:
        for k, cs in linked_by_repo[n][0].items():
            if repo_owner(k, n, linked_by_repo, members) == "ok":
                where[k].append((n, cs))
            elif repo_owner(k, n, linked_by_repo, members) == "several":
                where[k].append((None, None))
    rows, dup_pairs, c = [], [], Counter()
    for d in coll.find({"key": {"$regex": "^(?:" + "|".join(cfg0["prefixes"]) + ")-"}},
                       {"key": 1, "fields.summary": 1, "fields.description": 1, "fields.created": 1,
                        "fields.resolutiondate": 1, "fields.resolution.name": 1, "fields.issuetype.name": 1,
                        "fields.issuelinks.type.name": 1, "fields.issuelinks.inwardIssue.key": 1,
                        "fields.issuelinks.outwardIssue.key": 1, "changelog.total": 1,
                        "changelog.histories.created": 1, "changelog.histories.items.field": 1,
                        "changelog.histories.items.to": 1, "changelog.histories.items.toString": 1}):
        c["tracker_issues"] += 1
        f = d.get("fields") or {}
        for L in f.get("issuelinks") or []:
            if "duplicat" in ((L.get("type") or {}).get("name") or "").lower():
                o = (L.get("inwardIssue") or L.get("outwardIssue") or {}).get("key")
                if o:
                    dup_pairs.append((d["key"], o))
        if not f.get("resolutiondate"):
            continue
        c["resolved"] += 1
        hist = (d.get("changelog") or {}).get("histories") or []
        if (d.get("changelog") or {}).get("total", 0) > len(hist):
            c["changelog_truncated"] += 1
        first = min((ts(h.get("created")) for h in hist for it in h.get("items") or []
                     if it.get("field") == "resolution" and (it.get("to") or it.get("toString"))), default=None)
        last = ts(f.get("resolutiondate"))
        if first is None:
            c["no_resolution_in_changelog"] += 1
        elif first < last:
            c["first_resolution_earlier_than_final"] += 1
        row = dict(key=d["key"], issuetype=(f.get("issuetype") or {}).get("name"),
                   resolution=(f.get("resolution") or {}).get("name"),
                   created_ts=ts(f.get("created")), resolved_ts=min(first or last, last),
                   resolved_final_ts=last,
                   summary=f.get("summary") or "", text=(f.get("description") or "")[:MEM_TEXT_CHARS],
                   repo=None, fix_commits=[])
        w = where.get(d["key"], [])
        if len(w) == 1:
            commits, _ = clean_commits(w[0][1])
            if commits:
                row.update(repo=PROJECTS[w[0][0]]["git_dir"].name, _proj=w[0][0], _commits=commits)
            else:
                c["memory_over_10_fix_commits"] += 1
        elif len(w) > 1:
            c["fix_in_several_repos"] += 1
        rows.append(row)
    for n in members:
        mine = [r for r in rows if r.get("_proj") == n]
        cache = fetch_file_lists(PROJECTS[n]["git_dir"], [x["sha"] for r in mine for x in r["_commits"]],
                                 REPOS / f"cache-{n}.json")
        for r in mine:
            r["fix_commits"] = [dict(sha=x["sha"], ts=x["ts"],
                                     gold=sorted(gold_of([x], cache, PROJECTS[n]["src_ext"])[0])) for x in r["_commits"]]
    with (OUT / f"{pool}-memory.jsonl").open("w", encoding="utf-8") as fh:
        for r in rows:
            r.pop("_proj", None), r.pop("_commits", None)
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    clusters = union_find(dup_pairs)
    (OUT / f"{pool}-dupclusters.json").write_text(json.dumps(clusters), encoding="utf-8")
    c.update(memory_rows=len(rows), with_fix_commits=sum(1 for r in rows if r["fix_commits"]),
             with_gold=sum(1 for r in rows if any(x["gold"] for x in r["fix_commits"])), dup_cluster_keys=len(clusters))
    log.info("pool %s: %s", pool, dict(c))
    return dict(c)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", nargs="+", required=True, help="project names or 'all'")
    ap.add_argument("--force", action="store_true", help="re-mine projects already in the datasheet")
    a = ap.parse_args()
    names = list(PROJECTS) if a.project == ["all"] else a.project
    OUT.mkdir(parents=True, exist_ok=True)
    sheet_path = OUT / "datasheet.json"
    sheet = json.loads(sheet_path.read_text(encoding="utf-8")) if sheet_path.exists() else {"projects": {}, "pools": {}}
    pools = list(dict.fromkeys(PROJECTS[n]["pool"] for n in names))
    for pool in pools:
        members = [n for n in PROJECTS if PROJECTS[n]["pool"] == pool]
        todo = [n for n in members if n in names and (a.force or n not in sheet["projects"])]
        if not todo and pool in sheet["pools"] and not a.force:
            log.info("skip pool %s (done)", pool)
            continue
        t0 = time.time()
        linked = {n: link_commits(PROJECTS[n]) for n in members}   # all repos of the pool: needed for the
        for n in todo:                                             # several-repos rule and for memory fixes
            sheet["projects"][n] = mine_project(n, linked)
            sheet_path.write_text(json.dumps(sheet, indent=1), encoding="utf-8")
        sheet["pools"][pool] = build_pool(pool, linked)
        sheet_path.write_text(json.dumps(sheet, indent=1), encoding="utf-8")
        log.info("pool %s done in %.0fs", pool, time.time() - t0)
    tot = sum(p["funnel"]["final_reports"] for p in sheet["projects"].values())
    log.info("ALL DONE: %d projects, %d reports", len(sheet["projects"]), tot)
    return 0


if __name__ == "__main__":
    sys.exit(main())
