# ruff: noqa: F821
"""01_hello — write a greeting into ./scratch/hello.txt.

The simplest possible clauz3 plan. Uses one effect (filesystem.write_file),
confines writes to the sandbox, caps the text length, and bounds the
number of writes. Proves cleanly; runs cleanly.
"""

from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import write_file

import clauz3


@clauz3.guarantee(fs.only_writes_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.writes_at_most(1))
@clauz3.guarantee(fs.write_length_at_most(200))
def main() -> None:
    write_file("./scratch/hello.txt", "hello from the clauz3 demo\n")
