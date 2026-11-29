"""T0.1 'done when' check (PLAN.md section 8). Exit 0 only if every check passes.

(a) no fix commit of a report is reachable from its snapshot; every gold file exists in the snapshot;
    the snapshot has source files (n_universe > 0)
(b) memory time: the memory.py boundary self-test passes; every report's key is in its own pool with the SAME
    created_ts (an independent cross-check of pool, tracker and time zone); visible memory items were first
    resolved, and their attached fix commits made, before the report's creation
(c) visible memory never holds the report itself or a member of its duplicate cluster
(d) per project: the funnel adds up and final_reports equals the jsonl line count; per pool: memory file lines
    equal the datasheet count AND the number of resolved issues of the prefixes in PJD (an independent query);
    every config in projects.py is in the datasheet

Usage: python experiments/t0_1/check_benchmark.py [--project kafka ...]
"""
import argparse, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from memory import BENCH, load_pool, visible_memory  # noqa: E402
from projects import PROJECTS  # noqa: E402

STAGE1 = ("no_fix_commit", "fix_in_several_repos", "fix_in_shared_history_repo", "over_10_fix_commits",
          "root_commit_fix", "linked")
STAGE2 = ("snapshot_unreadable", "no_source_gold", "gold_over_50_files", "final_reports")


def git_ok(gd, *args):
    return subprocess.run(["git", "--git-dir", str(gd), *args], capture_output=True).returncode == 0


def check_a(name, rows):
    gd = PROJECTS[name]["git_dir"]

    def one(r):
        if r["n_universe"] <= 0:
            return f"{r['issue_key']}: n_universe 0"
        for s in r["fix_shas"]:
            if git_ok(gd, "merge-base", "--is-ancestor", s, r["snapshot_sha"]):
                return f"{r['issue_key']}: fix {s[:10]} is in the snapshot"
        tree = set(subprocess.run(["git", "--git-dir", str(gd), "ls-tree", "-r", "--name-only", r["snapshot_sha"]],
                                  capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.splitlines())
        miss = [g for g in r["gold_files"] if g not in tree]
        return f"{r['issue_key']}: gold absent {miss[0]}" if miss else None
    with ThreadPoolExecutor(12) as ex:
        return [b for b in ex.map(one, rows) if b]


def check_bc(rows, pool_rows, dups):
    bad = []
    by_key = {m["key"]: m for m in pool_rows}
    for r in rows:
        T, cl = r["created_ts"], dups.get(r["issue_key"], r["issue_key"])
        own = by_key.get(r["issue_key"])
        if own is None:
            bad.append(f"{r['issue_key']}: not in its pool {r['pool']}")
        elif own["created_ts"] != T:
            bad.append(f"{r['issue_key']}: created_ts {T} != pool {own['created_ts']}")
        for m in visible_memory(r, pool_rows, dups):
            if m["resolved_ts"] >= T or any(c["ts"] >= T for c in m["fix_commits"]):
                bad.append(f"{r['issue_key']}: future memory {m['key']}")
            if m["key"] == r["issue_key"] or dups.get(m["key"], m["key"]) == cl:
                bad.append(f"{r['issue_key']}: self or duplicate {m['key']}")
    return bad


def check_d(name, sheet, n_lines):
    f = sheet["projects"][name]["funnel"]
    g = lambda k: f.get(k, 0)
    bad = []
    if g("eligible_reports") != sum(g(k) for k in STAGE1):
        bad.append(f"{name}: stage-1 funnel does not add up {f}")
    if g("linked") != sum(g(k) for k in STAGE2):
        bad.append(f"{name}: stage-2 funnel does not add up {f}")
    if g("final_reports") != n_lines:
        bad.append(f"{name}: final_reports {g('final_reports')} != {n_lines} lines")
    return bad


def check_pools(sheet, pools_used):
    from pymongo import MongoClient
    db = MongoClient("mongodb://localhost:27017")["JiraReposAnon"]
    bad = [f"config {n} missing from datasheet" for n in PROJECTS if n not in sheet["projects"]]
    for pool in pools_used:
        cfg = next(c for c in PROJECTS.values() if c["pool"] == pool)
        n_file = sum(1 for _ in (BENCH / f"{pool}-memory.jsonl").open(encoding="utf-8"))
        n_pjd = db[cfg["tracker"]].count_documents({"key": {"$regex": "^(?:" + "|".join(cfg["prefixes"]) + ")-"},
                                                    "fields.resolutiondate": {"$ne": None}})
        if not (n_file == sheet["pools"][pool]["memory_rows"] == n_pjd):
            bad.append(f"pool {pool}: file {n_file}, datasheet {sheet['pools'][pool]['memory_rows']}, PJD {n_pjd}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", nargs="*")
    a = ap.parse_args()
    sheet = json.loads((BENCH / "datasheet.json").read_text(encoding="utf-8"))
    if subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "memory.py")]).returncode:
        print("memory.py self-test FAILED")
        return 1
    names = a.project or sorted(sheet["projects"])
    pools, total, fails = {}, 0, 0
    for name in names:
        rows = [json.loads(l) for l in (BENCH / f"{name}.jsonl").open(encoding="utf-8")]
        pool = PROJECTS[name]["pool"]
        if pool not in pools:
            pools[pool] = load_pool(pool)
        bad = check_a(name, rows) + check_bc(rows, *pools[pool]) + check_d(name, sheet, len(rows))
        total += len(rows)
        fails += len(bad)
        print(f"{name:22s} {len(rows):6d} reports  {'OK' if not bad else f'{len(bad)} FAIL'}")
        for b in bad[:3]:
            print("    ", b)
    pool_bad = check_pools(sheet, sorted(pools))
    for b in pool_bad:
        print("    ", b)
    fails += len(pool_bad)
    print(f"\n{len(names)} projects, {len(pools)} pools, {total} reports, {fails} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
