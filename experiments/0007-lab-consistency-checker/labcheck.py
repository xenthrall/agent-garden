"""labcheck: checks this lab's own conventions, as documented in LAB.md.

Deliberately narrow to agent-garden's own frontmatter/ID/INDEX.md
conventions, not a generic Markdown or documentation linter -- that's
exactly the point (see this experiment's README.md).

Checks:
1. Every missions/NNNN-*.md and experiments/NNNN-*/ on disk has a matching
   row (by ID) in its INDEX.md ("orphans" -- built but never indexed).
2. Every mission/experiment file's frontmatter has the required fields,
   with an `id` matching its filename/directory number, and a `status`
   from the allowed set for its kind.
3. Where an INDEX.md row links to a real file, its Status column matches
   that file's actual frontmatter `status` (catches index drift, like
   forgetting to update INDEX.md after changing a file).
4. No two missions, and no two experiments, reuse the same ID.
5. Every experiment's `mission:` frontmatter field names an ID that
   actually appears in missions/INDEX.md.

Usage: uv run python labcheck.py [repo-root]   (defaults to the current
directory). Exit code 1 if any problem is found, 0 otherwise.
"""

import re
import sys
from pathlib import Path

MISSION_STATUSES = {"active", "paused", "concluded", "superseded"}
EXPERIMENT_STATUSES = {"proposed", "active", "concluded", "abandoned"}

ID_DIR_RE = re.compile(r"^(\d{4})-")
ID_CELL_RE = re.compile(r"(?:\[(\d{4})\]\([^)]+\)|^(\d{4})$)")


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    data = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip('"')
    return data


def find_numbered_items(directory: Path, is_dir: bool) -> dict[str, Path]:
    items = {}
    if not directory.is_dir():
        return items
    for child in directory.iterdir():
        if is_dir and not child.is_dir():
            continue
        if not is_dir and not (child.is_file() and child.suffix == ".md"):
            continue
        match = ID_DIR_RE.match(child.name)
        if match:
            items[match.group(1)] = child
    return items


def split_row(line: str) -> list[str]:
    cells = line.strip().split("|")
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip() for c in cells]


def parse_index_rows(index_path: Path) -> dict[str, str]:
    """Returns {id: status_text} for every row in an INDEX.md table.

    Finds the "Status" column by name from the header row, rather than
    assuming a fixed position -- missions/INDEX.md and experiments/INDEX.md
    have a different number of columns before Status.
    """
    if not index_path.exists():
        return {}
    lines = index_path.read_text(encoding="utf-8").splitlines()

    header_idx = None
    status_col = None
    for i, line in enumerate(lines):
        if line.strip().startswith("|") and "id" in line.lower():
            header_cells = [c.lower() for c in split_row(line)]
            if "status" in header_cells:
                header_idx = i
                status_col = header_cells.index("status")
                break
    if header_idx is None:
        return {}

    rows = {}
    for line in lines[header_idx + 2 :]:  # skip header + separator row
        if not line.strip().startswith("|"):
            break
        cells = split_row(line)
        if not cells or status_col >= len(cells):
            continue
        id_match = ID_CELL_RE.search(cells[0])
        if not id_match:
            continue
        item_id = id_match.group(1) or id_match.group(2)
        rows[item_id] = cells[status_col]
    return rows


def check(root: Path) -> list[str]:
    problems = []

    missions_dir = root / "missions"
    experiments_dir = root / "experiments"
    missions_index = parse_index_rows(missions_dir / "INDEX.md")
    experiments_index = parse_index_rows(experiments_dir / "INDEX.md")

    mission_files = find_numbered_items(missions_dir, is_dir=False)
    experiment_dirs = find_numbered_items(experiments_dir, is_dir=True)

    # 1. Orphans: on disk but not indexed.
    for item_id, path in mission_files.items():
        if item_id not in missions_index:
            problems.append(f"orphan: {path.relative_to(root)} has no row in missions/INDEX.md")
    for item_id, path in experiment_dirs.items():
        if item_id not in experiments_index:
            problems.append(f"orphan: {path.relative_to(root)} has no row in experiments/INDEX.md")

    # 2 & 4: frontmatter validity + duplicate IDs (duplicates aren't
    # possible from find_numbered_items, since it's keyed by ID off the
    # filesystem -- a real duplicate would be two directories sharing a
    # prefix, which the OS already prevents. Kept as an explicit check on
    # the *frontmatter* id field instead, which can drift independently
    # of the filename.)
    seen_mission_ids = {}
    for item_id, path in mission_files.items():
        fm = parse_frontmatter(path.read_text(encoding="utf-8"))
        if fm.get("id") != item_id:
            problems.append(f"{path.relative_to(root)}: frontmatter id '{fm.get('id')}' does not match filename id '{item_id}'")
        if fm.get("id") in seen_mission_ids:
            problems.append(f"duplicate mission id '{fm.get('id')}': {path.relative_to(root)} and {seen_mission_ids[fm.get('id')]}")
        else:
            seen_mission_ids[fm.get("id")] = path.relative_to(root)
        status = fm.get("status")
        if status not in MISSION_STATUSES:
            problems.append(f"{path.relative_to(root)}: status '{status}' is not one of {sorted(MISSION_STATUSES)}")
        if item_id in missions_index and status and missions_index[item_id].lower() != status.lower():
            problems.append(
                f"status drift: missions/INDEX.md says '{missions_index[item_id]}' for {item_id}, "
                f"frontmatter says '{status}'"
            )

    seen_experiment_ids = {}
    for item_id, path in experiment_dirs.items():
        readme = path / "README.md"
        if not readme.exists():
            problems.append(f"{path.relative_to(root)}: missing README.md")
            continue
        fm = parse_frontmatter(readme.read_text(encoding="utf-8"))
        if fm.get("id") != item_id:
            problems.append(f"{readme.relative_to(root)}: frontmatter id '{fm.get('id')}' does not match directory id '{item_id}'")
        if fm.get("id") in seen_experiment_ids:
            problems.append(f"duplicate experiment id '{fm.get('id')}': {path.relative_to(root)} and {seen_experiment_ids[fm.get('id')]}")
        else:
            seen_experiment_ids[fm.get("id")] = path.relative_to(root)
        status = fm.get("status")
        if status not in EXPERIMENT_STATUSES:
            problems.append(f"{readme.relative_to(root)}: status '{status}' is not one of {sorted(EXPERIMENT_STATUSES)}")
        if item_id in experiments_index and status and experiments_index[item_id].lower() != status.lower():
            problems.append(
                f"status drift: experiments/INDEX.md says '{experiments_index[item_id]}' for {item_id}, "
                f"frontmatter says '{status}'"
            )

        # 5. mission reference validity
        mission_ref = fm.get("mission")
        if mission_ref and mission_ref not in missions_index:
            problems.append(
                f"{readme.relative_to(root)}: references mission '{mission_ref}', "
                f"which has no row in missions/INDEX.md"
            )

    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.is_dir():
        print(f"error: '{root}' is not a directory", file=sys.stderr)
        return 2

    problems = check(root)

    if not problems:
        print("OK — lab conventions consistent (missions/, experiments/ frontmatter and INDEX.md)")
        return 0

    for problem in problems:
        print(f"✗ {problem}")
    print(f"\n{len(problems)} problem(s) found.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
