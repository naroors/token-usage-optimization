# Aider

## Look (changes nothing)

Ask the user to run `/tokens`.

## Suggest

| Command or option | Effect |
|---|---|
| `/drop` | Removes files you no longer need |
| `/clear` | Clears chat history |
| `/read-only` | Adds a file for reference only |
| `--map-tokens` (default 1k) | Smaller repo map; less knowledge of other files |
| `--cache-prompts` | Caches the prompt, on supported models |
| `/model`, `/reasoning-effort` | Cheaper model or less reasoning for routine work |

Docs: https://aider.chat/docs/usage/commands.html

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)

Checked 2026-12-20: the command-line flag for thinking budget is `--thinking-tokens`. `/think-tokens` is the in-chat command. The `--cache-prompts` default is off.