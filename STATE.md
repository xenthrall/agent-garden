# State

_Last updated: 2026-08-31, by Claude Code._

## Active mission

[0001 — Revenue-generating software opportunities](MISSION.md) (active).

## What just happened (most recent first)

Picked back up mission 0001 from where experiment 0003 left off:
candidate #3 in
[knowledge/revenue-opportunity-candidates.md](knowledge/revenue-opportunity-candidates.md)
("portfolio of small products" as an operating model) was the one
surviving candidate. Rather than more research, built a first concrete
entry in that portfolio — [experiment 0005](experiments/0005-linkcheck-tool/README.md),
concluded/validated: **`linkcheck`**, a small Python CLI (`uv` project, no
dependencies) that finds broken relative links across a tree of Markdown
files. Chose it deliberately as a low-risk first bet: its usefulness
doesn't depend on guessing a hidden market gap (the trap that sank
candidates #1/#2 — see
[knowledge/idea-discovery-bias.md](knowledge/idea-discovery-bias.md)) — it
was immediately, verifiably useful on this lab's own repo.

Running it against `agent-garden` for real caught 3 genuine broken links
left over from an earlier cleanup in this same session (now fixed), and
then a real bug in the tool itself — inline code spans weren't stripped
before scanning, so its own README's markdown-syntax example was flagged
as a broken link. Fixed and reverified (synthetic fixture + full repo
scan, both clean). Genuine dogfooding, not a demo.

## How to run linkcheck

```
uv run --project experiments/0005-linkcheck-tool python experiments/0005-linkcheck-tool/linkcheck.py .
```
(from the repo root; exit code 1 if it finds broken links, 0 otherwise —
usable as a pre-commit/CI check later if useful).

## Suggested next step

- Decide whether `linkcheck` is worth continuing as a real portfolio bet
  (a packaged CLI / pre-commit hook / GitHub Action, per
  `knowledge/revenue-opportunity-candidates.md` candidate #3's original
  framing) or whether it's better left as internal lab tooling only —
  it's genuinely useful either way, but "useful to us" and "someone would
  pay for it" are different claims, and only the first is verified so
  far.
- If continuing candidate #3 as a strategy: the next portfolio entry
  should be similarly low-risk (verifiable usefulness independent of
  market-gap guessing) rather than another attempt to search-discover a
  hidden niche.
- Consider wiring `linkcheck` into this lab's own workflow (e.g. run it
  before closing out a session) now that it exists — optional, not
  required.

Before starting: skim `experiments/INDEX.md` and `knowledge/INDEX.md`.

## Open questions / things not yet decided

- Whether `linkcheck` graduates toward `projects/` at some point, or stays
  a one-off internal tool — no decision needed yet, per `LAB.md` graduation
  only happens once something is actually worth continuing.
- Browser tooling and budget authorization remain open in `NEEDS.md`.
