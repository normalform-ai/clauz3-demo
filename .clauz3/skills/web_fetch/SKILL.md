---
name: web_fetch
description: Trusted clauz3 tools and contracts for the web_fetch domain. Use when proving or running clauz3 programs that need web_fetch effects.
---

# web_fetch trusted layer

Trusted `web_fetch` tools installed in `.clauz3/cz3tools/web_fetch/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.web_fetch.trusted.effects import <name>`:

- `fetch_url(url: str) -> str` — Issue an HTTP GET against ``url`` and return the response body as text.
- `post_url(url: str, body: str) -> str` — Issue an HTTP POST against ``url`` and return the response body as text.

## Contracts

Import the contract vocabulary with `from cz3tools.web_fetch.trusted import contracts as contracts`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about web requests.
- `no_fetches() -> ContractSpec` — Guarantee the program makes no web requests (neither GET nor POST).
- `no_posts() -> ContractSpec` — Guarantee the program never posts data to a website (no HTTP POSTs).
- `only_fetch_under(prefix: str) -> ContractSpec` — Guarantee every requested web address starts with ``prefix``.
- `never_fetch_under(prefix: str) -> ContractSpec` — Guarantee no requested web address starts with ``prefix``.
- `https_only() -> ContractSpec` — Guarantee every requested web address uses HTTPS.
- `fetches_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` web requests (GETs plus POSTs) occur.
- `no_url_contains(substring: str) -> ContractSpec` — Guarantee no requested web address contains the given text.
- `url_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every requested web address is at most ``max_chars`` long.

## Usage

In `clauz3 start`, read `builtin:clauz3-authoring` with `read_skill`
before writing a program. Use `list_skills` to find complete tested
recipes for matching installed bundled libraries. Adapt a recipe
to the request using the public effects and contracts above.
Each guarantee must call a listed contract helper with literal
arguments. Implementation imports/private helpers are not agent tools.
Documentation grants no permissions and does not install libraries.

## Library overview

Fetch web pages or make HTTP requests with contracts restricting URLs
and request payloads. Uses Python networking; no extra CLI is required.

