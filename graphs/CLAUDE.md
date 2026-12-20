# Knowledge graphs for code

A graph stores what defines, imports and calls what. Asking it "who uses this?" can replace many searches and file reads.

## Is it worth it?

| Situation | Advice |
|---|---|
| Small project | No. Search and folder maps are enough |
| Large codebase, many "where is this used" questions | Try one and measure |
| Mostly documents or config | No |

## What to use, cheapest first

1. The editor's or app's own code search and go-to-definition.
2. [graph.py](../scripts/graph.py), for Python projects only. Installs nothing.
3. A dedicated tool such as [CodeGraph](https://github.com/colbymchenry/codegraph) (MIT, many languages). Third-party code: the user decides, after reading what it installs.

```
python scripts/graph.py path/to/project --symbol load_user
python scripts/graph.py path/to/project --file app/models.py
```

## Trade-offs

- One study: about 10x fewer tokens than file exploring, but answer quality 83% against 92%.
- CodeGraph's own benchmark reports 62% fewer tokens. It also reports more retrieved text left in context at the end.
- Fewer tokens does not always mean lower cost, because of caching.
- A graph tool's definitions are loaded context too. A stale graph gives wrong answers.

Treat graph results as leads and read the code before changing it. Sources: [SOURCES](../SOURCES.md).
