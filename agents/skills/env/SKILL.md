---
name: env
description: Trusted clauz3 tools and contracts for the env domain. Use when proving or running clauz3 programs that need env effects.
---

# env trusted layer

Trusted `env` tools installed under `cz3tools/env/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.env.trusted.effects import <name>`:

- `read_env(name: str) -> str` — Return the value of env var ``name``, or the empty string if unset.

## Contracts

Import the contract vocabulary with `from cz3tools.env.trusted import contracts as env`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about env-read effects.
- `no_env_reads() -> ContractSpec` — Guarantee the program reads no environment variables.
- `only_vars(allowlist: list[str]) -> ContractSpec` — Guarantee every env-var name read is in ``allowlist``.
- `never_vars(blocklist: list[str]) -> ContractSpec` — Guarantee no env-var name read is in ``blocklist``.
- `never_var_prefix(prefix: str) -> ContractSpec` — Guarantee no env-var name read starts with ``prefix``.
- `env_reads_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` env-var reads occur.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.env.trusted import contracts as env
from cz3tools.env.trusted.effects import read_env


@clauz3.guarantee(...)
def main() -> None:
    ...
```
