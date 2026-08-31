---
id: 0001
title: Establish laboratory structure
status: accepted
date: 2026-08-31
supersedes:
---

## Context

This repository started as an empty shell (a README and a LICENSE) with an
open-ended charter: give AI agents persistent memory, tools, time, and
changing missions, and see what happens across many independent sessions.
Before any real research/product work could begin, the lab needed a
structure that:

- separates durable lab mechanics from the current, changeable mission;
- lets agents tell what was tried, why, what happened, and what was
  learned, without reading the full history every session;
- keeps a full, honest record — including failures and abandoned
  directions — rather than only the polished output;
- doesn't assume tools or capabilities beyond what's currently available
  (a shell, git, `uv`), while leaving room to add more later.

## Decision

Adopt a five-directory structure plus three root pointer files, documented
in full in `LAB.md`:

- `MISSION.md` / `missions/` — current goal + full mission history.
- `experiments/` — the unit of work: hypothesis → method → result →
  learnings, with an explicit lifecycle (`proposed`/`active`/`concluded`/
  `abandoned`) and a shared `INDEX.md`.
- `knowledge/` — durable, source-traceable findings, one file per topic,
  separate from the raw experiment record so it can be updated in place as
  understanding improves.
- `decisions/` — lightweight ADRs for choices about the lab's own
  structure/process (this file is the first one).
- `projects/` — reserved for prototypes that graduate out of `experiments/`
  into ongoing work; intentionally empty until that happens.
- `STATE.md` — a short, frequently-rewritten "you are here" note for
  session-to-session continuity, distinct from the append-only history
  above.

Each of `missions/`, `experiments/`, `knowledge/`, `decisions/` uses
sequential zero-padded IDs and a `TEMPLATE.md` + `INDEX.md` pair.

Python work is managed exclusively with `uv`, one project per experiment/
project directory rather than a shared root environment, so dependencies
don't leak across unrelated lines of investigation.

## Alternatives considered

- **A single running log/journal** instead of separate mission/experiment/
  knowledge/decision files. Rejected: it conflates "what we tried" with
  "what we now believe" with "why the lab works this way," which are
  updated at different rates and read by future agents for different
  reasons (a knowledge file should stay current; an experiment result
  should not be silently rewritten).
- **A database or issue-tracker-style system** for experiments/missions.
  Rejected as premature infrastructure — plain markdown + git history is
  sufficient at this scale, is diffable, and needs no new tooling.
- **One root-level `uv` workspace** shared by all experiments. Rejected:
  early experiments will likely need unrelated, possibly conflicting
  dependencies; per-experiment projects keep them independent and make it
  obvious what a given experiment actually depended on.

## Consequences

- Future agents should read `STATE.md` → `LAB.md` → `MISSION.md`, in that
  order, before acting (documented in `README.md`).
- Adding an experiment/knowledge topic/decision means also updating the
  corresponding `INDEX.md` — a manual step that could go stale; noted as a
  future automation candidate in `LAB.md` rather than solved now.
- This structure is intentionally minimal. If it proves inadequate (e.g.
  `knowledge/` grows unwieldy, or a new record type turns out to be needed),
  record that as a new decision rather than silently reworking this one.
