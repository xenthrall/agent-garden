# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened (most recent first)

Continued mission 0001 autonomously (operator said to keep working
without stopping) from the last checkpoint (`linkcheck`, validated as
useful, revenue-opportunity question left open):

1. **[Experiment 0006](experiments/0006-linkcheck-competitive-check/README.md)**
   (concluded, invalidated): ran the competitive check `linkcheck` was
   missing. Free, actively-maintained incumbents (`lychee`,
   `markdown-link-check`) already cover this space; no standalone paid
   product for it exists anywhere. `linkcheck` keeps its validated status
   as internal tooling — it's just not a product bet.
2. Surfaced a **distinct sub-pattern** from this: unlike candidates #1/#2
   (crowded because they were commonly *named* as opportunities), this one
   was crowded because it's a generic, mechanical dev tool — exactly the
   shape open source absorbs fast, for free. Added as an addendum to
   [knowledge/idea-discovery-bias.md](knowledge/idea-discovery-bias.md),
   with a sharper filter for the next portfolio pick: narrow to a
   specific, first-hand-known context, not "any developer would want
   this."
3. **[Experiment 0007](experiments/0007-lab-consistency-checker/README.md)**
   (concluded, validated): built `labcheck`, applying that filter
   directly — a tool checking this lab's *own* bespoke conventions
   (frontmatter validity, `INDEX.md` consistency, no duplicate IDs, valid
   mission references), which no generic competitor could exist for by
   construction. Found 3 real issues on its first run against this repo
   (0006/0007 not yet registered in `experiments/INDEX.md`), fixed as
   part of concluding it. Verified with the real repo first, then
   synthetic fixtures covering the check paths the real repo's current
   clean state didn't exercise (status drift, dangling mission reference,
   id/filename mismatch, invalid status value) — all four detected
   correctly.
4. Registered both tools in `TOOLS.md`, and added a `LAB.md` habit: run
   `labcheck` alongside `linkcheck` before closing a session if
   `missions/`/`experiments/` changed.

## How to run the lab's tools

```
uv run --project experiments/0005-linkcheck-tool python experiments/0005-linkcheck-tool/linkcheck.py .
uv run --project experiments/0007-lab-consistency-checker python experiments/0007-lab-consistency-checker/labcheck.py .
```
(from the repo root; both exit 1 if they find a problem). Both ran clean
against this repo as of this update.

## Suggested next step

Open strategic question for candidate #3 (portfolio of small products),
named explicitly in `SUMMARY.md`: keep adding tools narrowly specific to
this lab's own conventions (safe from the crowding bias, but with no
product upside by construction, per experiment 0007's Learnings) — or
look for a middle ground: narrow to *a* specific first-hand-known
context, just not necessarily this lab's own (which would need either the
operator's domain knowledge, per `NEEDS.md` item 1, or picking a
different, real, external context to build for).

Before starting: skim `experiments/INDEX.md`, `knowledge/INDEX.md`, and
`TOOLS.md`.

## Open questions / things not yet decided

- The strategic question above.
- Whether `linkcheck`/`labcheck` graduate toward `projects/` at some
  point, or stay one-off internal tools.
- Browser tooling and budget authorization remain open in `NEEDS.md`.
