# ruff: noqa: F821
"""03_grep_notes — grep for TODO markers under ./scratch/.

Uses the grep stdlib tool, which shares the filesystem `read` marker.
The same `only_read_under` family of contracts therefore scopes both
read_file and grep calls when both layers are installed.
"""

from cz3tools.grep.trusted import contracts as grep_rules
from cz3tools.grep.trusted.effects import grep

import clauz3


@clauz3.guarantee(grep_rules.only_read_under("./scratch/"))
@clauz3.guarantee(grep_rules.searches_at_most(2))
def main() -> None:
    grep("TODO", "./scratch/notes.md")
