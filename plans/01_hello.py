# ruff: noqa: F821
"""01_hello — write a greeting into ./scratch/hello.txt.

The simplest possible clauz3 plan. Uses one effect (editor.edit_file),
scopes writes to the sandbox, caps total length, and bounds the number
of edits. Proves cleanly; runs cleanly.
"""

from cz3tools.editor.trusted import contracts as ed
from cz3tools.editor.trusted.effects import edit_file

import clauz3


@clauz3.guarantee(ed.only_edit_under("./scratch/"))
@clauz3.guarantee(ed.edits_at_most(1))
@clauz3.guarantee(ed.replace_length_at_most(200))
def main() -> None:
    edit_file("./scratch/hello.txt", "hello from the clauz3 demo\n")
