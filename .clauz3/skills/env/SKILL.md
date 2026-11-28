---
name: env
description: Trusted clauz3 tools and contracts for the env domain. Use when proving or running clauz3 programs that need env effects.
---

# env trusted layer

Trusted `env` tools installed in `.clauz3/cz3tools/env/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.env.trusted.effects import <name>`:

- `read_env(name: str) -> str` — Return the value of env var ``name``, or the empty string if unset.

## Contracts

Import the contract vocabulary with `from cz3tools.env.trusted import contracts as contracts`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about reading environment variables.
- `no_env_reads() -> ContractSpec` — Guarantee the environment tool reads no environment variables.
- `only_vars(allowlist: list[str]) -> ContractSpec` — Guarantee every environment variable read is one of the listed names.
- `never_vars(blocklist: list[str]) -> ContractSpec` — Guarantee no environment variable read is one of the listed names.
- `never_var_prefix(prefix: str) -> ContractSpec` — Guarantee no environment variable read has a name starting with ``prefix``.
- `env_reads_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` environment variable reads occur.

## Usage

In `clauz3 start`, read `builtin:clauz3-authoring` with `read_skill`
before writing a program. Use `list_skills` to find complete tested
recipes for matching installed bundled libraries. Adapt a recipe
to the request using the public effects and contracts above.
Each guarantee must call a listed contract helper with literal
arguments. Implementation imports/private helpers are not agent tools.
Documentation grants no permissions and does not install libraries.

## Library overview

Read selected environment variables from the process running Clauz3.
Contracts can limit which variable names a program may inspect.

