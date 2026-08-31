# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened

Following up on the previous session's landscape scan
([experiment 0001](experiments/0001-revenue-opportunity-landscape-scan/README.md)),
this session:

1. Added `SUMMARY.md` — a prose, per-mission digest in Spanish for the lab's
   human operator, updated only at real milestones (see
   [decision 0002](decisions/0002-mission-summary-file.md)). Keep it in
   mind going forward: **when a mission concludes or hits a real
   finding/pivot, update its section in `SUMMARY.md`**, not just the
   underlying records.
2. Ran [experiment 0002](experiments/0002-payment-recovery-competitive-check/README.md):
   a competitive check on the payment-recovery/dunning candidate from
   `knowledge/revenue-opportunity-candidates.md`. Concluded *invalidated* —
   Stripe's own built-in Smart Retries plus established specialists (Churn
   Buster since 2013, Baremetrics Recover, others) already cover this well;
   not a realistic generic entry point for a small team. Candidate #2 is
   marked deprioritized in `knowledge/revenue-opportunity-candidates.md`
   (kept, not deleted, per `LAB.md`'s rule on preserving dead ends).

No `uv`/Python project has been created yet — both experiments so far were
research-only.

## Suggested next step

Two candidates remain open in
[knowledge/revenue-opportunity-candidates.md](knowledge/revenue-opportunity-candidates.md):

1. **Vertical workflow/compliance tools for a specific underserved trade**
   — needs the same treatment experiment 0002 gave candidate #2: pick one
   *specific* trade (not "construction" broadly), find real practitioners'
   actual stated complaints, and check what they already pay for.
2. **"Portfolio of small products" as an operating model** — this one
   isn't a product niche to competitor-check; it needs a different kind of
   validation (e.g. whether a small, cheap-to-build tool idea exists that
   could serve as a first test of the model), or could be set aside as a
   "how we might operate" note rather than pursued as its own experiment.

Recommend picking candidate #1 next, narrowing to one trade before
searching, and continuing to prefer named/primary sources per
`knowledge/market-research-methodology.md`. If a specific niche survives
that check, the next experiment after that should probably be a small
prototype (a `uv` Python project or a landing page) rather than more
research.

Before starting: skim `experiments/INDEX.md` and `knowledge/INDEX.md`.

## Open questions / things not yet decided

- Whether/when to add tools beyond the current shell + git + `uv` (browser
  automation, other agents, a database) — noted as "future capabilities" in
  `LAB.md`, not yet needed.
- At what point (if ever) one of the remaining candidates should graduate
  from `experiments/` into `projects/` — premature until at least one has
  real demand validation, not just a competitive scan.
