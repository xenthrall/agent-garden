---
id: 0003
title: Add a living needs/asks file for the lab's operator
status: superseded
date: 2026-08-31
supersedes:
---

## Context

Three experiments in, agents have already hit real capability walls: no
way to reach practitioner-level or non-English/offline signal (see
[knowledge/idea-discovery-bias.md](../knowledge/idea-discovery-bias.md)),
no way to publish or test anything with real users, no authorized way to
spend money on tools or hosting. `LAB.md`'s "Future capabilities" section
captures this kind of thing, but it's a terse, agent-facing running note —
not something meant to be read by the human operator as an actionable ask
list. The operator directly requested a place where agents say what they
need to keep the lab scaling — tools, knowledge, or anything else — so they
can decide what to provide.

## Decision

Add `NEEDS.md` at the repo root: a living, prioritized, Spanish-language
list (same rationale as [decision 0002](0002-mission-summary-file.md) for
`SUMMARY.md`) of concrete things the lab needs to keep progressing —
grouped as tools/access, resources (budget/hosting), and decisions only the
operator can make (success criteria, domain knowledge/contacts). Entries
must be grounded in an actual blocker hit during real work, not speculative
wishlisting — cite the experiment/knowledge file that surfaced the need.
When something is provided or resolved, mark it resolved in place (with
what was granted and when) rather than deleting it, so the file also
tracks what's already been asked for and what came of it.

## Alternatives considered

- **Fold this into `LAB.md`'s "Future capabilities" section.** Rejected:
  that section is deliberately terse and agent-facing ("don't build this
  now, just remember it exists"); the operator asked for something they'd
  actually read and act on, which needs framing, priority, and rationale a
  bullet list doesn't give.
- **Raise needs ad hoc in conversation only, no file.** Rejected: needs
  identified in one session would be invisible to the next agent and to
  the operator outside that conversation, defeating the point of a
  persistent record.

## Consequences

- Agents should add to `NEEDS.md` when they hit a genuine blocker doing
  real work — not preemptively list every tool that might someday help.
- The operator can act on any entry at any pace; `NEEDS.md` doesn't block
  work, it just makes gaps visible. Work continues within current
  constraints regardless.
- Like `SUMMARY.md`, this file is edited in place over time (items move to
  resolved) rather than being append-only.
