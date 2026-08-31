---
id: 0002
title: Add a human-facing mission summary file
status: accepted
date: 2026-08-31
supersedes:
---

## Context

`missions/INDEX.md` is a one-line-per-mission table (id, title, status,
dates) — good for scanning, useless for actually understanding what
happened. The full detail lives spread across a mission file, its
experiments, and the knowledge files those experiments produced. The lab's
human operator asked for a way to quickly catch up on what has happened in
the lab without reading all of that, but explicitly *not* a summary written
mechanically for every mission regardless of whether there's anything to
say — only when a mission has reached a point actually worth summarizing.

## Decision

Add `SUMMARY.md` at the repo root: one section per mission, written in
prose (not a table), each a short human-readable account of what was tried,
what was found, and where things stand. Unlike `STATE.md` (rewritten
constantly, "you are here") or `missions/INDEX.md` (mechanical, always
current), `SUMMARY.md` entries are added/updated only when a mission hits a
point genuinely worth reporting — it concludes, or a real milestone/finding/
pivot happens — not on every commit or every progress-log line. A mission
with only setup and no real result yet gets no entry until it has one.

`SUMMARY.md` is written in Spanish, matching the language the lab's
operator uses to communicate with agents, since its explicit purpose is
being read quickly by that person — unlike the rest of the lab's docs
(`LAB.md`, templates, etc.), which stay in English as they're written for
agents, not for this specific human-readability purpose.

## Alternatives considered

- **Put the summary inside each mission file's own "Outcome" section.**
  Rejected as the sole mechanism: it works once a mission concludes, but
  gives no single place to see *all* missions at a glance, which was the
  actual ask.
- **Auto-generate summaries from experiment/knowledge content.** Rejected
  as unnecessary tooling for the current scale (one mission, one concluded
  experiment) — a hand-written prose summary, updated at real milestones,
  is simpler and more honest about what actually mattered.

## Consequences

- Every future agent, when a mission concludes or has a real milestone,
  should add/update the relevant section of `SUMMARY.md` as part of closing
  out that work — not just update `missions/INDEX.md`.
- `SUMMARY.md` can go stale relative to `missions/`/`experiments/` if an
  agent forgets it; it is not authoritative (the mission/experiment files
  are) — it's a convenience index. Noted in `LAB.md`.
- Because it's a running narrative, expect to edit past entries in place
  when a mission's story continues, rather than only appending — unlike the
  append-only records elsewhere in the lab.
