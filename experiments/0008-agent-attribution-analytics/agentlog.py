"""agentlog: multi-agent attribution analytics from this repo's own git history.

This lab attributes every agent-made commit with an `Agent: <name>` git
trailer (and `Co-Authored-By: <name>` for multi-agent contributions) --
see LAB.md's "Git conventions". Nothing generic parses that convention,
because it's this lab's own; agentlog does, turning the commit history
itself into empirical data about how this lab has actually been operated,
per mission 0003's scope (mine this lab's own operational history as
primary data).

Usage:
  uv run python agentlog.py [repo-root]          human-readable report
  uv run python agentlog.py [repo-root] --json    machine-readable report
"""

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

RECORD_SEP = "\x1e"
FIELD_SEP = "\x1f"
AGENT_RE = re.compile(r"^Agent:\s*(.+)$", re.MULTILINE)
COAUTHOR_RE = re.compile(r"^Co-Authored-By:\s*(.+)$", re.MULTILINE)


def run_git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def load_commits(root: Path) -> list[dict]:
    log_format = f"%H{FIELD_SEP}%an{FIELD_SEP}%ad{FIELD_SEP}%s{FIELD_SEP}%b{RECORD_SEP}"
    raw = run_git(root, "log", f"--format={log_format}", "--date=short")

    commits = []
    for record in raw.split(RECORD_SEP):
        record = record.strip("\n")
        if not record.strip():
            continue
        commit_hash, author, date, subject, body = record.split(FIELD_SEP, 4)

        agent_match = AGENT_RE.search(body)
        agent = agent_match.group(1).strip() if agent_match else None
        co_authors = [m.strip() for m in COAUTHOR_RE.findall(body)]

        stat_raw = run_git(root, "show", "--numstat", "--format=", commit_hash)
        files_touched = 0
        insertions = 0
        deletions = 0
        for line in stat_raw.splitlines():
            if not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) != 3:
                continue
            added, removed, _path = parts
            files_touched += 1
            insertions += int(added) if added.isdigit() else 0
            deletions += int(removed) if removed.isdigit() else 0

        commits.append(
            {
                "hash": commit_hash[:10],
                "author": author,
                "date": date,
                "subject": subject,
                "agent": agent,
                "co_authors": co_authors,
                "files_touched": files_touched,
                "insertions": insertions,
                "deletions": deletions,
            }
        )
    commits.reverse()  # oldest first
    return commits


def summarize(commits: list[dict]) -> dict:
    by_identity = defaultdict(
        lambda: {
            "commits": 0,
            "insertions": 0,
            "deletions": 0,
            "files_touched": 0,
            "first_date": None,
            "last_date": None,
            "subjects": [],
            "co_authored_commits": 0,
        }
    )

    for c in commits:
        identity = c["agent"] or f"(unattributed: git author '{c['author']}')"
        entry = by_identity[identity]
        entry["commits"] += 1
        entry["insertions"] += c["insertions"]
        entry["deletions"] += c["deletions"]
        entry["files_touched"] += c["files_touched"]
        entry["subjects"].append(c["subject"])
        if entry["first_date"] is None:
            entry["first_date"] = c["date"]
        entry["last_date"] = c["date"]
        if c["co_authors"]:
            entry["co_authored_commits"] += 1
            for co in c["co_authors"]:
                co_entry = by_identity[f"{co} (co-author)"]
                co_entry["co_authored_commits"] += 1
                if co_entry["first_date"] is None:
                    co_entry["first_date"] = c["date"]
                co_entry["last_date"] = c["date"]

    return {
        "total_commits": len(commits),
        "by_identity": dict(by_identity),
        "commits": commits,
    }


def print_report(summary: dict) -> None:
    print(f"Total commits: {summary['total_commits']}\n")
    print(f"{'Identity':<45} {'Commits':>8} {'+lines':>8} {'-lines':>8} {'Files':>7}")
    print("-" * 80)
    for identity, stats in sorted(
        summary["by_identity"].items(), key=lambda kv: -kv[1]["commits"]
    ):
        print(
            f"{identity:<45} {stats['commits']:>8} {stats['insertions']:>8} "
            f"{stats['deletions']:>8} {stats['files_touched']:>7}"
        )
    print()
    for identity, stats in summary["by_identity"].items():
        if stats["commits"] == 0:
            continue
        print(f"## {identity}")
        print(f"  active {stats['first_date']} .. {stats['last_date']}")
        for subject in stats["subjects"]:
            print(f"  - {subject}")
        print()


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if a != "--json"]
    as_json = "--json" in argv[1:]
    root = Path(args[0]) if args else Path.cwd()
    if not root.is_dir():
        print(f"error: '{root}' is not a directory", file=sys.stderr)
        return 2

    commits = load_commits(root)
    summary = summarize(commits)

    if as_json:
        print(json.dumps(summary, indent=2))
    else:
        print_report(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
