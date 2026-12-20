# OpenAI API

Checked 2026-12-20. Some settings need GPT-5.6, GPT-6 or later. Confirm in the [caching guide](https://developers.openai.com/api/docs/guides/prompt-caching).

| Technique | Name | Watch out |
|---|---|---|
| Longer cache life | `prompt_cache_options.ttl: "12h"` | Writes cost more. Worth it if reuse is more than 30 minutes apart |
| Choose what is cached | `prompt_cache_options.mode: "explicit"` with `prompt_cache_breakpoint` | Wrong breakpoints mean no reuse |
| Cache reusable instructions | GPT-6.2+: put them in the first developer message, not `instructions` | `instructions` is billed uncached each time |
| Change effort mid-conversation | GPT-6+: append a `configuration_update` item | Keep the top-level effort unchanged |
| Separate customers | `prompt_cache_key` | Cached tokens still count toward rate limits |
| Less output | Lower `reasoning.effort` and `text.verbosity` | A low `max_output_tokens` can cut off the answer |

Keep earlier messages and the tool list exactly the same between turns. Append changes.

Checked 2026-12-20: write cost is 1.25x for `30m` and 2.5x for `12h`. Reads cost 0.1x, or 0.05x on some newer models. These settings do not change the older `prompt_cache_retention` parameter.