---
name: grep
description: Trusted clauz3 tools and contracts for the grep domain. Use when proving or running clauz3 programs that need grep effects.
---

# grep trusted layer

Trusted `grep` tools installed under `cz3tools/grep/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.grep.trusted.effects import <name>`:

- `grep(pattern: str, path: str) -> list[str]` — Return the lines in ``path`` that contain the substring ``pattern``.

## Contracts

Import the contract vocabulary with `from cz3tools.grep.trusted import contracts as grep`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about grep (or other read) effects.
- `only_read_under(root: str) -> ContractSpec` — Guarantee every grep search reads a file under ``root``.
- `never_read_under(prefix: str) -> ContractSpec` — Guarantee no grep search reads a file under ``prefix``.
- `searches_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` grep searches occur.
- `only_pattern(pattern: str) -> ContractSpec` — Guarantee every grep search uses exactly this pattern.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.grep.trusted import contracts as grep
from cz3tools.grep.trusted.effects import grep


@clauz3.guarantee(...)
def main() -> None:
    ...
```
