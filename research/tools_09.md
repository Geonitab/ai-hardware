| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Practical guide: size memory for a serving deployment | Compute KV-cache bytes per token, sequences per node and a step-time floor before a hardware choice, and record which limit binds | 9 | `docs/09_memory.md` (YAML, under 60 lines); long version in `research/appendix_a_09.md` |
| Memory budget model (YAML) | Hold the model, workload, node and assumption inputs and the derived sizes under version control; identifier HWD-NR-0901 in the illustration | 9 | `research/appendix_a_09.md` (`memory_budget.yaml`) |
| Memory budget script (Python) | Recompute the sizing table for several models and contexts from the YAML; needs PyYAML | 9 | `research/appendix_a_09.md` (`memory_budget.py`) |
| Tender wording for memory | Ask each bidder for memory per accelerator, the context and batch of its tokens-per-second figure, and the evidence grade | 9 | Nordvik illustration in `docs/09_memory.md` (TKL-NR-0901) |
