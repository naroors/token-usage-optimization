#!/usr/bin/env python3
"""Summarize Claude Code token usage from local transcripts. Read-only, no network.

Input:  *.jsonl files under --dir (default ~/.claude/projects).
Output: one JSON object on stdout:
  calls, sessions            API calls counted; main sessions seen
  tokens                     input, cache_write_5m, cache_write_1h, cache_read, output
  calls_by_model             {model: calls}
  median_first_call_context  tokens sent on each main session's first call in the window
  model_switches             model changes inside a main session
  skipped_files, truncated   unreadable or oversized files; true if --max-files was hit
No message text, file names or paths are printed.
Exit codes: 0 success (including no data), 1 directory missing, 2 bad arguments.
"""
import argparse
import json
import statistics
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

MAX_FILE_BYTES = 200 * 1024 * 1024


def read_calls(path):
    """Return {message id: (timestamp, model, usage)}; later lines replace earlier ones."""
    calls = {}
    with path.open(encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                row = json.loads(line)
                message = row["message"]
                usage = message["usage"]
                stamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00")).timestamp()
                if row["type"] == "assistant" and message["model"] != "<synthetic>":
                    calls[message["id"]] = (stamp, message["model"], usage)
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
    return calls


def split(usage):
    total_write = usage.get("cache_creation_input_tokens") or 0
    one_hour = (usage.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
    return {
        "input": usage.get("input_tokens") or 0,
        "cache_write_5m": total_write - one_hour,
        "cache_write_1h": one_hour,
        "cache_read": usage.get("cache_read_input_tokens") or 0,
        "output": usage.get("output_tokens") or 0,
    }


def summarize(root, days, max_files):
    since = time.time() - days * 86400
    files = sorted((p for p in root.rglob("*.jsonl") if p.stat().st_mtime >= since),
                   key=lambda p: p.stat().st_mtime, reverse=True)
    tokens = Counter(input=0, cache_write_5m=0, cache_write_1h=0, cache_read=0, output=0)
    models, first_contexts, seen = Counter(), [], set()
    switches = skipped = 0
    for path in files[:max_files]:
        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                skipped += 1
                continue
            calls = read_calls(path)
        except OSError:
            skipped += 1
            continue
        fresh = [(i, c) for i, c in calls.items() if c[0] >= since and i not in seen]
        fresh.sort(key=lambda item: item[1][0])
        seen.update(i for i, _ in fresh)
        for _, (_, model, usage) in fresh:
            tokens.update(split(usage))
            models[model] += 1
        if fresh and "subagents" not in path.relative_to(root).parts:
            first = split(fresh[0][1][2])
            first_contexts.append(sum(first.values()) - first["output"])
            names = [c[1] for _, c in fresh]
            switches += sum(a != b for a, b in zip(names, names[1:]))
    return {
        "days": days,
        "calls": sum(models.values()),
        "sessions": len(first_contexts),
        "tokens": dict(tokens),
        "calls_by_model": dict(models),
        "median_first_call_context": int(statistics.median(first_contexts)) if first_contexts else 0,
        "model_switches": switches,
        "skipped_files": skipped,
        "truncated": len(files) > max_files,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", type=Path, default=Path.home() / ".claude" / "projects")
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--max-files", type=int, default=5000)
    args = parser.parse_args(argv)
    if args.days < 1 or args.max_files < 1:
        parser.error("--days and --max-files must be at least 1")
    if not args.dir.is_dir():
        print("error: transcript directory not found", file=sys.stderr)
        return 1
    print(json.dumps(summarize(args.dir, args.days, args.max_files)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
