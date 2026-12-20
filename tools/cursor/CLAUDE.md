# Cursor

## Look (changes nothing)

- List `.cursor/rules/*.mdc`, `AGENTS.md` and configured MCP servers.
- Note which rules have `alwaysApply: true`. Those are sent with every request.

## Suggest

1. Turn off unused MCP servers.
2. Change `alwaysApply: true` rules to load on demand: use `globs` for file-specific rules, or a `description` so the agent decides. Loses: the rule is no longer guaranteed to be applied.
3. Keep rules short. Point to example files instead of copying them into a rule. Let a linter enforce style.
4. New chat for each task. Add only the files that matter.
5. Use a cheaper model or Auto for routine work.

Docs: https://cursor.com/docs/context/rules

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)

Not re-checked on 2026-12-20: Cursor's rules page now redirects to another host (docs.grok.com), so the rule names above come from earlier reading. Confirm them in the app's own settings.