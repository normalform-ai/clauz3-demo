# ruff: noqa: F821
"""04_fetch_status — fetch GitHub's public status JSON.

Demonstrates web_fetch with the full safety stack: HTTPS-only,
host-allowlist, fetch-count cap, exfil guard on URL contents.

The response body is discarded here; a richer plan would pipe it
through editor.edit_file (with both layers' scopes in effect) to write
the JSON into ./scratch/.
"""

from cz3tools.web_fetch.trusted import contracts as web
from cz3tools.web_fetch.trusted.effects import fetch_url

import clauz3


@clauz3.guarantee(web.https_only())
@clauz3.guarantee(web.only_fetch_under("https://www.githubstatus.com/"))
@clauz3.guarantee(web.fetches_at_most(1))
@clauz3.guarantee(web.no_url_contains("token="))
@clauz3.guarantee(web.url_length_at_most(120))
def main() -> None:
    fetch_url("https://www.githubstatus.com/api/v2/status.json")
