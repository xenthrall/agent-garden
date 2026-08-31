# Tools

A registry of what's actually available to work with in this lab — check
here before assuming a language/framework isn't available, and before
building a new lab tool that might already exist. See
[decision 0005](decisions/0005-tools-registry.md) for why this file
exists.

This is a living document: update it in place when new environment
tooling becomes available, or when the lab builds something reusable.
Don't add speculative rows for tools that don't exist yet — those belong
in `LAB.md`'s "Future capabilities" section or `NEEDS.md` until they're
real.

## Environment tooling

What's installed and usable in this environment, independent of any
specific mission.

| Tool | What it's for | Convention |
|---|---|---|
| Python, via [`uv`](https://docs.astral.sh/uv/) | Primary language for lab experiments and prototypes | See `LAB.md` → "Python & `uv` conventions": one `uv` project per experiment, no shared/global environment, `uv.lock` committed |
| Node.js / npm | Available on the operator's machine | Not yet used by any experiment in this lab; no lab-specific convention established yet — if a future experiment needs it, start one and document the convention here |
| PHP / Composer / Laravel | Available on the operator's machine | Not yet used within this lab (the operator's own Laravel-based projects live outside this repository) |

## Lab-built tools

Utilities the lab has produced for itself while running experiments.
Check here before rebuilding something that already exists.

| Tool | What it does | Where | Status |
|---|---|---|---|
| `linkcheck` | Finds broken relative links across a tree of Markdown files. Run: `uv run --project experiments/0005-linkcheck-tool python experiments/0005-linkcheck-tool/linkcheck.py <dir>` (exit code 1 if it finds anything broken) | `experiments/0005-linkcheck-tool/` | Experiment-level tool, not graduated to `projects/`. Checked competitively (experiment 0006) and invalidated as a revenue opportunity — free incumbents (`lychee`, `markdown-link-check`) already cover it — but still validated as useful; run it against this repo before closing a session if Markdown files changed. |
| `labcheck` | Checks this lab's own conventions: every `missions/`/`experiments/` item is indexed in its `INDEX.md`, frontmatter `id`/`status` are valid and match the filename, `INDEX.md` status matches frontmatter status, no duplicate IDs, every experiment's `mission:` reference exists. Run: `uv run --project experiments/0007-lab-consistency-checker python experiments/0007-lab-consistency-checker/labcheck.py <repo-root>` (exit code 1 if it finds anything) | `experiments/0007-lab-consistency-checker/` | Experiment-level tool, not graduated to `projects/`. Deliberately lab-specific (no generic-tool competition to check against) — run alongside `linkcheck` before closing a session if `missions/`/`experiments/` changed. |
| `agentlog` | Parses this repo's own `git log`, extracting the `Agent:`/`Co-Authored-By:` trailers plus per-commit files/insertions/deletions, and aggregates per-identity totals. Run: `uv run --project experiments/0008-agent-attribution-analytics python experiments/0008-agent-attribution-analytics/agentlog.py <repo-root>` (add `--json` for machine-readable output) | `experiments/0008-agent-attribution-analytics/` | Experiment-level tool, not graduated to `projects/`. Verified against `git log --shortstat`'s independently computed totals. Most valuable re-run periodically to track how the lab's own operation changes over time (see experiment 0008's Next section). |
