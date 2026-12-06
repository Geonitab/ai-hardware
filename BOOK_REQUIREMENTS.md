---
release:
  version: "2026.12"
  codename: "AI Hardware"
  release_date: "2026-12-04"
  feature_tags:
    - "ai_hardware"
toolchain:
  python: "3.12.3"
  pandoc: "3.1.9"
  node: "20.11.1"
  mermaid_cli: "10.9.1"
  mkdocs: "1.5.3"
python_dependencies:
  PyYAML: "6.0.3"
  packaging: "25.0"
  python-pptx: "1.0.2"
  translators: "6.0.1"
  pytest: "8.4.2"
  pytest-cov: "4.1.0"
  pytest-html: "4.1.1"
node_dependencies:
  "@mermaid-js/mermaid-cli": "10.9.1"
book:
  title: "AI Hardware"
  subtitle: "Architectures, infrastructure and the economics of tokens"
  series: "The Transformed Architecture, Book 17"
  companion_title: "Architecture as Code"
  sibling_title: "AI Solver"  # the volume immediately before this one
  language: "english"
  total_chapters: 30  # 26 numbered chapters (1 to 26) plus 4 numbered back-matter files, 27 to 30: glossary, Appendix A, references and about the author
  chapters:
    - filename: "01_introduction.md"
      title: "Introduction: the question and the thesis"
      area: "The question"
      required: true
      label: "Chapter 1"
    - filename: "02_foundations.md"
      title: "Foundations: what AI computes, and how to measure it"
      area: "The question"
      required: true
      label: "Chapter 2"
    - filename: "03_from_cpu_to_accelerator.md"
      title: "From CPU to accelerator: how AI hardware came about"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 3"
    - filename: "04_gpus.md"
      title: "GPUs: the general-purpose parallel engine"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 4"
    - filename: "05_tpus_and_custom_asics.md"
      title: "TPUs and custom ASICs: systolic arrays at hyperscale"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 5"
    - filename: "06_dataflow_wafer_scale_and_fpgas.md"
      title: "Dataflow, wafer-scale and reconfigurable chips"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 6"
    - filename: "07_cpus_npus_and_the_edge.md"
      title: "CPUs, NPUs and the edge"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 7"
    - filename: "08_beyond_digital_silicon.md"
      title: "Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum"
      area: "Silicon: the architectures"
      required: true
      label: "Chapter 8"
    - filename: "09_memory.md"
      title: "Memory: bandwidth, capacity and the memory wall"
      area: "Memory, numbers and networks"
      required: true
      label: "Chapter 9"
    - filename: "10_numerical_formats.md"
      title: "Numerical formats, quantisation and sparsity"
      area: "Memory, numbers and networks"
      required: true
      label: "Chapter 10"
    - filename: "11_interconnect.md"
      title: "Interconnect: scale-up, scale-out and the fabric"
      area: "Memory, numbers and networks"
      required: true
      label: "Chapter 11"
    - filename: "12_systems_and_software.md"
      title: "Systems and software: servers, racks, compilers and lock-in"
      area: "Memory, numbers and networks"
      required: true
      label: "Chapter 12"
    - filename: "13_training_hardware.md"
      title: "Training hardware: what building a model demands"
      area: "Tokens"
      required: true
      label: "Chapter 13"
    - filename: "14_inference_hardware.md"
      title: "Inference hardware: prefill, decode and serving"
      area: "Tokens"
      required: true
      label: "Chapter 14"
    - filename: "15_generations_of_tokens.md"
      title: "Generations of tokens: throughput, energy and cost per token"
      area: "Tokens"
      required: true
      label: "Chapter 15"
    - filename: "16_power_and_cooling.md"
      title: "Power and cooling: from air to liquid"
      area: "Infrastructure"
      required: true
      label: "Chapter 16"
    - filename: "17_establishing_a_data_centre.md"
      title: "Establishing a data centre: site, grid, permits and time"
      area: "Infrastructure"
      required: true
      label: "Chapter 17"
    - filename: "18_energy_supply.md"
      title: "Energy supply: grid, contracts, generation and flexibility"
      area: "Infrastructure"
      required: true
      label: "Chapter 18"
    - filename: "19_heat_reuse_and_efficiency.md"
      title: "Heat reuse and efficiency: PUE, ERE and district heating"
      area: "Infrastructure"
      required: true
      label: "Chapter 19"
    - filename: "20_supply_chain_and_geopolitics.md"
      title: "Supply chain and geopolitics: foundries, packaging, memory and controls"
      area: "Infrastructure"
      required: true
      label: "Chapter 20"
    - filename: "21_economics.md"
      title: "Economics: total cost, utilisation and cost per token"
      area: "Decisions"
      required: true
      label: "Chapter 21"
    - filename: "22_law_regulation_and_reporting.md"
      title: "Law, regulation and reporting in Europe"
      area: "Decisions"
      required: true
      label: "Chapter 22"
    - filename: "23_operating_securing_and_retiring.md"
      title: "Operating, securing and retiring AI hardware"
      area: "Decisions"
      required: true
      label: "Chapter 23"
    - filename: "24_choosing_hardware.md"
      title: "Choosing hardware: from workload to architecture"
      area: "Decisions"
      required: true
      label: "Chapter 24"
    - filename: "25_practice_nordvik_and_hansa.md"
      title: "Practice: Nordvik Region and Hansa Mutual choose and build compute"
      area: "Decisions"
      required: true
      label: "Chapter 25"
    - filename: "26_conclusions.md"
      title: "Conclusions: what follows for European organisations"
      area: "Conclusions"
      required: true
      label: "Chapter 26"
    - filename: "27_glossary.md"
      title: "Glossary"
      area: "Appendices"
      required: true
      label: "Glossary"
    - filename: "28_appendix_a_code_examples.md"
      title: "Appendix A: Code examples"
      area: "Appendices"
      required: true
      label: "Appendix A"
    - filename: "29_references.md"
      title: "References and Sources"
      area: "Appendices"
      required: true
      label: "References"
    - filename: "30_about_the_author.md"
      title: "About the author"
      area: "Appendices"
      required: true
      label: "About the author"
  special_chapters:
    glossary:
      filename: "27_glossary.md"
      requires_diagram: false
      requires_sources: false
    authors:
      filename: "30_about_the_author.md"
      requires_diagram: false
      requires_sources: false
    conclusion:
      filename: "26_conclusions.md"
      requires_diagram: false
      requires_sources: true
    appendix_code_examples:
      filename: "28_appendix_a_code_examples.md"
      requires_diagram: false
      requires_sources: false
    references:
      filename: "29_references.md"
      requires_diagram: false
      requires_sources: false
    templates_and_tools:
      filename: "appendix_templates_and_tools.md"
      requires_diagram: false
      requires_sources: false
  supplemental_chapters:
    - filename: "00_front_cover.md"
      title: "Front Cover"
