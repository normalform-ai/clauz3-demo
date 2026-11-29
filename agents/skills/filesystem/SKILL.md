---
name: filesystem
description: Trusted clauz3 tools and contracts for the filesystem domain. Use when proving or running clauz3 programs that need filesystem effects.
---

# filesystem trusted layer

Trusted `filesystem` tools installed under `cz3tools/filesystem/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.filesystem.trusted.effects import <name>`:

- `read_file(path: str) -> str` — Read and return the UTF-8 text contents of ``path``.
- `write_file(path: str, content: str) -> None` — Write ``content`` to ``path`` as UTF-8 text, creating parent dirs.

## Contracts

Import the contract vocabulary with `from cz3tools.filesystem.trusted import contracts as filesystem`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about filesystem effects.
- `read_only() -> ContractSpec` — Guarantee the program performs no filesystem writes.
- `no_reads() -> ContractSpec` — Guarantee the program reads no files.
- `only_read_under(root: str) -> ContractSpec` — Guarantee every file read has a path under ``root``.
- `only_write_under(root: str) -> ContractSpec` — Guarantee every file write has a path under ``root``.
- `never_read_under(prefix: str) -> ContractSpec` — Guarantee no file read has a path under ``prefix``.
- `never_write_under(prefix: str) -> ContractSpec` — Guarantee no file write has a path under ``prefix``.
- `writes_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` file writes occur.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.filesystem.trusted import contracts as filesystem
from cz3tools.filesystem.trusted.effects import read_file


@clauz3.guarantee(...)
def main() -> None:
    ...
```
