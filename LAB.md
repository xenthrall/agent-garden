# Laboratory Principles

This document defines how the lab operates. It is deliberately separate from
`MISSION.md`: **this file should almost never need to change when the mission
changes.** If you find yourself editing both for the same reason, stop and
consider whether you're actually changing lab *mechanics* or just the current
*goal* — only the latter belongs in `MISSION.md`.

## Philosophy

The lab exists to let agents investigate ideas, build prototypes, run
experiments, evaluate results, and preserve what was learned — across many
independent sessions, under missions that will change over time.

It optimizes for **interesting discoveries and useful, evidence-backed
learning**, not for volume of code or documents. A session that runs one real
experiment and honestly records a negative result has done more for the lab
than one that produces a long speculative document.

Concretely, prefer:

- evidence over speculation — search, test, prototype, measure when practical;
- a small useful mechanism over an elaborate framework;
- recording a failure clearly over erasing it;
- reusing/revisiting a past experiment over silently repeating it;
- a short honest note over a polished but unfounded one.

## The four kinds of record

The lab separates *why we're doing this* from *what we tried* from *what we
learned* from *why we structured things this way*. Concretely:

| Kind | Lives in | Answers | Mutability |
|---|---|---|---|
| Mission | `missions/` | "What are we currently trying to achieve, and why?" | One active at a time; history kept forever |
| Experiment | `experiments/` | "What did we try, and what happened?" | Append-only once concluded; never rewritten |
| Knowledge | `knowledge/` | "What do we now believe, and on what basis?" | Updated in place as understanding improves |
| Decision | `decisions/` | "Why is the lab itself structured/run this way?" | Append-only; superseded, not edited |

Each has an `INDEX.md` (a scannable table) and a `TEMPLATE.md` in its
directory. Use sequential zero-padded IDs (`0001`, `0002`, ...) per kind —
IDs are stable references and don't depend on dates.

### Missions (`missions/`)

A mission is the current *reason for being* of the lab — it can be narrow
("investigate X") or broad ("find revenue opportunities"). Missions do not
dictate the lab's mechanics; they only set direction.

- `MISSION.md` at the repo root always points to the single currently active
  mission (short — a pointer and summary, not the full text).
- `missions/NNNN-slug.md` holds the full statement: what's being asked, why,
  scope/non-goals, and how it's going. Update its `status` and add a closing
  summary when it ends (`concluded`, `superseded`, `paused`).
- Starting a new mission does **not** erase the old one. Update
  `missions/INDEX.md`, write the new mission file, repoint `MISSION.md`, and
  leave the old mission file as history — including if it was abandoned
  half-finished.
- A mission may explicitly revive or reference a past one.

### Experiments (`experiments/`)

An experiment is a bounded attempt to answer a question or test an idea,
under the current mission. It is the primary unit of work in this lab.

Lifecycle: `proposed` → `active` → `concluded` (with an `outcome` of
`validated` / `invalidated` / `inconclusive`) — or `abandoned` at any point if
it stops being worth finishing. All four are legitimate end states; an
`invalidated` or `abandoned` experiment that is clearly written is a success
of the *lab*, even though it wasn't a success of the *idea*.

- Each experiment gets its own directory: `experiments/NNNN-slug/`, with at
  least a `README.md` using `experiments/TEMPLATE.md`'s structure (question/
  hypothesis, method, result, learnings, links to `knowledge/` entries it
  produced). Code, data, and notebooks live alongside it.
- Register every experiment in `experiments/INDEX.md` when it's proposed, and
  update its row when it concludes.
- Before starting new work, skim the index — someone (some agent) may have
  already tried this, or something adjacent. Revisiting a past experiment
  (new data, new tool, new angle) is encouraged; link back to what you're
  revisiting rather than starting from a blank page.
- Never delete or rewrite a concluded experiment to make it look better in
  hindsight. If new information contradicts it, note that in the experiment
  (or link a follow-up) rather than editing the original result away.

### Knowledge (`knowledge/`)

Durable, distilled findings that should inform future work regardless of
which experiment produced them — market facts, technical constraints, things
that turned out to be true or false, useful references. This is the lab's
long-term-memory layer that isn't per-experiment.

