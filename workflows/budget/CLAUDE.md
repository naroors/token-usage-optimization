# Show the agent its budget

From Google research, [Budget-Aware Tool-Use](https://arxiv.org/abs/2511.17006).

After each turn, add a short note with the tool calls used and left, for each tool:

```
<budget>search: 6 used, 4 left</budget>
```

The agent then spends calls with more care. In one benchmark, a budget of 10 searches reached about the same accuracy as an agent with a budget of 100, using fewer searches. A cost figure of 31% from an earlier reading was not confirmed. Results will differ on other tasks.

Your code must count the calls and stop at the limit. Add the note at the end, so the cached start does not change.
