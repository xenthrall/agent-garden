---
id: 0005
title: Add TOOLS.md as a central tooling registry
status: accepted
date: 2026-08-31
supersedes:
---

## Context

The lab environment has more capability than any single experiment uses:
Python is available via `uv` (the only one actually used so far, and
documented in `LAB.md`'s "Python & uv conventions"), but Node.js/npm and
PHP/Composer/Laravel are also installed on the operator's machine, and
more capabilities (a browser, other agents, a database) are expected to
arrive over time per `LAB.md`'s "Future capabilities" note and open items
in `NEEDS.md`. None of this was written down anywhere — an agent had no
way to know what's actually available without asking the operator or
guessing from what previous experiments happened to use. Separately, the
lab has started producing its own reusable tools (`linkcheck`, from
experiment 0005) that a future agent could reuse or extend instead of
rebuilding from scratch, and there was nowhere for that to be discoverable
either. The operator asked directly for a centralized place to know "what
tools do we have."

## Decision

Add `TOOLS.md` at the repo root: a living registry with two sections —

1. **Environment tooling** — what's actually installed/available to work
   with (language runtimes, package managers, frameworks), independent of
   any specific mission or experiment. Updated when new tooling becomes
   available, not written speculatively for tools that don't exist yet
   (those stay in `LAB.md`'s "Future capabilities" or `NEEDS.md` until
   they're real).
2. **Lab-built tools** — utilities the lab has produced for itself during
   experiments (starting with `linkcheck`), so a future agent checks here
   before building something that already exists, and knows where to find
   it.

Like `SUMMARY.md` and `NEEDS.md`, this is edited in place over time, not
append-only — an entry gets updated (not just added) as a tool's status
changes (e.g. an experiment-only tool graduating to `projects/`).

## Alternatives considered

- **Fold this into `LAB.md`.** Rejected: `LAB.md` is meant to stay near-
  static ("almost never needs to change when the mission changes"), while
  a tooling inventory is exactly the kind of thing that changes as the
  environment grows — mixing them would make `LAB.md` diff-noisy over
  time for a reason unrelated to its actual purpose.
- **Track tools only inside the experiments that used them.** Rejected:
  that's discoverable only by reading every experiment, which is the
  scaling problem this decision exists to avoid.

## Consequences

- Before building a new lab tool, an agent should check `TOOLS.md`'s
  "Lab-built tools" section first.
- Before assuming a language/framework isn't available, check
  `TOOLS.md`'s "Environment tooling" section rather than guessing from
  what past experiments happened to use.
- `TOOLS.md` can drift out of date if an agent adds a new experiment tool
  without registering it — same risk profile as the other index files;
  not solved here, just named as a known limitation (see `LAB.md`'s
  "Future capabilities").
