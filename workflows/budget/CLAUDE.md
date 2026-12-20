# Show the agent its budget

From Google research, [Budget-Aware Tool-Use](https://arxiv.org/abs/2511.17006).

After each turn, add a short note with the tool calls used and left, for each tool:

```
<budget>search: 6 used, 4 left</budget>
```

The agent then spends calls with more care. In one benchmark, the paper reports similar quality with fewer searches and 31% lower cost. Results will differ on other tasks.

Your code must count the calls and stop at the limit. Add the note at the end, so the cached start does not change.
