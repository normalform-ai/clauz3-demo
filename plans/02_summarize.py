# ruff: noqa: F821
"""02_summarize — read ./scratch/notes.md and append a banner to it.

Combines two trusted layers (filesystem + editor) under stacked
guarantees: every read AND every edit is scoped to ./scratch/. Reads
are bounded; edits are bounded.
"""

from cz3tools.editor.trusted import contracts as ed
from cz3tools.editor.trusted.effects import append_file
from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import read_file

import clauz3


@clauz3.guarantee(fs.only_read_under("./scratch/"))
@clauz3.guarantee(ed.only_edit_under("./scratch/"))
@clauz3.guarantee(ed.edits_at_most(1))
@clauz3.guarantee(ed.append_length_at_most(120))
def main() -> None:
    # The actual content read is opaque to the prover; we read it for the
    # side effect of demonstrating a scoped read, then append a banner.
    _ = read_file("./scratch/notes.md")
    append_file("./scratch/notes.md", "\n<!-- summarised by 02_summarize -->\n")
