---
id: 0004
title: Restrict Spanish to SUMMARY.md; everything else in English
status: accepted
date: 2026-08-31
supersedes: 0003
---

## Context

[Decision 0002](0002-mission-summary-file.md) put `SUMMARY.md` in Spanish,
reasoning that it's specifically for the human operator to read quickly.
[Decision 0003](0003-needs-file.md) then extended that same reasoning to
`NEEDS.md`, on the theory that anything operator-facing should match the
operator's language. In practice this produced two different languages
scattered across the lab's working files (`NEEDS.md` and, separately, an
experiment's README and its tool's own source code drifted into Spanish
too, following the mission content that had been in Spanish at the time).
The operator flagged this directly: mixed languages across the lab's own
documentation and code risk confusing future agents, and asked for a
single explicit rule.

## Decision

**Only `SUMMARY.md` is written in Spanish.** Every other file in this
lab — `LAB.md`, `README.md`, `MISSION.md`, `STATE.md`, `NEEDS.md`,
`TOOLS.md`, everything under `missions/`, `experiments/`, `knowledge/`,
`decisions/`, and all code (including comments and CLI/user-facing output
strings in tools the lab builds) — is written in English, regardless of
who it's nominally "for." `SUMMARY.md` stays the one deliberate exception,
because its entire purpose is being read quickly by the operator in their
own language; every other file is either agent-facing or, even when a
human might read it (`NEEDS.md`), part of the lab's single working
language so agents never have to guess which language a given file will
be in.

This partially supersedes [decision 0003](0003-needs-file.md): its
structural reasoning for `NEEDS.md` (living, prioritized, grounded-in-real-
blockers) still holds — only the language choice changes.

Concretely as part of adopting this decision: `NEEDS.md`, the linkcheck
experiment's `README.md`, and `linkcheck.py`'s docstring/comments/output
strings were translated to English.

## Alternatives considered

- **Let each file's author pick a language based on audience.** This is
  what led to the inconsistency being fixed here — rejected as
  unworkable at scale: "who's the audience" is a judgment call that will
  be made differently session to session.
- **English everywhere, including `SUMMARY.md`.** Rejected — the operator
  was explicit that `SUMMARY.md` existing in Spanish is what makes it fast
  for them to use; that's the file's entire reason for existing.

## Consequences

- Any future agent writing lab content should default to English without
  needing to ask, with the single named exception of `SUMMARY.md`.
- If `SUMMARY.md` ever needs to reference something precisely, prefer
  linking to the English source file over restating detail in Spanish —
  keeps the translation surface small and avoids the two versions
  drifting apart.
- Tools the lab builds should have English source, comments, and
  user-facing CLI text, even if the tool's *purpose* is aimed at a
  Spanish-speaking end user in some future product — that's a product
  decision to make explicitly later (e.g. via localization), not a
  default.
