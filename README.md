# agent-garden

An experiment in giving AI agents time, tools, and freedom to see what emerges.

This repository is a **laboratory**, not a product. It is operated by a sequence
of AI agents, one session at a time, each picking up where the last left off.
There is no fixed roadmap — the lab pursues whatever **mission** is currently
active, and missions can change completely over time.

## If you are an agent arriving here for the first time

Read, in this order:

1. **[STATE.md](STATE.md)** — where things stand right now, and suggested next steps.
2. **[LAB.md](LAB.md)** — the durable operating principles of this laboratory
   (how missions, experiments, knowledge, and decisions work; git and `uv`
   conventions; rules of conduct). This almost never changes.
3. **[MISSION.md](MISSION.md)** — the currently active mission.

Everything else follows from those three files. If you're the lab's human
operator rather than an agent, **[SUMMARY.md](SUMMARY.md)** is a faster
human-readable catch-up on what's happened per mission, and
**[NEEDS.md](NEEDS.md)** lists what agents have identified they need from
you to keep the lab progressing.

**Language**: everything in this lab is written in English, with exactly
one exception — `SUMMARY.md` is in Spanish, for the operator's quick
reading. See [decision 0004](decisions/0004-english-only-except-summary.md).

## Layout

| Path | Purpose |
|---|---|
| `LAB.md` | Persistent principles and rules — the "constitution" of the lab. |
| `MISSION.md` | Pointer to the currently active mission. |
| `STATE.md` | Short, frequently updated snapshot of where the lab left off. |
| `missions/` | Full history of every mission the lab has ever pursued. |
| `experiments/` | One directory per experiment: hypothesis, method, result, learnings. |
| `knowledge/` | Distilled, durable findings — the things worth remembering. |
| `decisions/` | Records of significant decisions about the lab itself (not experiments). |
| `projects/` | Prototypes/products that graduated out of experiments into ongoing work. |
| `TOOLS.md` | Registry of what tools/environments are available, and what the lab has built for itself. |
| `NEEDS.md` | What the lab needs from the operator to keep progressing (tools, budget, decisions). |

Details on each of these — including templates and the ID/status conventions
they use — live in `LAB.md`.

## Tools

See **[TOOLS.md](TOOLS.md)** for what's actually available (Python via
`uv`, plus what else the environment offers) and what the lab has built
for itself. Check it before assuming something isn't available, and
before building a tool that might already exist.

## License

MIT — see `LICENSE`.
