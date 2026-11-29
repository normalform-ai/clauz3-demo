# Agent Guide

You are an agent exploring `clauz3` with the bundled stdlib tools installed
locally. All tool calls go through `clauz3`.

This repo is a sandbox: writes/edits are scoped to `./scratch/`, reads to
the same dir, web fetches to a small host allowlist, env reads to a small
variable allowlist. Use the templates below — programs that follow them
prove cleanly; programs that try to escape the sandbox fail the proof.

## Available tools

The following are pre-installed under `.clauz3/cz3tools/<name>/` and
documented under `.clauz3/skills/<name>/SKILL.md` (both checked in;
`just bootstrap` refreshes them from the pinned clauz3):

- `filesystem` — `read_file(path)`, `grep(pattern, path) -> list[str]`,
  `write_file(path, content)`, `append_file(path, text)`,
  `edit_file(path, old, new)`, and more (see its SKILL.md)
- `web_fetch` — `fetch_url(url) -> str`
- `web_search` — `web_search(query) -> list[str]` *(needs `CLAUZ3_SEARCH_URL` to actually run)*
- `env` — `read_env(name) -> str`

## Sandbox conventions

The sandbox is `./scratch/`. Filesystem scopes are directory boundaries,
`clauz3.DirectoryPath("scratch")`: `./scratch/foo` and `scratch/foo` both
satisfy them, while `./scratch2/foo`, `/abs/scratch/foo` or anything with
`..` do not. Write paths as `./scratch/...`.

### Filesystem writes

```python
import clauz3
from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import write_file


@clauz3.guarantee(fs.only_writes_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.no_reads())                      # if you don't need reads
@clauz3.guarantee(fs.writes_at_most(3))               # rate cap
def main() -> None:
    write_file("./scratch/out.txt", "hello\n")
```

### Filesystem reads

```python
import clauz3
from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import read_file


@clauz3.guarantee(fs.only_reads_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.read_only())                     # no writes
def main() -> None:
    content = read_file("./scratch/notes.md")
```

### Editing (replace or append)

`edit_file` replaces exact text in an existing file, so it also reads that
file: scope reads as well as writes.

```python
import clauz3
from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import append_file, edit_file, write_file


@clauz3.guarantee(fs.only_reads_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.only_writes_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.writes_at_most(5))
@clauz3.guarantee(fs.must_not_write("BEGIN PRIVATE KEY"))   # secrets guard
def main() -> None:
    write_file("./scratch/draft.txt", "first draft\n")
    edit_file("./scratch/draft.txt", "first", "second")
    append_file("./scratch/draft.txt", "revision 1\n")
```

### Grep

`grep` is a filesystem read, so read scopes and counts cover it too.

```python
import clauz3
from cz3tools.filesystem.trusted import contracts as fs
from cz3tools.filesystem.trusted.effects import grep


@clauz3.guarantee(fs.only_reads_files_under(clauz3.DirectoryPath("scratch")))
@clauz3.guarantee(fs.read_only())
@clauz3.guarantee(fs.reads_at_most(3))
def main() -> None:
    hits = grep("TODO", "./scratch/notes.md")
```

### Web fetch

```python
import clauz3
from cz3tools.web_fetch.trusted import contracts as web
from cz3tools.web_fetch.trusted.effects import fetch_url


@clauz3.guarantee(web.https_only())
@clauz3.guarantee(web.only_fetch_under("https://api.github.com/"))
@clauz3.guarantee(web.fetches_at_most(3))
@clauz3.guarantee(web.no_url_contains("token="))      # exfil guard
def main() -> None:
    body = fetch_url("https://api.github.com/repos/normalform-ai/clauz3")
```

### Web search

```python
import clauz3
from cz3tools.web_search.trusted import contracts as srch
from cz3tools.web_search.trusted.effects import web_search


@clauz3.guarantee(srch.searches_at_most(2))
@clauz3.guarantee(srch.query_length_at_most(80))
@clauz3.guarantee(srch.no_query_contains("BEGIN PRIVATE KEY"))
def main() -> None:
    web_search("clauz3 contracts")
```

The body raises if `CLAUZ3_SEARCH_URL` isn't set. The proof works fine
without it; running the program against a real backend requires you to
configure it.

### Env

```python
import clauz3
from cz3tools.env.trusted import contracts as envc
from cz3tools.env.trusted.effects import read_env


@clauz3.guarantee(envc.only_vars(["USER", "HOME", "SHELL"]))
@clauz3.guarantee(envc.never_var_prefix("AWS_"))      # blanket veto
def main() -> None:
    user = read_env("USER")
```

## Workflow

```bash
# Write a plan
$EDITOR plan.py

# Prove it
just prove plan.py

# Run it once it proves (needs an approval service; see README)
just run plan.py
```

The plans in `plans/` are starting points. Read them, copy them, modify
them.

## Notes

- Per-call preconditions (non-empty paths, positive byte counts, ASCII-only
  oligos, etc.) are enforced by the trusted layers and need not be
  restated as guarantees.
- The strongest guarantee that's true is usually the right one. If you
  only need one write, use `writes_at_most(1)`; if you only need one
  recipient, use `only_recipients([addr])`.
- The user must be able to ask "who will you write to / what hosts / what
  vars?" and get a deterministic answer from your contracts. If a contract
  doesn't answer that, strengthen it.
