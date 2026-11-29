# ruff: noqa: F821
"""02_summarize — read ./scratch/notes.md and append a banner to it.

Stacks filesystem guarantees: every read AND every write is confined to
./scratch/. Reads are bounded; writes are bounded.
"""

from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import append_file, read_file

import clauz3


@clauz3.guarantee(fs.only_reads_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.only_writes_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.reads_at_most(1))
@clauz3.guarantee(fs.writes_at_most(1))
@clauz3.guarantee(fs.write_length_at_most(120))
def main() -> None:
    # The actual content read is opaque to the prover; we read it for the
    # side effect of demonstrating a scoped read, then append a banner.
    _ = read_file("./scratch/notes.md")
    append_file("./scratch/notes.md", "\n<!-- summarised by 02_summarize -->\n")
