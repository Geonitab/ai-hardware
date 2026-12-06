#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 GEON IT AB
"""Merge the writers' bibliography fragments into docs/29_references.md.

Each chapter owner keeps new sources in research/bibliography_NN.md (NN = chapter number), as lines of the form

    - [**Source [N]:**]{#source-N} Author (Year). *Title.* Publisher. Available at: [url](url) (accessed YYYY-MM-DD).

with N inside the chapter's reserved range 100*NN+1 .. 100*NN+99 (chapter 2: 201-299, chapter 14: 1401-1499).
Sources 1 to 16 are the books of the series (source N is Book N) and are never edited here.

    python3 research/integrate_refs.py            # append every fragment entry not yet in the bibliography (working copy only)
    python3 research/integrate_refs.py --check    # report collisions, out-of-range numbers and duplicate URLs, change nothing

Writers run it in their working copy to test, and restore the file with `git checkout -- docs/29_references.md`
before they commit; the integrators run it once and then `bookengine run renumber_sources --apply`.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "docs" / "29_references.md"
ENTRY = re.compile(r"^- \[\*\*Source \[(\d+)\]:\*\*\]\{#source-(\d+)\}\s+(.*)$")


def main() -> int:
    check = "--check" in sys.argv
    text = REFS.read_text(encoding="utf-8")
    have = {int(m.group(1)) for m in re.finditer(r"\{#source-(\d+)\}", text)}
    new, problems, urls = [], [], {}
    for frag in sorted((ROOT / "research").glob("bibliography_*.md")):
        nn = int(re.search(r"bibliography_(\d+)", frag.name).group(1))
        lo, hi = 100 * nn + 1, 100 * nn + 99
        for line in frag.read_text(encoding="utf-8").splitlines():
            m = ENTRY.match(line)
            if not m:
                continue
            a, b, body = int(m.group(1)), int(m.group(2)), m.group(3)
            if a != b:
                problems.append(f"{frag.name}: source label {a} differs from anchor {b}")
            if not lo <= a <= hi:
                problems.append(f"{frag.name}: source {a} outside the reserved range {lo}-{hi}")
            for u in re.findall(r"\]\((https?://[^)]+)\)", body):
                if u in urls and urls[u] != a:
                    problems.append(f"{frag.name}: source {a} has the same address as source {urls[u]}")
                urls[u] = a
            if a in have:
                continue
            new.append((a, line))
            have.add(a)
    for p in problems:
        print("PROBLEM:", p)
    if check:
        print(f"{len(new)} new entries would be added; {len(problems)} problems")
        return 1 if problems else 0
    if new:
        marker = "<!-- Sources 17 and above"
        add = "\n".join(l for _, l in sorted(new)) + "\n"
        text = text.rstrip("\n") + "\n" + add if marker not in text else text.rstrip("\n") + "\n" + add
        REFS.write_text(text, encoding="utf-8")
    print(f"added {len(new)} entries; {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
