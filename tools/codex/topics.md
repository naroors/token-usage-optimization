# OpenAI Codex: every topic

The setup advice is in [CLAUDE.md](CLAUDE.md). Check setting names in the current docs.

## Structure (folder maps)

`AGENTS.md` in each folder (`scaffold.py path --name AGENTS.md`). Codex reads them from the project root down to the folder where it starts, not deeper: list deeper maps in the top file. Total size limit: 32 KiB by default.

More: [structure](../../structure/CLAUDE.md)

## Habits

New session per task. Lower `model_reasoning_effort` for routine work. `/status` to check.

More: [habits](../../habits/CLAUDE.md)

## Prompts

Keep `AGENTS.md` as a short map. Start with research, ask up to three questions, then build. 

More: [prompts](../../prompts/CLAUDE.md)

## Scripts

Run scripts in the terminal and read only the summary. `tool_output_token_limit` caps what stays in history.

More: [scripts](../../scripts/CLAUDE.md)

## Code graphs

Use search first. A graph tool can be added under `mcp_servers`.

More: [graphs](../../graphs/CLAUDE.md)

## Wiki

Keep `wiki/` in the project and name `wiki/index.md` in `AGENTS.md`.

More: [wiki](../../wiki/CLAUDE.md)

## Workflows

Unattended: `codex exec`. Set a time limit outside it.

More: [workflows](../../workflows/CLAUDE.md)
