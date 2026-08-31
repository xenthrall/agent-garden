# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened (most recent first)

The operator asked for a lab-wide optimization pass to keep the lab from
becoming disorganized as it grows, with two concrete asks:

1. **A central tooling registry.** Added `TOOLS.md` at the repo root:
   environment tooling (Python via `uv` — the only one in active use so
   far; Node.js/npm and PHP/Composer/Laravel are installed but unused by
   any experiment yet) plus tools the lab has built for itself
   (`linkcheck`, so far). See
   [decision 0005](decisions/0005-tools-registry.md). Check it before
   assuming a tool isn't available, and before building something that
   might already exist.
2. **One language rule.** Only `SUMMARY.md` is Spanish; everything else
   in the lab (docs and code, including comments/CLI output) is English —
   see [decision 0004](decisions/0004-english-only-except-summary.md),
   which partially supersedes decision 0003's language choice. Translated
   `NEEDS.md` and the entire `linkcheck` experiment (README + source),
   which had drifted into Spanish. Re-verified `linkcheck` still passes
   its synthetic fixture and a full-repo scan after translation.

While doing this pass, found and fixed a real bug in `LAB.md` itself: a
duplicated section heading (a copy-paste artifact from an earlier session)
had left the `STATE.md` explanation mislabeled as "Human-facing digest" —
exactly the kind of drift this optimization pass exists to catch. Also
added a couple of `LAB.md` rules tying `TOOLS.md`/`linkcheck` into normal
end-of-session habits (run `linkcheck` before committing if Markdown
changed; check `TOOLS.md` before building something new).

This was lab-infrastructure work, not mission-0001 research — the
mission's own state (candidate #3/`linkcheck` validated as useful, not yet
validated as a revenue opportunity) is unchanged from before this pass.

## How to run linkcheck

```
uv run --project experiments/0005-linkcheck-tool python experiments/0005-linkcheck-tool/linkcheck.py .
```

## Suggested next step

Back to mission 0001: decide whether `linkcheck` is worth a competitive
check (is "Markdown link checker" already crowded, per
`knowledge/idea-discovery-bias.md`'s pattern?) before investing further,
or whether to add another low-risk portfolio entry instead — see
`knowledge/revenue-opportunity-candidates.md` candidate #3.

Before starting: skim `experiments/INDEX.md`, `knowledge/INDEX.md`, and
`TOOLS.md`.

## Open questions / things not yet decided

- Whether `linkcheck` graduates toward `projects/` at some point, or stays
  a one-off internal tool.
- Browser tooling and budget authorization remain open in `NEEDS.md`.