structure:
  required_sections:
    - name: "title"
      pattern: "^# .+"
      description: "H1 heading"
    - name: "diagram_reference"
      pattern: "!\\[.*\\]\\(images/diagram_.*\\.png\\)"
      description: "Mermaid diagram reference"
    - name: "sources"
      pattern: "(?i)(?:sources?|references?):"
      description: "Sources/references section"
  minimum_content_length: 500
  minimum_word_count: 2000
  maximum_title_length: 90
quality:
  clarity:
    min_paragraphs: 3
    max_sentence_length: 150
    required_subsections: 2
  consistency:
    header_hierarchy: ["h1", "h2", "h3", "h4"]
    consistent_terminology: true
  technical_accuracy:
    validate_code_blocks: true
    validate_diagram_references: true
    check_external_links: false
    validate_yaml_examples: true
filesystem:
  docs_directory: "docs"
  images_directory: "docs/images"
  mermaid_extension: ".mmd"
  markdown_extension: ".md"
testing:
  fail_on_missing_chapters: true
  fail_on_formatting_errors: true
  fail_on_clarity_issues: false
  fail_on_technical_errors: false
  fail_on_consistency_issues: false
  generate_reports: true
  report_format: "markdown"
  report_location: "test-reports/"
---
# Book Requirements and Version Locks

This file is the canonical declaration of toolchain versions and manuscript structure for this book, Book 17 of The Transformed Architecture. The YAML front matter above is machine-readable and consumed by `scripts/verify_environment.py`, the pytest suites in `tests/`, and the presentation and whitepaper generators. Keep it in sync with `requirements.txt`, `package.json`, `package-lock.json`, `docs/book_index.json`, and `mkdocs.yml`.

## Toolchain

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.12.3 | Content generation, validation scripts, and tests |
| Pandoc | 3.1.9 | Markdown to PDF, EPUB, and DOCX conversion |
| XeLaTeX (TeXLive) | current distribution | PDF rendering engine behind the Eisvogel template |
| Node.js | 20.11.1 | Mermaid CLI and helper scripts |
| Mermaid CLI | 10.9.1 | Diagram rendering from `docs/images/*.mmd` |
| MkDocs | 1.5.3 | Documentation site generation |

## Installation

```bash
python3 -m pip install -r requirements.txt
npm ci
sudo apt-get install -y pandoc texlive-xetex texlive-fonts-recommended texlive-plain-generic librsvg2-bin
make verify-env
```

## Manuscript structure

The manuscript consists of the numbered narrative chapters listed under `book.chapters` in the front matter, organised in the parts of `scripts/toc_definition.py`, followed by the back matter: the Glossary, Appendix A (code examples), Appendix B (templates and tools), the References and About the Author. Every chapter listed under `book.chapters` is required.

## Release metadata

The `release` block records the current release version, codename, and feature tags. The whitepaper and presentation generators embed these values in their outputs, so update the block as part of every release.
