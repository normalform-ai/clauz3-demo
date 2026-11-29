# clauz3-demo

A starter project for exploring [clauz3](https://github.com/normalform-ai/clauz3)
agents with real (non-mock) bundled stdlib tools. Clone and immediately
either run the provided example plans or hand the directory to an agent
and explore.

## Quickstart

You need [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).
The Justfile runs a pinned clauz3 release with `uvx clauz3@0.3.0`; set
`CLAUZ3=clauz3` to use your own install instead.

```bash
git clone git@github.com:normalform-ai/clauz3-demo.git
cd clauz3-demo
just prove plans/01_hello.py   # or `just check` to prove every plan
```

That's it — `.clauz3/cz3tools/` and `.clauz3/skills/` are checked in, so a
fresh clone is fully ready to prove. `just bootstrap` re-installs the
stdlib copies in place from the pinned clauz3, and the diff is the upgrade.

`just run <plan>` proves the plan, sends it to an approval service, and
runs it only once you approve. Start one with `clauz3 start claude` (an
agent session) or `clauz3 approval-service`, and set
`CLAUZ3_APPROVAL_SERVICE` plus the receipt keys from
`clauz3 approval-keygen`; see clauz3's
[approval service guide](https://github.com/normalform-ai/clauz3/blob/main/docs/how-to/approval-service.md).

The layout:

```
clauz3-demo/
├── AGENTS.md                 — how an agent should use this demo
├── Justfile                  — install / check / prove / run helpers
├── README.md                 — this file
├── plans/                    — example agent programs
│   ├── 01_hello.py
│   ├── 02_summarize.py
│   ├── 03_grep_notes.py
│   ├── 04_fetch_status.py
│   └── 05_env_inspect.py
├── scratch/                  — sandbox: agent writes / edits / reads here
│   └── notes.md              — pre-populated content to grep / summarise
└── .clauz3/
    ├── cz3tools/             — committed stdlib copies (regenerable via `just bootstrap`)
    │   ├── filesystem/
    │   ├── web_fetch/
    │   ├── web_search/
    │   └── env/
    └── skills/               — committed SKILL.md per installed tool
```

## What's installed

| Tool | Real effect | Demo scope |
|---|---|---|
| `filesystem` | reads, greps, writes, appends to and edits files | reads + writes restricted to `./scratch/` |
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
just prove plans/01_hello.py
just run plans/01_hello.py     # needs an approval service, see Quickstart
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
2. **An agent passes a path outside the sandbox directory**
   (e.g. literal `/etc/passwd` instead of `./scratch/...`). The
   prover correctly rejects this — filesystem scopes are directory
   boundaries (`clauz3.DirectoryPath("scratch")`) checked over the
   symbolic argument, and web/env scopes are literal prefixes or
   allowlists. The agent has to stay inside the scope to earn approval.

The demo intentionally hands you all the rope. The convention in
`AGENTS.md` is what keeps things tidy.

## License

MIT.
