# Claude API

Checked 2026-12-20. Confirm names in the [context editing docs](https://platform.claude.com/docs/en/build-with-claude/context-editing). This feature needs a beta header.

| Technique | Name | Watch out |
|---|---|---|
| Clear old tool results | `clear_tool_uses_20250919`, with `trigger`, `keep`, `exclude_tools` | Clearing breaks the cache. Set `clear_at_least` so each clear is worth it |
| Clear old thinking | `clear_thinking_20251015`, with `keep` | Set `keep`. Without it, this can drop more than you expect |
| Save notes outside context | Memory tool, or a notes file | The agent must write before old results are cleared |
| Subagents return summaries | A description, not a measured saving | Each subagent also costs tokens |

Checked 2026-12-20: `clear_tool_uses_20250919` and `clear_thinking_20251015` are current. A newer server-side compaction edit, `compact_20260112`, exists; its settings were not checked. The old client-side `compaction_control` is deprecated in the TypeScript and Ruby SDKs. Cache reads cost 0.05x input on Opus 5.5 and Sonnet 5.5.