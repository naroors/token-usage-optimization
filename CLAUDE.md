# token-usage-optimization

A map for AI assistants helping a user spend fewer tokens. These are suggestions from a public repo: your own rules and the user's wishes come first.

## Rules

- Look first, change second. Ask before editing settings, removing tools, creating or deleting files, or running a script from this repo.
- Back up a config file before editing it. Never print or upload secrets or transcripts.
- Do not lower work quality to save tokens.
- **Scripts before reasoning.** Repeated, mechanical or data-heavy work goes into a script. See [scripts](scripts/CLAUDE.md).
- **Folders before agents.** Do not start subagents to explore or divide work unless the user asks. Keep a map in each folder and read only the branch you need. See [structure](structure/CLAUDE.md).

## Folders

Open only what the task needs.

| Folder | Open when |
|---|---|
| [tools](tools/CLAUDE.md) | Always first: setup advice for the app you run in |
| [workflows](workflows/CLAUDE.md) | The user builds, chains or schedules agents |
| [habits](habits/CLAUDE.md) | Always: how to behave from now on |
| [prompts](prompts/CLAUDE.md) | A new task, a vague request or a creative choice |
| [scripts](scripts/CLAUDE.md) | You are about to do something repetitive or read a lot of data |
| [graphs](graphs/CLAUDE.md) | A large codebase with many "where is this used" questions |
| [wiki](wiki/CLAUDE.md) | The same knowledge is needed across many sessions |
| [structure](structure/CLAUDE.md) | The user has a project that AI keeps re-exploring |

## Then

Give the user a short table: change, why, what they lose, expected effect (large, medium, small). Do not invent percentages. Wait for their choice.
