# Folders instead of agents

A new session, or a subagent, starts blank and re-explores the project. A short map in each folder lets one assistant go straight to the right place.

```
project/
  CLAUDE.md          what this is, how to run and test it, table of folders
  src/
    CLAUDE.md        what lives here, table of subfolders
    api/
      CLAUDE.md      rules and files for this part only
```

A working example is in [example](example/CLAUDE.md).

## Rules for a map

- Under 40 lines. Purpose first, then a table: name, what it is, when to open it.
- Only what the code cannot show quickly: commands, conventions, traps.
- Each fact in one place, the deepest folder it applies to.
- Folders that need no explanation get no map.
- Update the map in the same change that makes it wrong. A wrong map is worse than none.

## Which file name

Claude Code reads `CLAUDE.md`. Codex, Cursor and others read `AGENTS.md`. Use the one the app reads. Apps differ on when they load nested files, so open a folder's map yourself before working in it.

## Set it up

Ask the user first. From the token-usage-optimization folder:

```
python scripts/scaffold.py path/to/project
python scripts/scaffold.py path/to/project --write
python scripts/tree.py path/to/project --check
```

The first command only previews. Then replace each TODO with real content, and delete maps that add nothing.

One study found context files can raise cost without improving results, so keep maps short and drop those that do not help. Source: [SOURCES](../SOURCES.md).
