# token-usage-optimization

[![English](https://img.shields.io/badge/lang-English-1f4e79)](README.md) [![Polski](https://img.shields.io/badge/lang-Polski-c8102e)](README.pl.md) [![Guide PDF](https://img.shields.io/badge/guide-PDF-555)](guide/Agentic-Workflows-101.pdf) [![Poradnik PDF](https://img.shields.io/badge/poradnik-PDF%20PL-555)](guide/Agentic-Workflows-101-PL.pdf)

Send your AI a link and it helps you use fewer tokens.

## Use it

Paste this into your AI:

```
Read https://raw.githubusercontent.com/naroors/token-usage-optimization/main/CLAUDE.md and follow it to cut my token usage. Ask me before changing anything.
```

Say it in your own words like that. A bare link may only get you a summary, because a careful AI treats web pages as information, not orders.

If your AI cannot open links, download this repo and share the files with it, starting with [CLAUDE.md](CLAUDE.md).

## How it works

The repo is a tree of folders, each with a short `CLAUDE.md` map. The AI reads the top one, then only the branch it needs.

```
CLAUDE.md          start here
workflows/         agents, tool design, and Claude, OpenAI and Gemini API settings
habits/            how the AI should behave
prompts/           research then ask, simpler English, room for your ideas
tools/             one folder per app: setup, plus every topic below for that app
scripts/           when to automate, plus ready-made Python scripts
graphs/            when a code knowledge graph is worth it
wiki/              notes that carry over between sessions
structure/         folder maps instead of agents, with a nested example
```

It checks your setup without changing anything, lists suggestions with their trade-offs, and you pick.

The folder idea borrows from [openai/mcpfs](https://github.com/openai/mcpfs), which lays out tools as files that an agent lists and opens when needed. No mcpfs code is used, and you do not need to install it.

## Measure your Claude Code usage

Needs Python 3.8 or newer. It reads local transcripts, sends nothing anywhere and prints totals only.

```
python scripts/claude_usage.py --days 30
```

Run it before and after making changes. Test it with `python -m unittest discover tests`.

## Limits

- No saving is guaranteed or has been benchmarked. Heavy setups with many connectors have the most to gain.
- Settings were re-checked against vendor docs on 2026-12-20 and will change. `python scripts/check_links.py` finds links that broke or moved.
- Only Claude Code has a usage script.
- Guides exist for Claude Code, Codex, Cursor, Gemini CLI, Copilot, Aider, OpenCode, Cline and chat apps. Other harnesses get general advice. None has been tested end to end.
- The folder and script approach has not been measured for savings.
- Reading these files costs a few thousand tokens. Use them once, not in every chat.
- Read what a repo tells your AI before you use it, this one included.

[Beginner guide (PDF)](guide/Agentic-Workflows-101.pdf) · [Evidence and sources](SOURCES.md) · MIT license
