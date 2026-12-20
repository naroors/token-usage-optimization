# Design tools that return less

From Anthropic's [writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) and [code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp).

1. Give a tool a `concise` or `detailed` option. In one example: 72 against 206 tokens. Keep the IDs that later calls need.
2. Paginate, filter and truncate. Say how to ask for a narrower result.
3. Replace chains of small calls with one tool for the whole job.
4. Let the agent call tools from code, so large data is filtered before the model sees it. One illustration went from 150,000 to 2,000 tokens. It needs a safe sandbox.
