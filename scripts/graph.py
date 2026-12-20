#!/usr/bin/env python3
"""Query who defines, calls and imports what in a Python project. Read-only, no network.

The graph is rebuilt from source on each run, so it is never stale.
--symbol NAME  lines that define NAME, call it or import it.
--file PATH    what the file imports, and which files import it (PATH relative to root).
Matching is by name only: two functions with the same name are not told apart,
and dynamic calls are missed.
Exit codes: 0 ok (including no matches), 1 missing directory or file, 2 bad arguments.
"""
import argparse
import ast
import os
import sys
from pathlib import Path

from tree import SKIP

MAX_BYTES = 1024 * 1024


def parse_all(root, max_files):
    """Return ({relative path: syntax tree}, skipped count, truncated)."""
    trees, skipped, seen = {}, 0, 0
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith("."))
        for name in sorted(f for f in files if f.endswith(".py")):
            if seen >= max_files:
                return trees, skipped, True
            seen += 1
            path = Path(folder) / name
            try:
                if path.stat().st_size > MAX_BYTES:
                    raise ValueError("too large")
                trees[path.relative_to(root).as_posix()] = ast.parse(path.read_bytes())
            except (OSError, SyntaxError, ValueError, RecursionError):
                skipped += 1
    return trees, skipped, False


def module_of(rel):
    parts = rel[:-3].split("/")
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def imports_of(rel, tree):
    """Yield (line, module name, imported names), with relative imports resolved."""
    package = rel.split("/")[:-1]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name, []
        elif isinstance(node, ast.ImportFrom):
            base = package[:len(package) - node.level + 1] if node.level else []
            module = ".".join(base + ([node.module] if node.module else []))
            yield node.lineno, module, [a.name for a in node.names]


def symbol(trees, name):
    for rel, tree in trees.items():
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if node.name == name:
                    yield f"defines {rel}:{node.lineno}"
            elif isinstance(node, ast.Call):
                func = node.func
                if name in (getattr(func, "id", None), getattr(func, "attr", None)):
                    yield f"calls {rel}:{node.lineno}"
        for line, _, names in imports_of(rel, tree):
            if name in names:
                yield f"imports {rel}:{line}"


def file_links(trees, target):
    modules = {module_of(rel): rel for rel in trees}

    def local(module, names):
        found = [modules[f"{module}.{n}".lstrip(".")] for n in names
                 if f"{module}.{n}".lstrip(".") in modules]
        return found or ([modules[module]] if module in modules else [])

    for rel, tree in trees.items():
        for line, module, names in imports_of(rel, tree):
            for other in local(module, names):
                if rel == target:
                    yield f"imports {other} (line {line})"
                elif other == target:
                    yield f"imported by {rel}:{line}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", type=Path)
    query = parser.add_mutually_exclusive_group(required=True)
    query.add_argument("--symbol")
    query.add_argument("--file")
    parser.add_argument("--max-files", type=int, default=5000)
    parser.add_argument("--limit", type=int, default=50, help="most result lines")
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        print("error: directory not found", file=sys.stderr)
        return 1
    trees, skipped, truncated = parse_all(args.root, args.max_files)
    target = args.file.replace("\\", "/") if args.file else None
    if target and target not in trees:
        print("error: file not found among parsed Python files", file=sys.stderr)
        return 1
    results = list(symbol(trees, args.symbol) if args.symbol else file_links(trees, target))
    for result in results[:args.limit]:
        print(result)
    print(f"{len(results)} matches, {min(len(results), args.limit)} shown; "
          f"{len(trees)} files parsed, {skipped} skipped"
          + ("; file limit hit" if truncated else ""), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
