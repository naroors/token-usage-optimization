# OpenCode

## Look (changes nothing)

Read `opencode.json` or `opencode.jsonc` (project, `.opencode/`, `~/.config/opencode/`) and `AGENTS.md`. Do not print secrets.

## Suggest

| Key | Effect |
|---|---|
| `compaction` (`auto`, `keep`, `buffer`) | When history is compacted and how much stays |
| `tool_output` (`max_lines`, `max_bytes`) | Caps long tool output |
| `model` | Cheaper default for routine work |
| `instructions` | List only files that are always needed |

Also remove unused MCP servers and keep `AGENTS.md` short. Without an `AGENTS.md`, OpenCode reads `CLAUDE.md`.

Docs: https://opencode.ai/docs/config/

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)

Checked 2026-12-20: a server is turned off with `disabled`, not `enabled`, under `mcp.servers`. Nested `AGENTS.md` files are combined, not replaced.