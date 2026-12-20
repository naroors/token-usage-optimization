# Gemini API

Checked 2026-12-20. Confirm in the [caching docs](https://aistudio.google.com/docs/caching).

**From 2027-01-12, Gemini 4 charges 1.25x input price to write the cache.** For one-off prompts, you can set `cache_control: {"mode": "off"}`.

1. Put timestamps, IDs and the question last. Keep `thinking_level`, tools and the system instruction fixed.
2. Lower `thinking_level` to save thinking tokens. A small `max_output_tokens` cuts off answers and still bills the thinking.
3. Set media resolution. Per image: low 280, medium 560, high 1,120 tokens. Use high only for small text.
4. On Gemini 4, very short follow-ups reuse less of the cache: at least the last 2,050 tokens are computed again.

Docs: [thinking](https://aistudio.google.com/docs/thinking), [media resolution](https://aistudio.google.com/docs/media-resolution)

Checked 2026-12-20: all of the above is current. Allowed `thinking_level` values depend on the model. The pages moved to aistudio.google.com.