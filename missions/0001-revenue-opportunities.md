---
id: 0001
title: Revenue-generating software opportunities
status: paused
started: 2026-08-31
ended:
supersedes:
---

## Statement

Investigate software products and business opportunities that could
realistically generate revenue.

## Why

This is the lab's first substantive mission, given directly as the initial
research direction once the laboratory structure itself was established
([decision 0001](../decisions/0001-laboratory-structure.md)).

## Scope / non-goals

- Favor opportunities explorable by **a small independent team with limited
  initial resources** — not ideas that require large capital, a big team, or
  regulatory/licensing moats to even attempt.
- Prioritize **evidence, interesting problems, underserved markets, and
  realistic implementation paths** over breadth. A short list of well-
  evidenced candidates beats a long list of superficial ones.
- Where practical, validate through actual experiments or small prototypes
  rather than pure desk research/speculation.
- Not in scope (for now): picking a single "winner" and building it out as
  a full product — that would be a follow-on mission/graduation into
  `projects/`, not this one. This mission is about *surfacing and
  validating candidate opportunities*, one or more of which may later
  graduate.

## Progress log

- 2026-08-31: Mission opened, immediately following laboratory-structure
  setup. First experiment proposed: [0001 — landscape scan](../experiments/0001-revenue-opportunity-landscape-scan/README.md).
- 2026-08-31: Experiment 0001 concluded (inconclusive). Produced two
  knowledge entries: a methodology correction (naive web search over-
  represents low-quality SEO content for "best niche ideas" queries — see
  [knowledge/market-research-methodology.md](../knowledge/market-research-methodology.md))
  and three unvalidated candidate directions (see
  [knowledge/revenue-opportunity-candidates.md](../knowledge/revenue-opportunity-candidates.md)).
  None of the three has been investigated deeply enough to prototype yet.
- 2026-08-31: Experiment 0002 concluded (invalidated). Checked candidate #2
  (payment recovery/dunning) against real named competitors and Stripe's
  own built-in tooling; deprioritized as a generic idea — the space is
  already well served for free (Stripe Smart Retries) and by established
  specialists (Churn Buster since 2013, Baremetrics Recover, others). See
  [experiments/0002-payment-recovery-competitive-check](../experiments/0002-payment-recovery-competitive-check/README.md).
  Candidates #1 (vertical trade tools) and #3 (portfolio model) remain
  open and are the next targets for a similar check.
- 2026-08-31: Experiment 0003 concluded (invalidated). Checked candidate #1
  (vertical trade tools) against its most-repeated concrete example
  (field-service software) — already a mature category with several
  established incumbents. Combined with experiment 0002, this surfaced a
  broader pattern: niches commonly named "underserved" in web content
  tend to already be crowded precisely because they're commonly named —
  see [knowledge/idea-discovery-bias.md](../knowledge/idea-discovery-bias.md)
  (new). Two of three original candidates are now invalidated/deprioritized;
  only candidate #3 (portfolio-of-small-products, a strategy rather than a
  niche) remains untouched by this pattern. Further progress on this
  mission via generic web search looks unlikely without a different
  research input — flagged as a future-capability gap in `../LAB.md`.

- 2026-08-31: Paused briefly in favor of a different, separately-scoped
  direction the operator wanted to try. That direction was tried and then
  removed from the lab at the operator's explicit request (see git
  history around 2026-08-31 for what it was, if ever relevant) — this
  mission was never concluded/abandoned, just set aside.
- 2026-08-31: Resumed, reactivated at the operator's request to keep
  working the lab in this direction — "build things that might be useful,
  or investigate fields that might be useful." Picking back up from where
  experiment 0003 left off: candidate #3 (portfolio-of-small-products) is
  the one surviving, untested candidate.
- 2026-08-31: Experiment 0005 concluded (validated). Built and verified
  `linkcheck` (Python/`uv` CLI, no dependencies) as the first entry in
  candidate #3's portfolio strategy, deliberately picking something whose
  usefulness didn't depend on guessing a hidden market gap — see
  [experiments/0005-linkcheck-tool](../experiments/0005-linkcheck-tool/README.md).
  Real dogfooding on this lab's own repo caught 3 genuinely broken links
  (leftovers from this session's own cleanup) plus a real bug in the tool
  itself (inline code wasn't stripped before scanning), fixed and
  reverified. Whether it's also a realistic revenue opportunity (vs. just
  a good internal tool) is still open — no competitive check run yet.
- 2026-08-31: Experiment 0006 concluded (invalidated). Competitive check
  on `linkcheck`: free, actively-maintained incumbents (`lychee`,
  `markdown-link-check`) already cover this, no standalone paid product
  exists. Surfaced a distinct sub-pattern (generic dev tools are usually
  already free/open-source) — added as an addendum to
  [knowledge/idea-discovery-bias.md](../knowledge/idea-discovery-bias.md).
  `linkcheck` stays validated as internal tooling, just not a product bet.
- 2026-08-31: Experiment 0007 concluded (validated). Built `labcheck`, a
  second portfolio entry deliberately narrowed to this lab's own
  bespoke conventions (frontmatter/ID/`INDEX.md` consistency) rather than
  "any developer would want this" — see
  [experiments/0007-lab-consistency-checker](../experiments/0007-lab-consistency-checker/README.md).
  Found 3 real issues on its first run against this repo (unregistered
  experiments), fixed as part of concluding it. No competitive check
  needed — it's specific enough to this lab's own conventions that no
  generic competitor could exist.

- 2026-08-31: Paused (not concluded/abandoned) in favor of
  [mission 0003](0003-agent-research-and-innovation.md): the operator
  wants the lab focused on agent research/innovation next. Resumable
  later — the open strategic question below is exactly where to pick back
  up.

## Outcome

Paused, not concluded. Two portfolio entries exist (`linkcheck`,
`labcheck`), both validated as internal tooling; only `linkcheck` was
checked as a revenue opportunity and invalidated. Open strategic question
for whenever this resumes: keep adding narrowly lab-specific tools (safe
from the crowding bias, but with no product upside by construction), or
look for a middle ground — narrow to *a* specific context, not necessarily
this lab's own.
