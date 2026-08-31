---
id: 0005
mission: 0001
title: "linkcheck — first entry for candidate #3 (portfolio of small products)"
status: concluded
outcome: validated
started: 2026-08-31
ended: 2026-08-31
---

## Question / hypothesis

Candidate #3 in
[knowledge/revenue-opportunity-candidates.md](../../knowledge/revenue-opportunity-candidates.md)
proposes "portfolio of small products" as an operating model, not a bet on
a hidden niche. Question for this experiment: can a first entry in that
portfolio be built and verified quickly, choosing something whose
usefulness doesn't depend on guessing a market gap (the structural problem
that invalidated candidates #1 and #2 — see
[knowledge/idea-discovery-bias.md](../../knowledge/idea-discovery-bias.md))?

## Why this, why now

After the operator asked to remove a different direction that had been
tried briefly and redirect the lab back to "build things that might be
useful, or investigate fields that might be useful," mission 0001 was
resumed from where experiment 0003 left off: two invalidated candidates,
one untested. Rather than repeating the same kind of generic web research
that had already shown its ceiling, the decision was to build a first
portfolio piece directly.

## Method

Python project with `uv` (`uv init --app`, no external dependencies —
standard library only) in `experiments/0005-linkcheck-tool/`:

- `linkcheck.py` — a CLI that walks a tree of `.md` files, extracts
  relative links `[text](path)`, ignores external URLs/anchors/links
  inside code blocks, resolves each path relative to the file (or to the
  root if it starts with `/`), and reports the ones that don't exist. Exit
  code 1 if it finds broken links, 0 otherwise.

Verification in two steps:

1. **Synthetic fixture** (`/tmp`, not versioned): a tree with one good
   link, one broken, one external, one anchor-only, and one inside an
   example code block. Confirmed it detects exactly the broken one (1 of
   5) and correct exit codes (1 with broken links, 0 without).
2. **Real use**: run against this repository (`agent-garden`) itself, in
   full.

## Result

**Validated, with a real demonstration, not just a synthetic test**:
running `linkcheck` against `agent-garden` found **3 genuinely broken
links** in `STATE.md` — leftover references to files that had just been
deleted in this same session (cleanup of a direction the operator
dropped) and hadn't been fixed in that file yet. In other words, the tool
did genuinely useful work on its first real use, not on a made-up test
case.

After fixing `STATE.md`, `linkcheck` was run again against the full
repository. This second run revealed a **real false positive**: this
experiment's own `README.md`, while describing the link syntax with a
single-backtick inline-code example, got flagged as a broken link — the
tool only ignored triple-backtick-delimited code blocks, not inline code.
Fixed (`strip_code` now also strips single-backtick inline code spans
before looking for links).

While writing that same fix, a **second false positive** of the same kind
showed up: inline code delimited with double backticks (the Markdown
syntax for showing a literal backtick inside code) isn't covered by the
regex used, which only recognizes single-backtick pairs. The choice was
made to **not chase this as a bug** — for a prototype at this scope (see
the tool's own README), it's a known, accepted limitation, not something
worth solving with a full Markdown parser; it was simply avoided by using
plain quotes instead of double backticks in this document's prose.

## Learnings

- Picking a first "portfolio" bet based on **immediately verifiable
  usefulness** (rather than a suspected market gap) sidesteps the problem
  in `idea-discovery-bias.md` entirely — it doesn't matter whether
  "Markdown link checker" is a common category or not, because the bet
  isn't that it's a market gap, only that it's useful, and that could be
  confirmed on the spot.
- The same mechanism (INDEX.md, SUMMARY.md, cross-links between
  `missions/`, `experiments/`, `knowledge/`) this lab uses for its own
  memory is exactly the kind of "tree of Markdown with relative links"
  the tool protects — there's a natural opportunity for the lab itself to
  be a recurring user of its own products, not just the place where they
  get prototyped.
- Real use found a real bug (inline-code false positive) that the initial
  synthetic fixture didn't cover — confirms that testing against a real
  repository, with content nobody wrote with the tool in mind, is worth
  more than hand-expanding synthetic test cases.

## Next

- Whether "Markdown link checker" already has established competition
  (similar tools exist, e.g. `markdown-link-check` or `lychee`) wasn't
  investigated — deliberately: this first piece's usefulness doesn't
  depend on that market validation, unlike candidates #1/#2. If turning
  this into a real product (not just an internal tool) is ever
  considered, that competitive check would be worth doing before
  investing further.
- Suggested in `STATE.md`: decide whether it's worth keeping `linkcheck`
  as part of the lab's own workflow (running it before closing a
  session), independent of whether it ever becomes a product.
