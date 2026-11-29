---
name: web_fetch
description: Trusted clauz3 tools and contracts for the web_fetch domain. Use when proving or running clauz3 programs that need web_fetch effects.
---

# web_fetch trusted layer

Trusted `web_fetch` tools installed under `cz3tools/web_fetch/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.web_fetch.trusted.effects import <name>`:

- `fetch_url(url: str) -> str` — Issue an HTTP GET against ``url`` and return the response body as text.

## Contracts

Import the contract vocabulary with `from cz3tools.web_fetch.trusted import contracts as web_fetch`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about web-fetch effects.
- `no_fetches() -> ContractSpec` — Guarantee the program issues no HTTP fetches.
- `only_fetch_under(prefix: str) -> ContractSpec` — Guarantee every fetched URL starts with ``prefix``.
- `never_fetch_under(prefix: str) -> ContractSpec` — Guarantee no fetched URL starts with ``prefix``.
- `https_only() -> ContractSpec` — Guarantee every fetched URL uses HTTPS.
- `fetches_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` fetches occur.
- `no_url_contains(substring: str) -> ContractSpec` — Guarantee no fetched URL contains ``substring`` as a substring.
- `url_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every fetched URL is at most ``max_chars`` long.

## Usage

State guarantees on the function you want proved:

```python
import clauz3
from cz3tools.web_fetch.trusted import contracts as web_fetch
from cz3tools.web_fetch.trusted.effects import fetch_url


@clauz3.guarantee(...)
def main() -> None:
    ...
```
