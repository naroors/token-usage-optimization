#!/usr/bin/env python3
"""Check that the web links in a folder's Markdown files still work. Reads files, then visits each link.

Output: one line per problem, "STATUS URL" (STATUS is an HTTP code, "moved" when a link ends on a
different host, or "error"), then a summary on stderr. Some sites refuse automated requests,
so a problem line means "check by hand", not "broken".
Exit codes: 0 all links fine, 1 problems found or directory missing, 2 bad arguments.
"""
import argparse
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

URL = re.compile(r"https?://[^\s)>\]`\"']+")
SKIP_HOSTS = {"localhost", "127.0.0.1", "example.com"}


def find_urls(root):
    urls = {}
    for path in sorted(root.rglob("*.md")):
        if any(part.startswith(".") and part != ".github" for part in path.relative_to(root).parts):
            continue
        for url in URL.findall(path.read_text(encoding="utf-8", errors="replace")):
            url = url.rstrip(".,;:")
            if urllib.parse.urlparse(url).hostname not in SKIP_HOSTS:
                urls.setdefault(url, path.relative_to(root).as_posix())
    return urls


def check(url, timeout):
    request = urllib.request.Request(url, headers={"User-Agent": "link-checker"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            final = response.geturl()
            if urllib.parse.urlparse(final).hostname != urllib.parse.urlparse(url).hostname:
                return "moved", final
            return None, final
    except urllib.error.HTTPError as error:
        return str(error.code), url
    except (urllib.error.URLError, OSError, ValueError) as error:
        return "error", str(getattr(error, "reason", error))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--timeout", type=int, default=10)
    parser.add_argument("--max-urls", type=int, default=200)
    args = parser.parse_args(argv)
    if args.timeout < 1 or args.max_urls < 1:
        parser.error("--timeout and --max-urls must be at least 1")
    if not args.root.is_dir():
        print("error: directory not found", file=sys.stderr)
        return 1
    urls = find_urls(args.root)
    problems = 0
    for url, source in list(urls.items())[:args.max_urls]:
        status, detail = check(url, args.timeout)
        if status:
            problems += 1
            print(f"{status} {url}" + (f" -> {detail}" if status == "moved" else "") + f"  ({source})")
    print(f"{min(len(urls), args.max_urls)} links checked, {problems} to review"
          + ("; limit hit" if len(urls) > args.max_urls else ""), file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
