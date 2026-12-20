# Evidence and sources

Checked 2026-12-20. Figures come from the linked authors and were not reproduced here.

| Claim | Evidence |
|---|---|
| Loading tools on demand saves tokens | About 77k to 8.7k startup tokens in one test ([Anthropic](https://www.anthropic.com/engineering/advanced-tool-use)); 46.9% fewer total tokens in sessions that used MCP ([Cursor](https://cursor.com/blog/improved-token-efficiency)) |
| Keeping the prompt cache matters | Without caching a coding benchmark cost about 3x ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) |
| Context files can cost more than they help | Over 20% higher cost with no clear success gain ([arXiv 2602.11988](https://arxiv.org/abs/2602.11988)); other studies found benefits, so it is not settled |
| Trimming old context often is not always cheaper | With cheap cache reads, continuous masking raised cost on the models tested ([arXiv 2611.22238](https://arxiv.org/abs/2611.22238)) |
| Code graphs save tokens but can lose quality | 10x fewer tokens, 83% against 92% answer quality, 31 repos ([arXiv 2603.27277](https://arxiv.org/abs/2603.27277), abstract) |
| Graph tool vendor figures | 62% fewer tokens, 44% cheaper, one question on each of seven repos ([CodeGraph](https://github.com/colbymchenry/codegraph), its own benchmark) |
| Fewer tokens is not always lower cost | 38.4% less tool output, 6.8% higher bill ([arXiv 2607.12161](https://arxiv.org/abs/2607.12161), abstract) |
| "Be concise" saves little by itself in coding work | One project reports about 4-12% output savings from a terse instruction file ([claude-token-efficient](https://github.com/drona23/claude-token-efficient), read from a search summary) |

Be doubtful of "98% fewer tokens" claims that have no benchmark you can run.

## Prompt writing

- ASD-STE100 Simplified Technical English: https://www.asd-ste100.org (the sentence limits here come from third-party summaries). Its token or accuracy effect on AI prompts was not measured.

## Andrej Karpathy

- LLM wiki: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- autoresearch loop: https://github.com/karpathy/autoresearch
- Coding agent mistakes: https://x.com/karpathy/status/2015883857489522876 (read only as quoted by a third party)
- "Context engineering": https://x.com/karpathy/status/1937902205765607626 (read only as quoted in search results)

None of these was measured here for token savings.

## Vendor engineering

- https://www.anthropic.com/engineering/code-execution-with-mcp
- https://www.anthropic.com/engineering/writing-tools-for-agents
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://platform.claude.com/docs/en/build-with-claude/context-editing
- https://developers.openai.com/api/docs/guides/prompt-caching
- https://openai.com/index/unrolling-the-codex-agent-loop/
- https://aistudio.google.com/docs/caching
- https://arxiv.org/abs/2511.17006

The example figures illustrate one case each and are not benchmarks.

## Re-check on 2026-12-20

Re-read against the live pages: Claude Code, Codex, Gemini CLI, Copilot, Aider, OpenCode, Cline, both agent SDKs, and the Claude, OpenAI and Gemini API features. Studies and repos were confirmed, except:

- Cursor: its docs redirect to another host, so its rule names were not re-checked.
- The "31% lower cost" figure for budget-aware tool use was not in the paper's abstract and was removed.
- Some long pages were read through summaries. Treat exact defaults as unconfirmed until you see them in your own tool.

## Vendor docs

- https://platform.claude.com/docs/en/about-claude/pricing
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/settings-reference
- https://learn.chatgpt.com/docs/config-file/config-reference
- https://cursor.com/docs/context/rules
- https://geminicli.com/docs/cli/settings/
- https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions
- https://aider.chat/docs/usage/commands.html
- https://opencode.ai/docs/config/
- https://docs.cline.bot
- https://code.claude.com/docs/en/agent-sdk/python
- https://openai.github.io/openai-agents-python/
- https://support.claude.com/en/articles/9797557-usage-limit-best-practices
