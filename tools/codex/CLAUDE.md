# OpenAI Codex

## Look (changes nothing)

- Ask the user to run `/status`.
- Read `~/.codex/config.toml` for enabled MCP servers. Do not print secrets from it.
- Check the size of any `AGENTS.md`.

## Suggest

| Key in `config.toml` | Effect | Loses |
|---|---|---|
| `mcp_servers.<id>.enabled = false` | Drops an unused server's tools | That integration |
| `model_reasoning_effort = "low"` or `"medium"` | Less reasoning on routine work | Depth on hard tasks |
| `model_verbosity = "low"` | Shorter answers | Explanation |
| `tool_output_token_limit` | Caps how much command output is kept | Detail in long logs |
| `model_auto_compact_token_limit` | Compacts history sooner | Older detail; compacting has its own cost |
| `web_search = "disabled"` | No web results in context | Current information |

Also keep `AGENTS.md` short and start a new session per task.

Docs: https://developers.openai.com/codex/config-reference

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)
