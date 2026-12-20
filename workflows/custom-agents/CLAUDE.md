# Custom agents and SDKs

## Any stack

1. Put fixed content first (tools, system prompt, documents) and changing content last, so caching works.
2. Give the agent only the tools the task needs.
3. Cap turns and tool output. Return summaries and offer the rest on request.
4. Do mechanical steps in code, not in the model.
5. Log usage for each run. Compare cost per finished task, not per call.
6. Trimming old history can break the cache. Measure before and after.

## Claude Agent SDK (Python)

| Option | Effect |
|---|---|
| `disallowed_tools` | A bare tool name removes the tool from context |
| `tools` | Sets which built-in tools exist |
| `allowed_tools` | Approves automatically. It does not restrict |
| `max_turns`, `max_budget_usd` | Stop the run at a limit; the cost is an estimate |
| `model`, `effort` | Cheaper model or less reasoning |
| `setting_sources` | Controls which settings and `CLAUDE.md` files load |

## OpenAI Agents SDK

- `max_turns` on `Runner.run`.
- `result.context_wrapper.usage` for token counts, with cached tokens.
- `is_enabled` on agent tools and `defer_loading=True` with `ToolSearchTool()` to expose fewer tools.
- `RunConfig(call_model_input_filter=...)` or `ToolOutputTrimmer` to shorten old tool output.

Docs: https://code.claude.com/docs/en/agent-sdk/python and https://openai.github.io/openai-agents-python/
