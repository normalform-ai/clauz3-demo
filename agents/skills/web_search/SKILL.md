---
name: web_search
description: Trusted clauz3 tools and contracts for the web_search domain. Use when proving or running clauz3 programs that need web_search effects.
---

# web_search trusted layer

Trusted `web_search` tools installed under `cz3tools/web_search/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.web_search.trusted.effects import <name>`:

- `web_search(query: str) -> list[str]` — Search for ``query`` and return a list of result URLs as strings.

## Contracts

Import the contract vocabulary with `from cz3tools.web_search.trusted import contracts as web_search`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about web-search effects.
- `no_searches() -> ContractSpec` — Guarantee the program issues no searches.
- `searches_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` searches occur.
- `query_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every search query is at most ``max_chars`` long.
- `no_query_contains(substring: str) -> ContractSpec` — Guarantee no search query contains ``substring``.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.web_search.trusted import contracts as web_search
from cz3tools.web_search.trusted.effects import web_search


@clauz3.guarantee(...)
def main() -> None:
    ...
```
