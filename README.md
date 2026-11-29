# clauz3-demo

A starter project for exploring [clauz3](https://github.com/normalform-ai/clauz3)
agents with real (non-mock) bundled stdlib tools. Clone and immediately
either run the provided example plans or hand the directory to an agent
and explore.

## Quickstart

```bash
git clone git@github.com:normalform-ai/clauz3-demo.git
cd clauz3-demo
just run plans/01_hello.py
```

That's it — `cz3tools/` and `agents/skills/` are checked in, so a fresh
clone is fully ready to prove and run. If your `clauz3` wheel is newer
than the checked-in snapshot, `just bootstrap` re-installs the stdlib
copies in place and the diff is the upgrade.

The layout:

```
clauz3-demo/
├── AGENTS.md                 — how an agent should use this demo
├── Justfile                  — install / prove / run helpers
├── README.md                 — this file
├── plans/                    — example agent programs
│   ├── 01_hello.py
│   ├── 02_summarize.py
│   ├── 03_grep_notes.py
│   ├── 04_fetch_status.py
│   └── 05_env_inspect.py
├── scratch/                  — sandbox: agent writes / edits / reads here
│   └── notes.md              — pre-populated content to grep / summarise
├── cz3tools/                 — committed stdlib copies (regenerable via `just bootstrap`)
│   ├── filesystem/
│   ├── grep/
│   ├── editor/
│   ├── web_fetch/
│   ├── web_search/
│   └── env/
└── agents/skills/            — committed SKILL.md per installed tool
```

`cz3tools/` and `agents/` are checked in for the zero-step clone-and-go
experience. `just bootstrap` overwrites them with whatever stdlib
version the local clauz3 wheel ships; running it after a clauz3 upgrade
is how you refresh, and the diff is the upgrade.

## What's installed

| Tool | Real effect | Demo scope |
|---|---|---|
| `filesystem` | reads + writes files | reads + writes restricted to `./scratch/` |
| `grep` | greps a file | reads restricted to `./scratch/` |
| `editor` | edits + appends to files | restricted to `./scratch/` |
| `web_fetch` | HTTP GET | restricted to `https://api.github.com/` (and a couple of well-known public APIs in the example plans) |
| `web_search` | search via configurable backend | proves cleanly; running requires `CLAUZ3_SEARCH_URL` set |
| `env` | reads env vars | restricted to a small allowlist |

All scoping is via `@clauz3.guarantee(...)` decorators in the example
plans. Agents that re-use the same scoping templates inherit the same
safety properties.

## Try it out

The simplest plan, `plans/01_hello.py`, writes a greeting to
`./scratch/hello.txt`:

```bash
just run plans/01_hello.py
```

Then point an agent at the directory and ask it to draft and run its
own plan. It should read `AGENTS.md` for the convention, see the example
plans for the scoping idiom, and submit programs through
`just prove <plan>` and `just run <plan>`.

## How safe is this, really?

The contracts are real and the prover discharges them statically before
any body executes. The example plans use tight scoping: filesystem
writes can't escape `./scratch/`, fetches can't leave the configured
host allowlist, env reads can't leak unlisted variables. An agent that
writes its own plan and proves it earns those same guarantees.

Two failure modes to know about:

1. **An agent writes a plan with a loose contract** (e.g. `no_guarantees()`).
   The prover discharges it as written and the body runs. The contracts
   are *agent-declared*: there is no default-deny outside of them.
2. **An agent passes a path that doesn't start with the scope prefix**
   (e.g. literal `/etc/passwd` instead of `./scratch/...`). The
   prover correctly rejects this — the scope contract is enforced by
   `str.startswith` over the symbolic argument. The agent has to use
   the scope idiom to earn approval.

The demo intentionally hands you all the rope. The convention in
`AGENTS.md` is what keeps things tidy.

## License

MIT.
