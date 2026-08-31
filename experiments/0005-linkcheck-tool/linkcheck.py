"""linkcheck: finds broken relative links across a tree of Markdown files.

Usage: uv run python linkcheck.py [directory]   (defaults to the current directory)
Exit code: 0 if no broken links, 1 if it finds any (useful for a
pre-commit hook or a CI step).

Deliberate prototype scope (see this experiment's README.md):
- Only relative links of the form [text](path) and ![alt](path) -- does
  not validate external URLs (http/https), nor anchors (#section) inside
  the target file, only that the file/resource exists.
- Ignores fenced code blocks (``` ... ```) and single-backtick inline code
  spans, so Markdown-syntax examples inside documentation about Markdown
  aren't flagged as links. Double-backtick-delimited inline code (used to
  show a literal backtick) is a known, accepted gap -- not worth a full
  Markdown parser for this prototype's scope.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


@dataclass
class BrokenLink:
    source_file: Path
    target: str
    resolved: Path


def strip_code(text: str) -> str:
    text = FENCE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def is_external(target: str) -> bool:
    return target.startswith(
        ("http://", "https://", "mailto:", "tel:", "#")
    )


def resolve_target(source_file: Path, root: Path, target: str) -> Path:
    target_path = target.split("#", 1)[0]
    if not target_path:
        return None
    if target_path.startswith("/"):
        return (root / target_path.lstrip("/")).resolve()
    return (source_file.parent / target_path).resolve()


def check_tree(root: Path) -> list[BrokenLink]:
    broken = []
    for md_file in sorted(root.rglob("*.md")):
        text = strip_code(md_file.read_text(encoding="utf-8", errors="ignore"))
        for match in LINK_RE.finditer(text):
            target = match.group(1)
            if is_external(target):
                continue
            resolved = resolve_target(md_file, root, target)
            if resolved is None:
                continue
            if not resolved.exists():
                broken.append(BrokenLink(md_file, target, resolved))
    return broken


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.is_dir():
        print(f"error: '{root}' is not a directory", file=sys.stderr)
        return 2

    broken = check_tree(root)

    if not broken:
        total_files = len(list(root.rglob("*.md")))
        print(f"OK — no broken links ({total_files} .md files checked in {root})")
        return 0

    by_file: dict[Path, list[BrokenLink]] = {}
    for item in broken:
        by_file.setdefault(item.source_file, []).append(item)

    for source_file, items in by_file.items():
        print(f"{source_file.relative_to(root)}")
        for item in items:
            print(f"  ✗ [{item.target}] -> does not exist: {item.resolved}")

    print(f"\n{len(broken)} broken link(s) in {len(by_file)} file(s).")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
