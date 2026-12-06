# Book Structure {#book-structure}

This page describes how the manuscript of *AI Hardware* is organised. The authoritative lists are `scripts/toc_definition.py` (which regenerates `docs/book_index.json`, the navigation in `mkdocs.yml` and the chapter list in `BOOK_REQUIREMENTS.md`) and `docs/BOOK_BLUEPRINT.md` (the brief of every chapter).

## Parts and chapters

The book has 26 chapters in seven parts, followed by the back matter.

| Part | Chapter | File |
|---|---|---|
| Part I: The question | 1. Introduction: the question and the thesis | `01_introduction.md` |
| Part I: The question | 2. Foundations: what AI computes, and how to measure it | `02_foundations.md` |
| Part II: Silicon: the architectures | 3. From CPU to accelerator: how AI hardware came about | `03_from_cpu_to_accelerator.md` |
| Part II: Silicon: the architectures | 4. GPUs: the general-purpose parallel engine | `04_gpus.md` |
| Part II: Silicon: the architectures | 5. TPUs and custom ASICs: systolic arrays at hyperscale | `05_tpus_and_custom_asics.md` |
| Part II: Silicon: the architectures | 6. Dataflow, wafer-scale and reconfigurable chips | `06_dataflow_wafer_scale_and_fpgas.md` |
| Part II: Silicon: the architectures | 7. CPUs, NPUs and the edge | `07_cpus_npus_and_the_edge.md` |
| Part II: Silicon: the architectures | 8. Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum | `08_beyond_digital_silicon.md` |
| Part III: Memory, numbers and networks | 9. Memory: bandwidth, capacity and the memory wall | `09_memory.md` |
| Part III: Memory, numbers and networks | 10. Numerical formats, quantisation and sparsity | `10_numerical_formats.md` |
| Part III: Memory, numbers and networks | 11. Interconnect: scale-up, scale-out and the fabric | `11_interconnect.md` |
| Part III: Memory, numbers and networks | 12. Systems and software: servers, racks, compilers and lock-in | `12_systems_and_software.md` |
| Part IV: Tokens | 13. Training hardware: what building a model demands | `13_training_hardware.md` |
| Part IV: Tokens | 14. Inference hardware: prefill, decode and serving | `14_inference_hardware.md` |
| Part IV: Tokens | 15. Generations of tokens: throughput, energy and cost per token | `15_generations_of_tokens.md` |
| Part V: Infrastructure | 16. Power and cooling: from air to liquid | `16_power_and_cooling.md` |
| Part V: Infrastructure | 17. Establishing a data centre: site, grid, permits and time | `17_establishing_a_data_centre.md` |
| Part V: Infrastructure | 18. Energy supply: grid, contracts, generation and flexibility | `18_energy_supply.md` |
| Part V: Infrastructure | 19. Heat reuse and efficiency: PUE, ERE and district heating | `19_heat_reuse_and_efficiency.md` |
| Part V: Infrastructure | 20. Supply chain and geopolitics: foundries, packaging, memory and controls | `20_supply_chain_and_geopolitics.md` |
| Part VI: Decisions | 21. Economics: total cost, utilisation and cost per token | `21_economics.md` |
| Part VI: Decisions | 22. Law, regulation and reporting in Europe | `22_law_regulation_and_reporting.md` |
| Part VI: Decisions | 23. Operating, securing and retiring AI hardware | `23_operating_securing_and_retiring.md` |
| Part VI: Decisions | 24. Choosing hardware: from workload to architecture | `24_choosing_hardware.md` |
| Part VI: Decisions | 25. Practice: Nordvik Region and Hansa Mutual choose and build compute | `25_practice_nordvik_and_hansa.md` |
| Part VII: Conclusions | 26. Conclusions: what follows for European organisations | `26_conclusions.md` |

## Back matter

| Item | File |
|---|---|
| Glossary | `27_glossary.md` |
| Appendix A: Code examples | `28_appendix_a_code_examples.md` |
| Appendix B: Templates and tools | `appendix_templates_and_tools.md` |
| References and Sources | `29_references.md` |
| About the author | `30_about_the_author.md` |

## Adding a chapter

1. Add the chapter to `PARTS` in `scripts/toc_definition.py` and, if it is a new part, a part page `docs/part_*.md`.
2. Run `python3 scripts/toc_definition.py --write`.
3. Number the back-matter files after the last chapter (rename them and update `references_file` in `book.yaml`, the file names in `scripts/toc_definition.py` and the links in the chapters).
4. Add the chapter to `docs/BOOK_BLUEPRINT.md` and write it from `templates/chapter_template.md`.
5. Run `bookengine test -q`.
