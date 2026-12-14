#!/usr/bin/env python3
"""Check that every relative Markdown link and backticked repo path resolves.

First line of output is `pass: ...` or `fail: ...` (for 03_update-knowledge check.md).
Usage: python3 _tools/check_links.py
"""
import pathlib
import re
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
# backticked paths that start at a known top-level folder, without placeholders
PATH = re.compile(r"`((?:_shared|_templates|_tools|0\d_[a-z-]+)/[^`<>*\s]*)`")
SKIP = {"output/", "output"}


def main():
    problems = []
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (md.parent / unquote(target)).exists():
                problems.append(f"{md.relative_to(ROOT)}: link -> {target}")
        for target in PATH.findall(text):
            if "YYYY" in target or target.rstrip("/").endswith(tuple(SKIP)):
                continue
            if not (ROOT / target).exists():
                problems.append(f"{md.relative_to(ROOT)}: path -> {target}")
    if problems:
        print(f"fail: {len(problems)} unresolved link(s)")
        print("\n".join(problems))
        return 1
    print("pass: all links and repo paths resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
