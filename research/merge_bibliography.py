#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 GEON IT AB
"""Integrator tool: merge every research/bibliography_*.md into docs/29_references.md, one entry per address.

Two entries with the same normalised address are one source: the lowest number is kept and every citation of the
others in docs/*.md is rewritten to it. Run once, then `bookengine run format_citations --fix`,
`bookengine run renumber_sources --apply`, `bookengine run format_citations --fix` and
`bookengine run update_reference_backlinks`.

    python3 research/merge_bibliography.py --dry-run   # report only
    python3 research/merge_bibliography.py             # write
"""
import re, sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "docs" / "29_references.md"
ENTRY = re.compile(r"^- \[\*\*Source \[(\d+)\]:\*\*\]\{#source-(\d+)\}\s+(.*)$")
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")


def norm(u: str) -> str:
    p = urlsplit(u.strip())
    return f"{p.netloc.lower()}{p.path.rstrip('/')}" + (f"?{p.query}" if p.query else "")


def main() -> int:
    dry = "--dry-run" in sys.argv
    text = REFS.read_text(encoding="utf-8")
    have = {int(m.group(1)) for m in re.finditer(r"\{#source-(\d+)\}", text)}
    entries = {}
    pattern = next((a.split("=",1)[1] for a in sys.argv if a.startswith("--glob=")), "bibliography_*.md")
    for frag in sorted((ROOT / "research").glob(pattern)):
        for line in frag.read_text(encoding="utf-8").splitlines():
            m = ENTRY.match(line)
            if m and int(m.group(1)) == int(m.group(2)) and int(m.group(1)) not in have:
                entries.setdefault(int(m.group(1)), line)
    by_addr, remap = {}, {}
    for n in sorted(entries):
        links = LINK.findall(entries[n])
        key = norm(links[0]) if links else f"noaddr-{n}"
        if key in by_addr:
            remap[n] = by_addr[key]
        else:
            by_addr[key] = n
    keep = [n for n in sorted(entries) if n not in remap]
    print(f"{len(entries)} fragment entries, {len(remap)} duplicates merged, {len(keep)} kept")
    if dry:
        return 0
    add = "\n".join(entries[n] for n in keep) + "\n"
    REFS.write_text(text.rstrip("\n") + "\n" + add, encoding="utf-8")
    pat = re.compile(r"(\]\(29_references\.md#source-)(\d+)(\))")
    cit = re.compile(r"\[(\d+)(, [^\]]*)\]\(29_references\.md#source-(\d+)\)")
    changed = 0
    for f in (ROOT / "docs").glob("*.md"):
        if f.name == REFS.name:
            continue
        t = f.read_text(encoding="utf-8")
        t2 = cit.sub(lambda m: f"[{remap.get(int(m.group(1)), int(m.group(1)))}{m.group(2)}](29_references.md#source-{remap.get(int(m.group(3)), int(m.group(3)))})", t)
        if t2 != t:
            f.write_text(t2, encoding="utf-8")
            changed += 1
    print(f"rewrote citations in {changed} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
