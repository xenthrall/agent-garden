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
| `linkcheck` | Finds broken relative links across a tree of Markdown files. Run: `uv run --project experiments/0005-linkcheck-tool python experiments/0005-linkcheck-tool/linkcheck.py <dir>` (exit code 1 if it finds anything broken) | `experiments/0005-linkcheck-tool/` | Experiment-level tool, not graduated to `projects/`. Useful to run against this repo itself before closing a session if Markdown files changed. |
