---
id: 0007
mission: 0001
title: "labcheck — second portfolio entry, filtered for lab-specific usefulness"
status: concluded
outcome: validated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

[Experiment 0006](../0006-linkcheck-competitive-check/README.md) found
that `linkcheck`, despite being genuinely useful, wasn't a viable revenue
opportunity because generic developer tools tend to already be free —
and refined [knowledge/idea-discovery-bias.md](../../knowledge/idea-discovery-bias.md)
to say the next portfolio entry should be narrow to a specific,
first-hand-known context instead of "any developer would want this."
Question: does applying that filter directly — building something useful
only in *this lab's own* bespoke context — actually sidestep the same
trap, and is it still buildable/verifiable quickly?

## Why this, why now

Direct follow-up to experiment 0006's "Next" section and the addendum it
produced in `knowledge/idea-discovery-bias.md`.

## Method

Python project with `uv` (`uv init --app`, no external dependencies) in
`experiments/0007-lab-consistency-checker/`:

- `labcheck.py` — checks this lab's *own* conventions as documented in
  `LAB.md`, which no generic tool could check because they're specific to
  this repo's frontmatter/ID/INDEX.md scheme:
  1. Every `missions/NNNN-*.md` / `experiments/NNNN-*/` on disk has a
     matching row in its `INDEX.md` ("orphans").
  2. Frontmatter has the required fields, `id` matches the filename/
     directory number, and `status` is one of the allowed values for its
     kind.
  3. Where an `INDEX.md` row links to a real file, its Status column
     matches that file's actual frontmatter `status` (catches index
     drift).
  4. No two missions, and no two experiments, reuse the same ID.
  5. Every experiment's `mission:` field names an ID that actually
     appears in `missions/INDEX.md`.

Verification:

1. **Real repo first**: ran against `agent-garden` before writing any
   synthetic test. Found 3 real, correct problems (see Result) — not a
   demo, an actual first use.
2. **Synthetic fixtures** (`/tmp`, not versioned), built after the real
   run, specifically to exercise the check paths the real repo's current
   state didn't happen to trigger: status drift, a dangling `mission:`
   reference to a nonexistent mission, a frontmatter `id` not matching
   its filename, and an invalid `status` value. All four detected
   correctly, no false positives on the surrounding valid data in the
   same fixture.

Deliberately built the parser as explicit table-cell splitting (find the
"Status" column by name from the header row) rather than a single regex
matching a fixed column position — an early regex-based draft would have
silently mis-parsed `experiments/INDEX.md` (7 columns) differently from
`missions/INDEX.md` (5 columns) for any single-word title, caught during
manual review before it was ever run.

## Result

**Validated**, on the real repository, before any synthetic test existed:

```
✗ orphan: experiments/0006-linkcheck-competitive-check has no row in experiments/INDEX.md
✗ orphan: experiments/0007-lab-consistency-checker has no row in experiments/INDEX.md
✗ experiments/0007-lab-consistency-checker: missing README.md
```

All three were genuine and expected — this experiment and 0006 hadn't
been registered in `experiments/INDEX.md` yet, and this README didn't
exist yet at the moment of that run. Fixed as part of concluding this
experiment (registering both in the index, writing this README), and
`labcheck` was re-run clean afterward (see Learnings).

The synthetic fixtures (built after, to cover paths untouched by the real
repo's current clean state) confirmed all five check types work: status
drift, dangling mission reference, frontmatter/filename ID mismatch, and
invalid status value all detected with no false positives.

## Learnings

- The filter from `idea-discovery-bias.md`'s addendum worked as intended:
  nothing like this exists generically (no external tool knows this lab's
  specific frontmatter schema or ID convention), so there's no crowding
  question to even ask — the entire premise of "is this already free
  elsewhere" doesn't apply to lab-specific tooling. That's the actual
  mechanism by which narrowing to a first-hand-known context sidesteps
  the bias, not just a heuristic that happens to work.
- This is a genuinely different kind of "verifiable usefulness" than
  experiment 0005's: `linkcheck`'s value was demonstrated by what it
  found in someone else's content (this repo's Markdown, but the bug
  class — broken links — is universal). `labcheck`'s value is entirely
  about *this lab's own* self-invented conventions; it has zero use
  outside a repo that adopts the same scheme. That's a real trade-off:
  more defensible against competition, but a much smaller possible
  market if ever considered as a product — it's closer to "internal
  tooling by design" than "internal tooling for now."
- Building the real-repo check before writing synthetic fixtures (instead
  of the reverse order used in experiment 0005) meant the first real
  findings drove what to write synthetic coverage for, rather than
  guessing at edge cases in the abstract.

## Next

- Re-run both `linkcheck` and `labcheck` before ending any future session
  that touches `missions/`, `experiments/`, or their `INDEX.md` files —
  now registered as a habit in `LAB.md` and listed in `TOOLS.md`.
- Given the learning above (this is inherently internal-only, not a
  product candidate), no competitive check is planned for `labcheck` the
  way experiment 0006 did for `linkcheck` — there's nothing to check.
- Candidate #3's portfolio now has two real entries. Whether to keep
  adding narrowly-lab-specific tools (safe from the bias, but with no
  product upside by construction) or look for a middle ground — narrow to
  *a* specific context, just not necessarily this lab's own — is an open
  strategic question for the next session on this mission.
