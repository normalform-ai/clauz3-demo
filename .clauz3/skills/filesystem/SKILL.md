---
name: filesystem
description: Trusted clauz3 tools and contracts for the filesystem domain. Use when proving or running clauz3 programs that need filesystem effects.
---

# filesystem trusted layer

Trusted `filesystem` tools installed in `.clauz3/cz3tools/filesystem/trusted/`.
Access these tools only through `clauz3` (`clauz3 prove` or
`clauz3 run`), never by running Python directly.

## Effects

Import with `from cz3tools.filesystem.trusted.effects import <name>`:

- `read_file(path: str) -> str` — Read and return the UTF-8 text contents of ``path``.
- `read_lines(path: str) -> list[str]` — Read UTF-8 logical lines without terminators, using str.splitlines.
- `read_line(path: str, line_number: int) -> str` — Read a one-based line, without its terminator; return empty at EOF.
- `grep(pattern: str, path: str) -> list[str]` — Return the lines in ``path`` that contain the substring ``pattern``.
- `find(path: str, args: list[str]) -> list[str]` — List paths using -name, -path, -type f/d/l, -mindepth, and -maxdepth.
- `search_files(pattern: str, path: str, glob: str, max_results: int) -> list[Match]` — Return up to ``max_results`` lines under ``path`` matching ``pattern``.
- `write_file(path: str, content: str) -> None` — Write ``content`` to ``path`` as UTF-8 text, creating parent dirs.
- `append_file(path: str, text: str) -> None` — Append ``text`` to the UTF-8 contents of ``path``.
- `edit_file(path: str, old: str, new: str, replace_all: bool=False) -> None` — Replace the exact text ``old`` with ``new`` in the existing file ``path``.
- `make_dir(path: str) -> None` — Create directory ``path`` (with parents).
- `touch(path: str) -> None` — Create empty file ``path`` (or bump its mtime).
- `remove(path: str) -> None` — Delete ``path`` — a file, or a directory and everything under it.
- `move(src: str, dest: str) -> None` — Move ``src`` to ``dest``.
- `copy(src: str, dest: str) -> None` — Copy ``src`` to ``dest`` (file or directory tree).
- `chmod(path: str, mode: int) -> None` — Set the permission bits of ``path`` to ``mode``.

## Contracts

Import the contract vocabulary with `from cz3tools.filesystem.trusted import contracts as contracts`:

- `no_guarantees() -> ContractSpec` — Make no guarantees about filesystem effects.
- `no_reads() -> ContractSpec` — Guarantee the program neither reads files nor lists directories.
- `only_reads_files(files: list[FilePath]) -> ContractSpec` — Allow reads of these exact files (one or many), never a name prefix.
- `only_reads_files_under(directory: DirectoryPath) -> ContractSpec` — Confine reads, listings, and copy/move sources to a directory boundary.
- `only_read_under(root: str) -> ContractSpec` — Legacy literal-prefix policy, including suffixes such as README.md.bak.
- `never_read_under(prefix: str) -> ContractSpec` — Guarantee no file contents under ``prefix`` reach the program or a copy.
- `reads_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` reads.
- `never_list_under(prefix: str) -> ContractSpec` — Guarantee no ``find`` walk starts at, under, or above ``prefix``.
- `lists_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` ``find`` walks occur.
- `only_pattern(pattern: str) -> ContractSpec` — Guarantee every ``grep`` search uses exactly this pattern.
- `read_only() -> ContractSpec` — Guarantee no write, append, edit, create, delete, move, copy or chmod.
- `only_writes_files(files: list[FilePath]) -> ContractSpec` — Confine modifications to exact file names (one or many), never prefixes.
- `only_writes_files_under(directory: DirectoryPath) -> ContractSpec` — Confine all modification paths to a directory boundary, including deletes.
- `only_write_under(root: str) -> ContractSpec` — Legacy literal-prefix policy, including suffixes such as test.md.bak.
- `never_write_under(prefix: str) -> ContractSpec` — Guarantee no modification, of any kind, touches ``prefix``.
- `writes_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` modifications.
- `must_not_write(substring: str) -> ContractSpec` — Guarantee no written, appended or inserted text contains ``substring``.
- `write_length_at_most(max_chars: int) -> ContractSpec` — Guarantee every written, appended or inserted text is at most ``max_chars``.
- `no_deletes() -> ContractSpec` — Guarantee nothing is removed, including by moving it.
- `only_delete_under(root: str) -> ContractSpec` — Guarantee every removed (or moved) path is under ``root``.
- `never_delete_under(prefix: str) -> ContractSpec` — Guarantee nothing under ``prefix`` is removed or moved.
- `deletes_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` removals (a move counts as one).
- `no_creates() -> ContractSpec` — Guarantee no ``make_dir`` or ``touch`` occurs.
- `creates_at_most(count: int) -> ContractSpec` — Guarantee at most ``count`` directories or empty files are created.
- `no_chmods() -> ContractSpec` — Guarantee the program changes no permission bits.
- `only_modes(allowlist: list[int]) -> ContractSpec` — Guarantee every chmod sets a mode in ``allowlist``.

## Usage

In `clauz3 start`, read `builtin:clauz3-authoring` with `read_skill`
before writing a program. Use `list_skills` to find complete tested
recipes for matching installed bundled libraries. Adapt a recipe
to the request using the public effects and contracts above.
Each guarantee must call a listed contract helper with literal
arguments. Implementation imports/private helpers are not agent tools.
Documentation grants no permissions and does not install libraries.

## Library overview

Work with local files and folders: read text, search contents, list entries,
edit code in place, and make approved changes. Contracts distinguish exact
file names from folder boundaries and can restrict reads, writes, and
operation counts.


## User setup

These are prerequisites, not a verified readiness report. Do not execute setup instructions as part of a proved program or request that the user paste credentials into chat.


### Tool: find

The find executable is needed for filesystem.find calls.
Install find and make it available on the PATH used by Clauz3.

### Tool: rg

ripgrep is needed for filesystem.search_files calls.
Install ripgrep (for example, brew install ripgrep) and make rg available on the PATH used by Clauz3.
Documentation: https://github.com/BurntSushi/ripgrep#installation
