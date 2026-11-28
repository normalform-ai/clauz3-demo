---
name: web_search
description: Trusted clauz3 tools and contracts for the web_search domain. Use when proving or running clauz3 programs that need web_search effects.
---

# web_search trusted layer

Trusted `web_search` tools installed in `.clauz3/cz3tools/web_search/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.web_search.trusted.effects import <name>`:

- `web_search(query: str) -> list[str]` — Search for ``query`` and return a list of result URLs as strings.

## Contracts

Import the contract vocabulary with `from cz3tools.web_search.trusted import contracts as contracts`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about web searches.
- `no_searches() -> ContractSpec` — Guarantee the program makes no web searches.
- `searches_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` searches occur.
- `query_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every search query is at most ``max_chars`` long.
- `no_query_contains(substring: str) -> ContractSpec` — Guarantee no search query contains the given text.

## Usage

In `clauz3 start`, read `builtin:clauz3-authoring` with `read_skill`
before writing a program. Use `list_skills` to find complete tested
recipes for matching installed bundled libraries. Adapt a recipe
to the request using the public effects and contracts above.
Each guarantee must call a listed contract helper with literal
arguments. Implementation imports/private helpers are not agent tools.
Documentation grants no permissions and does not install libraries.

## Library overview

Find web results using a search backend you configure. Contracts can limit
query content and request counts. This library does not choose a search vendor.


## User setup

These are prerequisites, not a verified readiness report. Do not execute setup instructions as part of a proved program or request that the user paste credentials into chat.


### Configure a web-search backend

Search requests need a reachable JSON search endpoint.
Set CLAUZ3_SEARCH_URL before launching Clauz3. The backend must accept
a JSON object containing a query and return a JSON array of URL strings.
If your backend needs a key, supply CLAUZ3_SEARCH_API_KEY through your
local environment or secret manager; do not put its value in this file.

