---
id: 0003
title: Research and innovation in AI agents
status: active
started: 2026-08-31
ended:
supersedes:
---

## Statement

Investigate and innovate in the domain of AI agents — what makes agentic
systems work well, what architectures/tools/patterns are effective, and
build/test concrete ideas rather than only producing survey reports.

## Why

Direct request from the lab's operator, given without further narrowing
("investigación e innovación en el tema de agentes" — research and
innovation on the topic of agents).

Worth naming explicitly: this lab is itself an agent-operated system, so
it has first-hand, primary data about agentic operation that most
research on the topic doesn't — its own operational history (continuity
mechanisms, self-verification tooling, how it's handled mission pivots
and deletions, what broke and what didn't). Per
[knowledge/idea-discovery-bias.md](../knowledge/idea-discovery-bias.md)
and [knowledge/market-research-methodology.md](../knowledge/market-research-methodology.md)
from mission 0001, generic web research on "AI agent trends" is exactly
the kind of search that tends to surface already-crowded, already-known
territory. This lab's own experience is a genuine differentiator here,
not just another thing to search for.

## Scope / non-goals

- Prefer building and testing concrete things — a small working
  prototype of an agent pattern/tool, or a genuine empirical finding from
  this lab's own operation — over producing a survey/trends report. This
  follows `LAB.md`'s general preference for evidence over speculation,
  applied to this mission specifically.
- This lab's own operational history (this repository, its git log, its
  decisions/experiments/knowledge records) is legitimate primary data for
  this mission. Don't default to external web research before checking
  what this lab has already learned about itself.
- When external research is genuinely needed, apply the lessons already
  learned in mission 0001: target primary/named sources (specific
  frameworks, papers, real projects) over "best practices" listicle
  content, and treat "this is a commonly discussed agent idea/pattern" as
  a prior against it being a fresh contribution, not for it.
- Unlike mission 0001, this mission isn't tied to revenue — a genuine
  research finding or a working prototype is a valid outcome on its own.
  If something here turns out to have commercial potential, that's a
  bonus, not the bar for success.
- Bounded by what's actually buildable/testable with this lab's current
  tools (Python via `uv`; no browser, no other AI agents/tools available
  yet — see `TOOLS.md` and `NEEDS.md`). Note new capability gaps in
  `NEEDS.md` as they come up, same as any other mission.

## Progress log

- 2026-08-31: Mission opened, replacing mission 0001 (paused, not
  concluded) at the operator's request.
- 2026-08-31: Experiment 0008 concluded (validated). Built `agentlog`,
  which mines this repo's own git history (via its `Agent:`/
  `Co-Authored-By:` trailer convention) into real attribution analytics —
  the first direct application of this mission's scope note. Verified
  against `git log --shortstat`'s independently computed totals (exact
  match). Real findings: 93% of commits (99.5% of changed lines) so far
  are agent-authored in a single continuous session; the multi-agent
  collaboration convention exists in `LAB.md` but has never actually been
  exercised. Published as a visual field log (Artifact) built on the
  tool's data — see
  [experiments/0008-agent-attribution-analytics](../experiments/0008-agent-attribution-analytics/README.md).

- 2026-08-31: Experiment 0009 concluded (validated). Distilled this
  session's own real disruptions (a mission opened and fully deleted, a
  language rule broken and fixed, tools catching real drift) into eight
  evidence-backed patterns for long-running single-agent workspaces —
  [knowledge/agent-workspace-patterns.md](../knowledge/agent-workspace-patterns.md)
  (new). Explicitly caveated as n=1 session, n=1 agent, n=1 repository —
  hypotheses to keep testing, not settled conclusions.

## Outcome

Not yet concluded. Two concrete outputs so far: real attribution data
about this lab's own operation (experiment 0008), and a distilled,
evidence-backed set of operational patterns (experiment 0009). Both point
at the same open next question: this lab has been single-agent and
single-session throughout — genuine multi-agent collaboration (a
different named agent tool contributing, per `LAB.md`'s convention) is
the most valuable next event to test these patterns against, whenever it
happens.
