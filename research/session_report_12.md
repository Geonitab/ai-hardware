# Session report: Chapters 12 and 13 and the Part IV introduction

Date: 2026-12-04. Branch `chapters/12-systems-and-software` (from `claude/affectionate-cannon-2lx2zq`). Nothing was merged, no pull request was opened, and `docs/29_references.md` is unmodified in the committed tree.

## What was written

| File | State | Prose words (whitespace split; headings, caption and answer box included; tables, code, citations and Sources excluded) |
|---|---|---|
| `docs/12_systems_and_software.md` | finished | 6,976 |
| `docs/13_training_hardware.md` | finished | 6,977 |
| `docs/part_iv_tokens.md` | finished (358 words including the chapter list) | n/a |
| `docs/images/diagram_12_systems_software.mmd` and `.png` | finished (7 boxes) | n/a |
| `docs/images/diagram_13_training_demands.mmd` and `.png` | finished (12 boxes; Expert drawn on both fabrics) | n/a |

Counts depend on the counting rule; the critics' counts of the same text were 6,775 to 7,042 depending on whether headings and citation text were included. Both chapters are at the ceiling of 7,000 under every rule the critics used except the loosest.

## Rounds

Both chapters completed three full rounds of critic, fact-check, it-architect (Chapter 12 in rounds 1 and 2; Chapter 13 in rounds 1 and 2), editor and revision. Round-3 closing critics left two (Chapter 13) and three (Chapter 12) substantive objections, each a one-clause fix; those fixes were applied and checked against the text by me for Chapter 12 and by the final writer for Chapter 13. No fourth full round was run. The critics' stated condition for closing was the fixing of those items. Logs: `critic_*`, `factcheck_*`, `itarch_*`, `revision_*`, `editor_*` files in `research/`.

## Checks run (throwaway copy with all bibliography fragments merged; real tree restored)

- `bookengine test -q`: 262 passed, 3 failed, 9 skipped. The failures are the clarity tests on the placeholder chapters and an engine LaTeX fixture (`test_latex_has_captions_lists_and_index`); none concerns Chapters 12 or 13.
- `audit_references`: 0 malformed citations, 0 missing anchors.
- `format_citations --check`: 0 problems. `check_doc_numbering`: passed. `validate_diagram_readability`: all four diagrams readable at 800 px.
- `check_mermaid_diagrams`: the committed PNGs of diagrams 01 and 02 differ from a local render (rendering environment; not mine). Diagrams 12 and 13 match.
- All YAML parses (Chapter 12 manifest 44 lines; Chapter 13 record 43 lines); the Chapter 13 Python block and Appendix A.13 scripts run.
- AI Act Articles 51, 52, 53 and 111 and Annex XI verified against the consolidated text of 2026-07-27 through `fetch_eu_law`; Directive 2014/24/EU Articles 18, 42, 43, 67, 68, the Data Act Articles 25 and 29 and DORA Article 28 likewise.
- The engine was installed from the head of Geonitab/book-engine (commit 259220f), not the commit pinned in `requirements.txt` (4d88d4b), because the pinned clone was not reachable. Results may differ marginally from the pinned engine.

## Unverified items and open issues

Full lists: `research/open_issues_12.md` and `research/open_issues_13.md`. The main ones:

- MLCommons results pages could not be opened for Chapter 12 (HTTP 403); the AMD MLPerf ratios there are AMD's statements (E4) and carry no conclusion. For Chapter 13 the MLPerf Training tables were read from the dashboard's embedded data and recomputed (E1).
- The only evidence on NVLink-aware orchestration is NVIDIA's own documentation (E4). No measured utilisation gain from any scheduler was found.
- No Swedish agency text on sovereign compute or open source, no EuroHPC tender text requiring open standards, and no LOU 2016:1145 text were found; the chapter says so.
- No energy figure for Llama 3.1 405B exists at any generation; MLPerf Power rows are almost absent. The Epoch and IEA training-versus-inference splits could not be opened.
- Absence claims ("no delegated act under Article 51(3) found", "no Article 52(6) list found") could not be tested against the Commission's registers.
- Whether PyTorch/XLA was actually archived on 15 November 2026 was not confirmed.
- The Commission has not said how the 6PD shortcut applies to a mixture of experts; the chapter shows both readings for DeepSeek-V3 (3.29 × 10^24 on activated, 5.96 × 10^25 on total parameters).

## Facts that conflict with, or qualify, the chapter briefs

