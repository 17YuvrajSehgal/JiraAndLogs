"""The one memory view every later task uses (T0.2-T5.1). PLAN.md section 4.

An issue M is visible to report R (created at T) if
  * M was first resolved before T (first resolution from the Jira changelog, so an issue reopened later
    stays visible from its first fix on),
  * M is not R and not in R's duplicate cluster.
M's fix files are the union of its fix commits made before T (later commits are not attached; the issue
itself stays visible). Same gold rule as reports: modified non-test source files, and a fix touching more than
GOLD_MAX_FILES files is a bulk edit, so it gets no gold (flag `bulk_fix`).
"""
import json
from pathlib import Path

BENCH = Path(__file__).resolve().parent / "benchmark"
GOLD_MAX_FILES = 50


def load_pool(pool: str) -> tuple[list[dict], dict]:
    rows = [json.loads(line) for line in (BENCH / f"{pool}-memory.jsonl").open(encoding="utf-8")]
    rows.sort(key=lambda r: r["resolved_ts"])
    dups = json.loads((BENCH / f"{pool}-dupclusters.json").read_text(encoding="utf-8"))
    return rows, dups


def view(m: dict, T: int) -> dict:
    """M as known at time T: only fix commits made before T."""
    commits = [c for c in m["fix_commits"] if c["ts"] < T]
    gold = sorted({g for c in commits for g in c["gold"]})
    bulk = len(gold) > GOLD_MAX_FILES
    return dict(m, fix_commits=commits, gold_files=[] if bulk else gold, bulk_fix=bulk,
                fix_time=max((c["ts"] for c in commits), default=None))


def visible_memory(report: dict, rows: list[dict], dups: dict) -> list[dict]:
    T = report["created_ts"]
    key = report["issue_key"]
    cl = dups.get(key, key)
    out = []
    for m in rows:  # rows are sorted by resolved_ts
        if m["resolved_ts"] >= T:
            break
        if m["key"] == key or dups.get(m["key"], m["key"]) == cl:
            continue
        out.append(view(m, T))
    return out


if __name__ == "__main__":  # boundary self-test: python experiments/t0_1/memory.py
    T = 1_000_000
    rows = [dict(key="P-1", resolved_ts=T - 1, fix_commits=[dict(sha="a", ts=T - 5, gold=["x.java"]),
                                                             dict(sha="b", ts=T, gold=["y.java"])]),
            dict(key="P-2", resolved_ts=T, fix_commits=[]),
            dict(key="P-3", resolved_ts=T - 9, fix_commits=[dict(sha="c", ts=1, gold=[f"f{i}.java" for i in range(51)])]),
            dict(key="P-4", resolved_ts=T - 9, fix_commits=[]),
            dict(key="P-9", resolved_ts=T - 9, fix_commits=[])]
    rows.sort(key=lambda r: r["resolved_ts"])
    v = {m["key"]: m for m in visible_memory(dict(issue_key="P-9", created_ts=T), rows, {"P-4": "P-9", "P-9": "P-9"})}
    assert set(v) == {"P-1", "P-3"}, v.keys()            # P-2 resolved at T, P-4 duplicate, P-9 self
    assert v["P-1"]["gold_files"] == ["x.java"] and v["P-1"]["fix_time"] == T - 5   # commit at T not attached
    assert v["P-3"]["gold_files"] == [] and v["P-3"]["bulk_fix"]
    print("memory.py self-test OK")
