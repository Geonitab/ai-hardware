#!/usr/bin/env python3
"""Single definition of the table of contents of the book.

Run ``python3 scripts/toc_definition.py --write`` to regenerate the chapter
lists in ``docs/book_index.json``, ``mkdocs.yml`` (the ``nav`` block) and the
``book.chapters`` block in ``BOOK_REQUIREMENTS.md`` from this file. The three
files must agree (``tests/test_book_index.py``); editing the table of contents
here and regenerating keeps them in step.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PARTS = [
    {
        "id": "part_i", "roman": "I", "title": "The question", "file": "part_i_the_question.md",
        "chapters": [
            ("1", "01_introduction.md", "Introduction: the question and the thesis"),
            ("2", "02_foundations.md", "Foundations: what AI computes, and how to measure it"),
        ],
    },
    {
        "id": "part_ii", "roman": "II", "title": "Silicon: the architectures", "file": "part_ii_silicon.md",
        "chapters": [
            ("3", "03_from_cpu_to_accelerator.md", "From CPU to accelerator: how AI hardware came about"),
            ("4", "04_gpus.md", "GPUs: the general-purpose parallel engine"),
            ("5", "05_tpus_and_custom_asics.md", "TPUs and custom ASICs: systolic arrays at hyperscale"),
            ("6", "06_dataflow_wafer_scale_and_fpgas.md", "Dataflow, wafer-scale and reconfigurable chips"),
            ("7", "07_cpus_npus_and_the_edge.md", "CPUs, NPUs and the edge"),
            ("8", "08_beyond_digital_silicon.md", "Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum"),
        ],
    },
    {
        "id": "part_iii", "roman": "III", "title": "Memory, numbers and networks", "file": "part_iii_memory_numbers_networks.md",
        "chapters": [
            ("9", "09_memory.md", "Memory: bandwidth, capacity and the memory wall"),
            ("10", "10_numerical_formats.md", "Numerical formats, quantisation and sparsity"),
            ("11", "11_interconnect.md", "Interconnect: scale-up, scale-out and the fabric"),
            ("12", "12_systems_and_software.md", "Systems and software: servers, racks, compilers and lock-in"),
        ],
    },
    {
        "id": "part_iv", "roman": "IV", "title": "Tokens", "file": "part_iv_tokens.md",
        "chapters": [
            ("13", "13_training_hardware.md", "Training hardware: what building a model demands"),
            ("14", "14_inference_hardware.md", "Inference hardware: prefill, decode and serving"),
            ("15", "15_generations_of_tokens.md", "Generations of tokens: throughput, energy and cost per token"),
        ],
    },
    {
        "id": "part_v", "roman": "V", "title": "Infrastructure", "file": "part_v_infrastructure.md",
        "chapters": [
            ("16", "16_power_and_cooling.md", "Power and cooling: from air to liquid"),
            ("17", "17_establishing_a_data_centre.md", "Establishing a data centre: site, grid, permits and time"),
            ("18", "18_energy_supply.md", "Energy supply: grid, contracts, generation and flexibility"),
            ("19", "19_heat_reuse_and_efficiency.md", "Heat reuse and efficiency: PUE, ERE and district heating"),
            ("20", "20_supply_chain_and_geopolitics.md", "Supply chain and geopolitics: foundries, packaging, memory and controls"),
        ],
    },
    {
        "id": "part_vi", "roman": "VI", "title": "Decisions", "file": "part_vi_decisions.md",
        "chapters": [
            ("21", "21_economics.md", "Economics: total cost, utilisation and cost per token"),
            ("22", "22_law_regulation_and_reporting.md", "Law, regulation and reporting in Europe"),
            ("23", "23_operating_securing_and_retiring.md", "Operating, securing and retiring AI hardware"),
            ("24", "24_choosing_hardware.md", "Choosing hardware: from workload to architecture"),
            ("25", "25_practice_nordvik_and_hansa.md", "Practice: Nordvik Region and Hansa Mutual choose and build compute"),
        ],
    },
    {
        "id": "part_vii", "roman": "VII", "title": "Conclusions", "file": "part_vii_conclusions.md",
        "chapters": [
            ("26", "26_conclusions.md", "Conclusions: what follows for European organisations"),
        ],
    },
]

APPENDICES = [
    ("glossary", "27_glossary.md", "Glossary", "Glossary"),
    ("appendix_a", "28_appendix_a_code_examples.md", "Appendix A: Code examples", "Appendix A"),
    ("appendix_b", "appendix_templates_and_tools.md", "Appendix B: Templates and tools", "Appendix B"),
    ("references", "29_references.md", "References and Sources", "References"),
    ("about", "30_about_the_author.md", "About the author", "About the author"),
]

OVERVIEW_NAV = [
    ("Welcome", "index.md"),
    ("Book Structure", "book_structure.md"),
    ("Book Blueprint and Chapter Briefs", "BOOK_BLUEPRINT.md"),
    ("Documentation and Architecture Contribution Workflow", "documentation_workflow.md"),
]


def _yaml_key(title: str) -> str:
    return f'"{title}"' if ":" in title else title


def book_index() -> dict:
    parts = [
        {
            "id": p["id"],
            "title": p["title"],
            "chapters": [
                {"identifier": i, "file": f"docs/{f}", "title": t} for i, f, t in p["chapters"]
            ],
        }
        for p in PARTS
    ]
    appendices = [
        {"identifier": i, "file": f"docs/{f}", "title": t} for i, f, t, _ in APPENDICES
    ]
    total = sum(len(p["chapters"]) for p in PARTS) + len(APPENDICES)
    return {"total_units": total, "parts": parts, "appendices": appendices, "supplements": []}


def render_book_index() -> str:
    data = book_index()
    lines = ["{", f'  "total_units": {data["total_units"]},', '  "parts": [']
    for pi, part in enumerate(data["parts"]):
        lines.append("    {")
        lines.append(f'      "id": "{part["id"]}",')
        lines.append(f'      "title": {json.dumps(part["title"])},')
        lines.append('      "chapters": [')
        chs = [
            "        " + json.dumps(c, ensure_ascii=False) .replace('", "', '", "')
            for c in part["chapters"]
        ]
        lines.append(",\n".join(chs))
        lines.append("      ]")
        lines.append("    }" + ("," if pi < len(data["parts"]) - 1 else ""))
    lines.append("  ],")
    lines.append('  "appendices": [')
    lines.append(",\n".join("    " + json.dumps(a, ensure_ascii=False) for a in data["appendices"]))
    lines.append("  ],")
    lines.append('  "supplements": []')
    lines.append("}")
    return "\n".join(lines) + "\n"


def render_nav() -> str:
    out = ["nav:", "  - Overview:"]
    out += [f"      - {_yaml_key(t)}: {f}" for t, f in OVERVIEW_NAV]
    for p in PARTS:
        out.append("  - " + _yaml_key(f"Part {p['roman']} – {p['title']}") + ":")
        out.append(f"      - index: {p['file']}")
        out += [f"      - {_yaml_key(t)}: {f}" for _, f, t in p["chapters"]]
    out.append("  - Appendices:")
    out.append("      - Appendices and Reference Overview: part_appendices.md")
    for ident, f, t, label in APPENDICES:
        nav_title = t.replace("Appendix A: ", "Appendix A – ").replace("Appendix B: ", "Appendix B – ")
        out.append(f"      - {_yaml_key(nav_title)}: {f}")
    return "\n".join(out) + "\n"


def render_requirements_chapters() -> str:
    out = ["  chapters:"]
    for p in PARTS:
        for i, f, t in p["chapters"]:
            out += [
                f'    - filename: "{f}"',
                f'      title: "{t}"',
                f'      area: "{p["title"]}"',
                "      required: true",
                f'      label: "Chapter {i}"',
            ]
    for ident, f, t, label in APPENDICES:
        if f.startswith("appendix_"):
            continue  # Appendix B is unnumbered; the numbered-chapter tests skip it
        out += [
            f'    - filename: "{f}"',
            f'      title: "{t}"',
            '      area: "Appendices"',
            "      required: true",
            f'      label: "{label}"',
        ]
    return "\n".join(out) + "\n"


def write_all() -> None:
    (ROOT / "docs" / "book_index.json").write_text(render_book_index(), encoding="utf-8")

    mk = ROOT / "mkdocs.yml"
    text = mk.read_text(encoding="utf-8")
    text = re.sub(r"^nav:\n(?:(?:  .*)?\n)*?(?=^\S)", render_nav(), text, flags=re.M)
    mk.write_text(text, encoding="utf-8")

    req = ROOT / "BOOK_REQUIREMENTS.md"
    text = req.read_text(encoding="utf-8")
    text = re.sub(
        r"^  chapters:\n(?:    .*\n|      .*\n)*?(?=^  special_chapters:)",
        render_requirements_chapters(),
        text,
        flags=re.M,
    )
    req.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="regenerate the derived files")
    args = parser.parse_args()
    if args.write:
        write_all()
        print("Regenerated docs/book_index.json, mkdocs.yml nav and BOOK_REQUIREMENTS.md chapters.")
    else:
        print(render_book_index())


if __name__ == "__main__":
    main()
