# Wiki: keep what you learned

Idea from Andrej Karpathy's [LLM wiki note](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): the AI keeps notes in Markdown, so it does not work out the same things again from raw sources.

Use it for knowledge that returns across many sessions. Skip it for one-off tasks. Ask the user before you create it.

```
wiki/
  CLAUDE.md    rules for this wiki
  index.md     one line per page
  log.md       append only, newest last
  raw/         sources. Read them. Never edit them
  pages/       one topic per page, with links to sources
```

## Work

- **Add a source:** read it, update the pages it affects, update the index, add a log line.
- **Answer a question:** read the index first, then only the pages you need. Save a useful answer as a page.
- **Check:** from time to time, find contradictions, old claims, pages without links and missing pages.

Start each log line the same way, so that a command can read the last ones:

```
## [2026-01-31] ingest | Title
```

A wrong page spreads errors. Check important facts against the source. Writing notes costs tokens, and the saving was not measured.
