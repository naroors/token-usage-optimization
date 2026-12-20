#!/usr/bin/env python3
"""Create missing folder maps in a project. Previews by default; --write creates files.

Never overwrites. Folders that are hidden or hold dependencies or build output are skipped.
Output: one line per map, "would create PATH" or "created PATH".
Exit codes: 0 ok, 1 missing directory or write error, 2 bad arguments.
"""
import argparse
import os
import sys
from pathlib import Path

from tree import NAMES, SKIP


def visible(folder):
    entries = sorted(folder.iterdir())
    dirs = [p for p in entries if p.is_dir() and not p.is_symlink()
            and p.name not in SKIP and not p.name.startswith(".")]
    files = [p for p in entries if p.is_file() and not p.name.startswith(".")
             and p.name not in NAMES]
    return dirs, files


def plan(root, name, depth, limit):
    """Yield (path, text) for folders up to depth that have content and no map."""
    queue, made = [(root, 0)], 0
    while queue and made < limit:
        folder, level = queue.pop(0)
        dirs, files = visible(folder)
        if level < depth:
            queue += [(d, level + 1) for d in dirs]
        if (folder / name).exists() or not (dirs or files):
            continue
        rows = [f"| {d.name}/ | TODO | TODO |" for d in dirs]
        rows += [f"| {f.name} | TODO | TODO |" for f in files[:20]]
        text = (f"# {folder.resolve().name}\n\nTODO: one sentence on what this folder is for.\n\n"
                "| Name | What | Open when |\n|---|---|---|\n" + "\n".join(rows) + "\n")
        made += 1
        yield folder / name, text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", type=Path)
    parser.add_argument("--name", choices=NAMES, default=NAMES[0])
    parser.add_argument("--depth", type=int, default=2)
    parser.add_argument("--max-files", type=int, default=30, help="most maps to create")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        print("error: directory not found", file=sys.stderr)
        return 1
    try:
        for path, text in list(plan(args.root, args.name, args.depth, args.max_files)):
            if args.write:
                with path.open("x", encoding="utf-8") as handle:
                    handle.write(text)
            print(("created " if args.write else "would create ")
                  + path.relative_to(args.root).as_posix())
    except OSError as error:
        print(f"error: {error.strerror}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