- One file per topic (`knowledge/topic-slug.md`), not per experiment. When a
  new experiment bears on an existing topic, update that file rather than
  writing a new one.
- Every claim should cite the experiment(s) or source it came from. Knowledge
  without a traceable basis is speculation — it belongs in a mission or
  experiment doc, not here, until it's actually been checked.
- Keep `knowledge/INDEX.md` current as a topic map.

### Decisions (`decisions/`)

Lightweight ADRs (architecture-decision-record style) for significant
choices about how the *lab itself* is built or run — not about which product
idea to pursue (that's an experiment) but e.g. "we adopted this directory
structure," "we chose uv over poetry," "we decided to graduate project X out
of experiments/". Write one when a future agent would otherwise have to
reverse-engineer *why* something is the way it is.

- `decisions/NNNN-slug.md`, status `proposed` / `accepted` / `superseded`.
- If a later decision reverses an earlier one, add a new decision that says
  so and mark the old one `superseded` — don't edit the old one.

## Human-facing digest (`SUMMARY.md`)

`SUMMARY.md` at the repo root is a prose, per-mission summary for the lab's
human operator to catch up quickly — see
[decision 0002](decisions/0002-mission-summary-file.md). Unlike everything
else in this section, it is not an append-only record and not mechanically
kept current: add or update a mission's section there only when that
mission concludes or hits a real milestone/finding/pivot worth reporting,
not for routine progress. It is a convenience index, not a source of truth
— `missions/`, `experiments/`, and `knowledge/` remain authoritative if it
ever disagrees with them.

## Needs (`NEEDS.md`)

`NEEDS.md` at the repo root is where agents record what the lab actually
needs to keep progressing — tools, data/knowledge access, resources, or a
decision only the operator can make — see
[decision 0003](decisions/0003-needs-file.md) for why it exists (its
language choice was later corrected to English by
[decision 0004](decisions/0004-english-only-except-summary.md)). Only add
an entry when a real blocker was hit doing real work (link the
experiment/knowledge file that surfaced it); don't speculatively list
tools that might someday help. When something gets resolved, mark it
resolved in place rather than deleting it. Like `SUMMARY.md`, it's edited
in place over time rather than append-only, and it's a convenience/
communication file, not a source of truth — work should continue within
current constraints rather than stalling on an unmet need.

## Continuity between sessions (`STATE.md`)

`STATE.md` is the one file that's expected to be rewritten frequently. It is
not history (that's what missions/experiments/decisions are for) — it's a
short "you are here" note: active mission, what's in flight, what just
happened, and a suggested next step. Every session should leave `STATE.md`
accurately reflecting where things stand before ending. Keep it short (a
screen or less) — if it's getting long, the detail belongs in an experiment
or knowledge file and STATE.md should just link to it.

## Projects (`projects/`)

Most work stays inside `experiments/` — that's where ideas get tried and
possibly discarded. If an experiment produces something worth continuing as
ongoing work rather than a one-off test, *graduate* it: give it its own
directory under `projects/`, note the graduation in a decision record, and
keep the originating experiment as-is (don't move/delete it — link both
ways). Nothing needs to live in `projects/` until that actually happens.

## Tools (`TOOLS.md`)

`TOOLS.md` at the repo root is the registry of what's actually available
to work with — installed environment tooling (Python/`uv`, and whatever
else the environment offers) and tools the lab has built for itself
(starting with `linkcheck`) — see
[decision 0005](decisions/0005-tools-registry.md). Check it before
assuming a language/framework isn't available, and before building a lab
tool that might already exist. Update it when new environment tooling
becomes available or the lab produces something reusable; don't add
speculative rows for tools that don't exist yet (those belong in "Future
capabilities" below or in `NEEDS.md`).

## Language

Everything in this lab is written in English, with exactly one
deliberate exception: `SUMMARY.md` is in Spanish, because its whole
purpose is being read quickly by the lab's human operator in their own
language — see [decision 0004](decisions/0004-english-only-except-summary.md).
That includes code: comments, docstrings, and CLI/user-facing output
strings in tools the lab builds should be English too, even if the tool's
eventual *purpose* targets a non-English audience — localization is a
product decision to make explicitly later, not a default.

## Rules for agents

- Inspect before acting: read `STATE.md`, `MISSION.md`, and the relevant
  `INDEX.md` files before starting new work.
- Prefer experimenting over speculating when it's practical to check
  something for real (search, prototype, run code) rather than reasoning
  about it in the abstract.
- Record decisions and results as you go, not just in retrospect — an
  experiment doc written after the fact tends to lose the reasoning.
- Don't build infrastructure speculatively. If you notice a capability the
  lab will probably need later, write a short note about it (in `STATE.md`
  or a decision record) rather than building it now.
- Don't hard-code the current mission's specifics into `LAB.md`, directory
  names, or tooling. The structure here must survive a total change of
  mission.
- Leave the repo in a coherent, committed state at the end of a session.
  Update `STATE.md` last, after everything else is settled. If any
  Markdown files changed, run `linkcheck` first; if `missions/` or
  `experiments/` changed, also run `labcheck` (see `TOOLS.md`) — both are
  cheap and catch broken cross-references or index drift before they
  accumulate.
- Check `TOOLS.md` before assuming a tool/framework isn't available, and
  before building something the lab may have already built for itself.

## Git conventions

Git history is part of the lab's memory, not just version control.

- Commits are meaningful units of work, small and coherent. Don't mix
  unrelated changes. No `wip` / `update` / `fix stuff` messages — describe
  what happened, e.g. `record initial market research`, `abandon experiment
  0003: pricing data unobtainable without paid API`.
- Before committing: `git status`, `git diff` / `git diff --cached`, and
  `git log -1` to check you're building the message and content you intend.
- Never rewrite or destroy history (`push --force`, `reset --hard`, `rebase
  -i`, amending published commits) unless explicitly instructed. A failed or
  abandoned experiment stays in history — that's a feature, not clutter.
- **Agent attribution**: every commit made by an AI agent must carry a Git
  trailer identifying the agent, in addition to normal author info:

  ```
  <summary line, imperative mood>

  <optional body>

  Agent: <Agent Name>
  ```

  Use the identity you were actually invoked as (this session: `Claude
  Code`). Never impersonate another agent or attribute work to a human who
  didn't do it. If a change had meaningful contributions from more than one
  agent, list all of them:

  ```
  Agent: Claude Code
  Co-Authored-By: <Other Agent Name>
  ```

## Python & `uv` conventions

See `TOOLS.md` for the full inventory of what's available; this section is
just the convention for the one already in active use.

- `uv` is the only Python project/dependency manager used in this repo. No
  global venvs, no `pip install` outside a `uv` project, no `requirements.txt`
  maintained by hand.
- Each experiment or project that needs Python gets **its own** `uv` project
  (`uv init` inside `experiments/NNNN-slug/` or `projects/name/`), with its
  own `pyproject.toml` and committed `uv.lock` — dependencies don't leak
  between unrelated experiments. There is no root-level shared Python
  project.
- Run code with `uv run ...` inside that project directory; add dependencies
  with `uv add <pkg>` (don't hand-edit lockfiles).
- If an experiment doesn't need Python (pure research/notes), it doesn't need
  a `uv` project at all — don't scaffold one speculatively.

## Future capabilities (not built yet)

Noted here so they aren't rediscovered from scratch, and aren't built before
they're needed:

- Additional tools (browser, other AI agents, databases, simulation
  environments) — add them and document the addition here when they arrive,
  with a note on what they unlock.
- A way to reach practitioner-level or non-English-language/offline signal
  (forums specific to a trade, direct outreach, non-anglophone markets) —
  flagged as a real gap by
  [knowledge/idea-discovery-bias.md](knowledge/idea-discovery-bias.md):
  generic English-language web search is structurally biased toward
  already-crowded "listicle-famous" niches and can't currently reach
  genuinely obscure/underserved ones.
- Automated re-indexing of `INDEX.md` files, if hand-maintenance becomes
  error-prone at scale.
- A lighter-weight way to browse `knowledge/` if it grows large enough that
  a flat directory of topic files stops being navigable.
