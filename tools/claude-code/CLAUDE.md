# Claude Code

## Look (changes nothing)

- Ask the user to run `/context` (what fills the window), `/usage` and `/mcp`.
- If Python is available, `../../scripts/claude_usage.py --days 30` summarizes local usage. Ask before downloading or running it, and read it first.

## Suggest, biggest first

1. **Trim startup context.** Disable MCP servers in `/mcp` and plugins in `/plugin` that are not used here. Look for the same service installed twice (connector, plugin and MCP server). The setting `disableClaudeAiConnectors` turns off claude.ai connectors in Claude Code. Loses: those integrations until re-enabled.
2. **Cheaper default model.** `/model`, Sonnet for daily work, Opus for hard design and debugging. Choose at session start. Loses: some ability on hard tasks.
3. **Lower effort** for routine work with `/effort`. Loses: some depth.
4. **Keep the cache.** `/clear` between unrelated tasks. Before a break longer than an hour, finish up and start a new session afterwards, since the cache expires.
5. **Compact with a goal** at a natural break: `/compact Focus on <what matters>`. Avoid compacting over and over.
6. **Short CLAUDE.md** (under 200 lines). Move workflows into skills.
7. **Cheap subagents** for simple lookups: `model: haiku` in the agent definition. Avoid agent teams when cost matters.
8. **Filter noisy commands** with a `PreToolUse` hook, keeping errors and the last lines. The costs page has an example. Loses: detail if the filter is too aggressive.

Settings live in `~/.claude/settings.json` (all projects) or `.claude/settings.json` (one project).

Docs: https://code.claude.com/docs/en/costs and https://code.claude.com/docs/en/settings-reference

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)