- **AI Gigafactories:** the brief's "100,000 advanced AI processors" appears in neither Regulation (EU) 2026/150 nor the call page; the only test is "three to four times" the most advanced processors in the most powerful AI Factories, unquantified. No gigafactory is selected or operating.
- **"Vera Rubin NVL144":** NVIDIA's 2026 documents use NVL72 only; the chapter does not write NVL144 as a product.
- **Regulation (EU) 2026/1744 (Digital Omnibus on AI):** amends none of Articles 51 to 55 or Annexes XI to XIII; the 10^25 FLOP presumption stands.
- **MLPerf Training:** Llama 3.1 405B was retired in v6.1 (2026-11-16); the last 405B results are v6.0. AMD has no 405B entry.
- **"Training is a small share of lifetime compute":** holds only as a share of fleet energy for Google and Meta fleets measured before 2022 (denominators differ); it does not hold for one frontier developer in 2024 (Epoch estimate, E5). Chapter 13 reports the dependence on definition, unit and year.
- **Directive 2014/24/EU Article 42** supports functional or standards-based specifications with "or equivalent"; it does not require open standards. Paragraph 5 (equivalence in the tender) applies to references to standards, paragraph 6 to functional requirements.
- The Cloud and AI Development Act is a proposal (Parliament tracker, 2026-11-20); the Cloud Sovereignty Framework dates from October 2025.

## For the integrators

1. **Bibliography:** `research/bibliography_12.md` (sources 1201 to 1291, gaps at 1205, 1215, 1216, 1219, 1221, 1234, 1243, 1287, 1288) and `research/bibliography_13.md` (1301 to 1393, gaps where uncited entries were removed). `integrate_refs.py` reports two duplicate addresses: 1359 equals 1203 and 1375 equals 1283. `renumber_sources` will merge them. Chapter 13 also cites sources 3, 15 and 16 of the series.
2. **Appendix A:** sections A.13.1 to A.13.6 exist only in `research/appendix_a_13.md`; the Chapter 12 manifest long version is in `research/appendix_a_12.md`. Copy them into `docs/28_appendix_a_code_examples.md`.
3. **Chapter 1:** `docs/01_introduction.md` is still a stub. Chapter 12 quotes the T1 and T5 falsifiers from the plan (T5 as a conjunction of supply, controls and software lock-in; the chapter tests only the software part). Chapter 1 must keep those wordings, or the quotations must be changed.
4. **Chapter 2:** Chapter 13 points to Chapter 2 for the definition of model FLOPs utilisation, and defines E1 locally for vendor-run MLPerf and operator-submitted TOP500 results (published method and audit or listing by the body, run by the submitter). Reconcile with Chapter 2's definition of E1.
5. **Chapter 16 and 17:** Chapter 12 leaves T3 untested and defers to Chapters 16 and 17; Chapter 13 states T3 has no evidence either way. Chapter 13 has a pointer to Chapter 16 for Epoch megawatt rows.
6. **Wording:** Proposition 4 of Chapter 12 uses "at or below the framework tier"; Chapter 12 uses "software tier" for the stack and reserves L1 to L5 for the book's layers.
7. **Identifiers:** HWD-NR-1201 and TKL-NR-1201 (Chapter 12) and HWD-NR-1301 (Chapter 13) are used as illustrative identifiers in the plan's pattern. No AIDR number is used. `docs/EXAMPLE_ORGANISATIONS.md` was not extended; every Nordvik and Hansa fact comes from its existing profile.
8. **Diagrams:** the committed PNGs of diagrams 01 and 02 differ from a local render; the cause is the rendering environment. Diagrams 12 and 13 were rendered with Chromium `--no-sandbox`.
9. The chapter's Sources lists are numbered 1 to 83 (Chapter 12) and 1 to 79 (Chapter 13) locally; the manuscript's source numbers are those of the bibliography fragments.

## Glossary words (fragments in `research/glossary_12.md` and `research/glossary_13.md`)

Chapter 12: rack-scale system, scalable unit (SU), cloud scale-up domain, reference architecture, software tier, API coverage, portability, efficiency parity, performance portability, dependence, lock-in, Dynamic Resource Allocation (DRA), gang scheduling, topology-aware scheduling, translation tool, portability test, exit rehearsal, proof of equivalence (public procurement), switching (Data Act).

Chapter 13: training compute (6ND), model state, data parallelism, tensor parallelism, pipeline parallelism, pipeline bubble, expert parallelism, sequence parallelism, activation recomputation, checkpoint (training), effective training time, silent data corruption, trained token, time to train (MLPerf), closed division, available category, cumulative training compute, hardware-based estimate, architecture-based estimate, presumption threshold (Article 51(2)), modification threshold, High-Performance Linpack (HPL), AI Factory, AI Gigafactory, Large Scale and Fast Lane access, final run and training-related compute, E1 for MLPerf and TOP500.

## Artefacts and tools (`research/tools_12.md`, `research/tools_13.md`)

Portability test manifest (rented and owned variants); training run sizing; checkpoint overhead model; training energy bracket; compute plan and notification check; Epoch model count; Model Documentation Form readiness.

## Process notes

- A parallel-session commit hook committed intermediate states of working files during the session; the branch history therefore contains snapshots between the final versions. The final state is the tip of the branch.
- Sub-agents (researchers, writers, critics, editors, it-architects, graphic-designers) never edited a file outside their brief; fact-check and critic agents wrote only their reports.
- Quotes taken through page-extraction tools were re-compared against raw text in the fact-check rounds; remaining extraction-only quotes are flagged in the ledgers.
