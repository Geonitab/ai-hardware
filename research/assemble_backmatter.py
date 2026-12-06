#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 GEON IT AB
"""Integrator tool: build the glossary, Appendix A and Appendix B from the writers' fragments (re-runnable)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R, D = ROOT / "research", ROOT / "docs"


def num(p):
    return int(re.search(r"_(\d+)", p.name).group(1))


def glossary():
    seen, out = {}, []
    for f in sorted(R.glob("glossary_*.md"), key=num):
        for para in re.split(r"\n\s*\n", f.read_text(encoding="utf-8")):
            para = para.strip()
            m = re.match(r"\*\*(.+?)\*\*\s+[—-]\s+", para)
            if not m:
                continue
            key = re.sub(r"\s*\(.*?\)", "", m.group(1)).strip().lower()
            if key not in seen:
                seen[key] = para.replace("\n", " ")
    entries = [seen[k] for k in sorted(seen)]
    head = ("# Glossary {#glossary .unnumbered}\n\nThe terms the book uses, in alphabetical order. Each term is defined in the "
            "chapter named at the end of its entry and is used in the same sense everywhere. Where the book takes a term from "
            "an earlier volume of the series or from an instrument, the entry says so.\n\n## How to read an entry\n\nAn entry gives the term in bold, a definition of one or two sentences and the chapter that defines it. Abbreviations in brackets are aliases of the term.\n\n## Entries\n\n")
    (D / "27_glossary.md").write_text(head + "\n\n".join(entries) + "\n", encoding="utf-8")
    return len(entries)


def demote(text):
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,5} ", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def appendix_a():
    head = ("# Appendix A: Code examples {#appendix-a-code-examples .unnumbered}\n\nFuller versions of the artefacts introduced in the "
            "chapters: scripts, records and models that a reader can copy and adapt. Every example is illustrative unless it says "
            "otherwise; each section names the chapter that introduces it and the grade of its inputs.\n\n")
    parts = []
    for f in sorted(R.glob("appendix_a_*.md"), key=num):
        parts.append(demote(f.read_text(encoding="utf-8").strip()))
    (D / "28_appendix_a_code_examples.md").write_text(head + "\n\n".join(parts) + "\n", encoding="utf-8")
    return len(parts)


def appendix_b():
    rows = []
    for f in sorted(R.glob("tools_*.md"), key=num):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("|") and not re.match(r"^\|\s*(Name|-+)", line) and not set(line) <= set("|- "):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 4:
                    rows.append(cells[:4])
    rows.sort(key=lambda c: (int(re.match(r"\d+", c[2]).group(0)) if re.match(r"\d+", c[2]) else 99, c[0]))
    head = ("# Appendix B: Templates and tools {#appendix-b-templates-and-tools .unnumbered}\n\nA directory of the templates and tools the "
            "chapters provide. For each entry: its purpose, the chapter that introduces it and the artefact. Entries marked illustrative "
            "are examples to adapt, not standards.\n\n| Template or tool | Purpose | Chapter | Artefact |\n|---|---|---|---|\n")
    (D / "appendix_templates_and_tools.md").write_text(head + "\n".join("| " + " | ".join(c) + " |" for c in rows) + "\n", encoding="utf-8")
    return len(rows)


if __name__ == "__main__":
    print("glossary entries:", glossary(), "| appendix A sections:", appendix_a(), "| appendix B rows:", appendix_b())
