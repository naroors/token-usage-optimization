# GitHub Copilot

## Look (changes nothing)

- List `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` and `AGENTS.md`.
- In chat, the references list shows which instruction files were used.

## Suggest

1. Keep the repository-wide file short. All relevant instruction sets are sent together.
2. Move area rules to `.github/instructions/NAME.instructions.md` with `applyTo` globs.
3. Remove text that is repeated between these files.
4. New chat for each task. Turn off tools and MCP servers you do not use.

Copilot CLI commands were not checked. Docs: https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions

Structure, prompts, scripts, graphs, wiki and workflows for this tool: [topics](topics.md)

Checked 2026-12-20: on GitHub.com, path-specific instructions apply only to the Copilot cloud agent and code review. The nearest `AGENTS.md` wins.