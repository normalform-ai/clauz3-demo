# ruff: noqa: F821
"""03_grep_notes — grep for TODO markers under ./scratch/.

grep is a filesystem read, so the same `only_reads_files_under` and
`reads_at_most` contracts that scope read_file also scope grep.
"""

from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import grep

import clauz3


@clauz3.guarantee(fs.only_reads_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.read_only())
@clauz3.guarantee(fs.reads_at_most(2))
def main() -> None:
    grep("TODO", "./scratch/notes.md")
