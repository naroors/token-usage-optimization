# Claude Code: every topic

The setup advice is in [CLAUDE.md](CLAUDE.md). Check setting names in the current docs.

## Structure (folder maps)

`CLAUDE.md` in each folder. Files in subfolders load when Claude reads files there. `scaffold.py path` creates them.

More: [structure](../../structure/CLAUDE.md)

## Habits

`/clear` between tasks, `/compact` with a focus, `/model` and `/effort` at the start.

More: [habits](../../habits/CLAUDE.md)

## Prompts

Put short rules in `CLAUDE.md` and longer methods in a skill, which loads when needed. Plan mode suits research first.

More: [prompts](../../prompts/CLAUDE.md)

## Scripts

Run scripts in the terminal and read only the summary. Save repeated steps in a skill with its script. A hook can filter long output.

More: [scripts](../../scripts/CLAUDE.md)

## Code graphs

Use search first. Add a graph tool as an MCP server only for large codebases.

More: [graphs](../../graphs/CLAUDE.md)

## Wiki

Keep `wiki/` in the project. In `CLAUDE.md`, write one line that points to `wiki/index.md`.

More: [wiki](../../wiki/CLAUDE.md)

## Workflows

Subagents: `.claude/agents/`, `model: haiku` for lookups. Unattended: `claude -p` with `--max-turns` and `--max-budget-usd`.

More: [workflows](../../workflows/CLAUDE.md)
