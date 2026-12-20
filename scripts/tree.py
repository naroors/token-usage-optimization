#!/usr/bin/env python3
"""List the folder maps (CLAUDE.md / AGENTS.md / GEMINI.md) of a project. Read-only, no network.

Output: one line per map: "path (N lines): title".
With --check, also report maps over --max-lines and relative links to missing files.
Exit codes: 0 ok (including no maps), 1 missing directory or --check problems, 2 bad arguments.
"""
import argparse
import os
import re
import sys
from pathlib import Path

NAMES = ("CLAUDE.md", "AGENTS.md", "GEMINI.md")
SKIP = {"node_modules", "target", "dist", "build", "vendor", "venv", "__pycache__"}
MAX_BYTES = 256 * 1024
LINK = re.compile(r"\]\(([^)#\s]+)")


def find_maps(root, max_depth):
    for folder, dirs, files in os.walk(root):
        depth = len(Path(folder).relative_to(root).parts)
        dirs[:] = [] if depth >= max_depth else sorted(
            d for d in dirs if d not in SKIP and not d.startswith("."))
        for name in NAMES:
            if name in files:
                yield Path(folder) / name


def read(path):
    with path.open(encoding="utf-8", errors="replace") as handle:
        return handle.read(MAX_BYTES)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--depth", type=int, default=8)
    parser.add_argument("--max-entries", type=int, default=200)
    parser.add_argument("--max-lines", type=int, default=60)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        print("error: directory not found", file=sys.stderr)
        return 1
    problems = []
    for index, path in enumerate(find_maps(args.root, args.depth)):
        if index >= args.max_entries:
            print("truncated: more maps exist; raise --max-entries", file=sys.stderr)
            return 1 if args.check else 0
        text = read(path)
        lines = text.splitlines()
        rel = path.relative_to(args.root).as_posix()
        title = next((l.lstrip("# ").strip() for l in lines if l.startswith("#")), "(no title)")
        print(f"{rel} ({len(lines)} lines): {title}")
        if args.check:
            if len(lines) > args.max_lines:
                problems.append(f"{rel}: over {args.max_lines} lines")
            prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
            problems += [f"{rel}: missing link target {t}" for t in LINK.findall(prose)
                         if "://" not in t and not (path.parent / t).exists()]
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
