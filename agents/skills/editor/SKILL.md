---
name: editor
description: Trusted clauz3 tools and contracts for the editor domain. Use when proving or running clauz3 programs that need editor effects.
---

# editor trusted layer

Trusted `editor` tools installed under `cz3tools/editor/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.editor.trusted.effects import <name>`:

- `edit_file(path: str, new_text: str) -> None` — Replace the UTF-8 contents of ``path`` with ``new_text``.
- `append_file(path: str, text: str) -> None` — Append ``text`` to the UTF-8 contents of ``path``.

## Contracts

Import the contract vocabulary with `from cz3tools.editor.trusted import contracts as editor`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about editor effects.
- `no_edits() -> ContractSpec` — Guarantee the program performs no edits (replace or append).
- `no_appends() -> ContractSpec` — Guarantee the program performs no appends.
- `only_edit_under(root: str) -> ContractSpec` — Guarantee every edit (replace or append) has a path under ``root``.
- `never_edit_under(prefix: str) -> ContractSpec` — Guarantee no edit has a path under ``prefix``.
- `edits_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` edits occur.
- `replace_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every ``edit_file`` replacement is at most ``max_chars`` long.
- `append_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every ``append_file`` chunk is at most ``max_chars`` long.
- `must_not_replace(substring: str) -> ContractSpec` — Guarantee no full-replace contains ``substring`` (e.g. a banned token).
- `must_not_append(substring: str) -> ContractSpec` — Guarantee no append chunk contains ``substring``.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.editor.trusted import contracts as editor
from cz3tools.editor.trusted.effects import edit_file


@clauz3.guarantee(...)
def main() -> None:
    ...
```
