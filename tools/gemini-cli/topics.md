# Gemini CLI: every topic

The setup advice is in [CLAUDE.md](CLAUDE.md). Check setting names in the current docs.

## Structure (folder maps)

`GEMINI.md` in each folder (`scaffold.py path --name GEMINI.md`). A subfolder file loads when a tool reads files in that folder.

More: [structure](../../structure/CLAUDE.md)

## Habits

New session per task. `/stats` to check.

More: [habits](../../habits/CLAUDE.md)

## Prompts

Keep `GEMINI.md` short. Start with research, ask up to three questions, then build. 

More: [prompts](../../prompts/CLAUDE.md)

## Scripts

Run scripts in the terminal and read only the summary. `tools.truncateToolOutputThreshold` cuts long output.

More: [scripts](../../scripts/CLAUDE.md)

## Code graphs

Use search first. Add a graph tool as an MCP server only for large codebases.

More: [graphs](../../graphs/CLAUDE.md)

## Wiki

Keep `wiki/` in the project and name `wiki/index.md` in `GEMINI.md`.

More: [wiki](../../wiki/CLAUDE.md)

## Workflows

Unattended: set turn and time limits. `model.maxSessionTurns` limits turns in a session.

More: [workflows](../../workflows/CLAUDE.md)
