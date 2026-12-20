# Gemini CLI

Google's docs say Gemini CLI was replaced by Antigravity CLI for free and Google One users on 2026-06-18. Check which one the user has; the keys below are for Gemini CLI.

## Look (changes nothing)

- Ask the user to run `/stats`.
- Read `~/.gemini/settings.json` and `.gemini/settings.json`. The project file wins.

## Suggest

| Key | Default | Effect | Loses |
|---|---|---|---|
| `model.compressionThreshold` | 0.5 | Lower compresses history sooner | Older detail |
| `tools.truncateToolOutputThreshold` | 40000 characters | Lower cuts long tool output | Detail in long logs |

Also remove unused MCP servers and extensions, keep `GEMINI.md` short, and start a new session per task.

Docs: https://geminicli.com/docs/cli/settings/

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)
