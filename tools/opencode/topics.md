# OpenCode: every topic

The setup advice is in [CLAUDE.md](CLAUDE.md). Check setting names in the current docs.

## Structure (folder maps)

`AGENTS.md` in each folder (`scaffold.py path --name AGENTS.md`). Nested files load when the folder is read.

More: [structure](../../structure/CLAUDE.md)

## Habits

New session per task. Set `compaction` and a cheaper `model` for routine work.

More: [habits](../../habits/CLAUDE.md)

## Prompts

List only always-needed files in `instructions`. Start with research, ask up to three questions, then build. 

More: [prompts](../../prompts/CLAUDE.md)

## Scripts

Run scripts in the terminal and read only the summary. `tool_output` caps long output.

More: [scripts](../../scripts/CLAUDE.md)

## Code graphs

Use search first. Add a graph tool as an MCP server only for large codebases.

More: [graphs](../../graphs/CLAUDE.md)

## Wiki

Keep `wiki/` in the project and name `wiki/index.md` in `AGENTS.md`.

More: [wiki](../../wiki/CLAUDE.md)

## Workflows

Limit each agent's permissions to what its job needs.

More: [workflows](../../workflows/CLAUDE.md)
