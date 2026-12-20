# Scripts: automate instead of reasoning

A script's code is written once; after that each run costs only its output. Doing the same work by hand costs tokens every time.

## When to write one

- The same steps would happen more than twice (renaming, converting, checking, reporting).
- The answer is small but the data is large (logs, tables, many files).
- The result must be exact (counting, comparing, validating).

Do not write one for a single small edit.

## How

1. Look for an existing script or command first.
2. Python by default. Rust when the user's project already uses it or speed matters.
3. Print a short summary or compact JSON, never whole files. Add `--help`.
4. Reading is the default; changing needs an explicit flag such as `--write`.
5. Exit nonzero with a message on failure.
6. Put it in `scripts/` and list it in that folder's map so the next session reuses it.
7. Test it on sample data before using it on real files.

## Ready to use

All need Python 3.8 or newer. Only check_links.py uses the network.

| Script | Does | Changes files |
|---|---|---|
| [tree.py](tree.py) | Lists every folder map in one line each; `--check` finds long maps and dead links | No |
| [scaffold.py](scaffold.py) | Creates missing folder maps | Only with `--write` |
| [graph.py](graph.py) | Finds who defines, calls and imports what in Python code | No |
| [check_links.py](check_links.py) | Finds web links in these files that moved or broke, so advice stays current | No |
| [claude_usage.py](claude_usage.py) | Totals local Claude Code token usage | No |
