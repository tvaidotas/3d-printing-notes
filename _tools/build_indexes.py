#!/usr/bin/env python3
"""Rebuild the catalog tables in each _shared/<shelf>/README.md from file frontmatter.

Only the text between the GENERATED markers is replaced. Usage: python3 _tools/build_indexes.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHARED = ROOT / "_shared"
BEGIN = "<!-- BEGIN GENERATED: run `python3 _tools/build_indexes.py`, do not edit by hand -->"
END = "<!-- END GENERATED -->"


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data = {}
    if not m:
        return data
    for line in m.group(1).splitlines():
        if ":" not in line or line.startswith(" "):
            continue
        key, val = line.split(":", 1)
        val = re.sub(r"\s+#.*$", "", val).strip().strip('"')
        data[key.strip()] = val
    return data


def table(shelf):
    files = sorted(p for p in shelf.glob("*.md") if p.name != "README.md")
    symptoms = shelf.name == "troubleshooting"
    head = "| File | Status | Summary |" + (" Symptoms |" if symptoms else "")
    sep = "|---|---|---|" + ("---|" if symptoms else "")
    rows = [head, sep]
    for p in files:
        fm = frontmatter(p)
        row = f"| [`{p.name}`]({p.name}) | {fm.get('status', '?')} | {fm.get('summary', fm.get('title', ''))} |"
        if symptoms:
            row += f" {fm.get('symptoms', '[]').strip('[]')} |"
        rows.append(row)
    if len(rows) == 2:
        rows.append("| _none yet_ |" + " |" * (3 if symptoms else 2))
    return "\n".join(rows)


def main():
    changed = 0
    for readme in sorted(SHARED.glob("*/README.md")):
        text = readme.read_text(encoding="utf-8")
        if BEGIN not in text or END not in text:
            print(f"skip (no markers): {readme.relative_to(ROOT)}")
            continue
        pre, rest = text.split(BEGIN, 1)
        _, post = rest.split(END, 1)
        new = f"{pre}{BEGIN}\n{table(readme.parent)}\n{END}{post}"
        if new != text:
            readme.write_text(new, encoding="utf-8")
            changed += 1
            print(f"updated: {readme.relative_to(ROOT)}")
    print(f"{changed} catalog(s) updated")


if __name__ == "__main__":
    sys.exit(main())
