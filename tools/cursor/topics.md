# Cursor: every topic

The setup advice is in [CLAUDE.md](CLAUDE.md). Check setting names in the current docs.

## Structure (folder maps)

`AGENTS.md` in root and subfolders, or `.cursor/rules/*.mdc` with `globs` (`scaffold.py path --name AGENTS.md`).

More: [structure](../../structure/CLAUDE.md)

## Habits

New chat per task. Add only the files that matter.

More: [habits](../../habits/CLAUDE.md)

## Prompts

Rules with a `description` load when the agent finds them relevant. Start with research, ask up to three questions, then build. 

More: [prompts](../../prompts/CLAUDE.md)

## Scripts

Run scripts in the terminal and read only the summary. Name the script in a rule so the agent reuses it.

More: [scripts](../../scripts/CLAUDE.md)

## Code graphs

Cursor indexes code already. Try that before a graph tool.

More: [graphs](../../graphs/CLAUDE.md)

## Wiki

Keep `wiki/` in the project and point to `wiki/index.md` from a short rule.

More: [wiki](../../wiki/CLAUDE.md)

## Workflows

Cheaper model for routine agent tasks. Turn off unused MCP servers for long runs.

More: [workflows](../../workflows/CLAUDE.md)
