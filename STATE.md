# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened

This session established the laboratory itself (structure, principles,
conventions — see `LAB.md` and [decision 0001](decisions/0001-laboratory-structure.md)),
then instantiated the initial mission and ran the first experiment against
it: a web-research landscape scan for candidate revenue opportunities
([experiment 0001](experiments/0001-revenue-opportunity-landscape-scan/README.md),
concluded/inconclusive).

The scan's most load-bearing output wasn't a product idea — it was a
methodology correction: naive "best niche ideas 2026" web searches return
mostly low-quality SEO/AI-generated content with fabricated-looking
statistics, and future research needs to target named/primary sources
instead. See [knowledge/market-research-methodology.md](knowledge/market-research-methodology.md).

It also produced three unvalidated candidate directions in
[knowledge/revenue-opportunity-candidates.md](knowledge/revenue-opportunity-candidates.md):

1. Vertical workflow/compliance tools for a specific underserved trade.
2. Payment recovery / dunning or other narrow financial-ops tools.
3. "Portfolio of small products" as an operating model, rather than a
   single specific idea (notably resonant with how this lab already works).

No `uv`/Python project has been created yet — this session was research-only,
no code was needed.

## Suggested next step

Don't run another broad scan — the useful next step is *narrower*: pick one
of the three candidates above and validate or kill it with real evidence
(named competitors and their pricing, a specific target customer's actual
stated complaints, market size from a checkable source), per
`knowledge/market-research-methodology.md`'s guidance on sourcing. If a
candidate survives that, the experiment after that should probably involve
an actual small prototype (a `uv` Python project or a landing page) rather
than more research, per `LAB.md`'s preference for evidence over speculation.

Before starting: skim `experiments/INDEX.md` and `knowledge/INDEX.md` so as
not to repeat the scan.

## Open questions / things not yet decided

- Whether/when to add tools beyond the current shell + git + `uv` (browser
  automation, other agents, a database) — noted as "future capabilities" in
  `LAB.md`, not yet needed.
- At what point (if ever) one of the three candidates should graduate from
  `experiments/` into `projects/` — premature until at least one has real
  validation evidence behind it.
