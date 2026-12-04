# Session report: Chapters 4 and 5 (branch `chapters/04-gpus`)

Date: 2026-12-04. Owner: this session (Chapter 4 *GPUs*, Chapter 5 *TPUs and custom ASICs*).

## What was written

| File | Content |
|---|---|
| `docs/04_gpus.md` | Finished Chapter 4 (seven propositions, per-generation tables with grades and as-of dates, two-precision roofline table, counter-position, Europe, Nordvik and Hansa, Summary). |
| `docs/05_tpus_and_custom_asics.md` | Finished Chapter 5 (eight propositions with falsifiers in Table 5.9, TPU, AWS, Maia, MTIA and Chinese-design tables, announced-not-available table, like-for-like worked example, displacement counter-position, Europe, Nordvik and Hansa, Summary). |
| `docs/images/diagram_04_gpu_generations_and_constraint.{mmd,png}`, `diagram_05_custom_silicon_decision.{mmd,png}` | Diagrams, rendered with `mmdc` (`-c docs/mermaid-geon-theme.json`; `-t` does not accept the theme file with the installed version). |
| `research/claims_04.md`, `claims_05.md` | Ledgers (merged from `research/parts/`, corrections appended as later rows). |
| `research/bibliography_04.md` (401-499), `bibliography_05.md` (501-599) | Fragments. `integrate_refs.py --check`: 0 problems. |
| `research/glossary_04.md`, `glossary_05.md`, `tools_04.md`, `tools_05.md`, `appendix_a_04.md`, `appendix_a_05.md` | Fragments of plan section 4. |
| `research/open_issues_04.md`, `open_issues_05.md` | Unverified items and gaps. |
| `research/trace_04.md`, `trace_05.md` | Each proposition, table row and derived number mapped to ledger IDs. |
| Review record | `critic_04_r1..r4`, `critic_05_r1..r3` with `*_response.md`, `factcheck_04_r1..r2`, `factcheck_05_r1..r3`, `itarch_04.md`, `editor_04.md`, `editor_05.md`. |

## Word counts (prose)

Writers' scripts (exclude tables, code, citations, Sources): Chapter 4 about 6,970; Chapter 5 about 6,900. A cruder count that keeps headings, the answer box, captions and Summary gives about 7,070 and 6,940. Both are at the 7,000 ceiling. The engine's own count may differ by about 100 words; any addition must be paid for by a cut.

## Rounds

Research round (8 researchers, 330 claim rows); then Chapter 4: draft, critic r1-r4, fact-check r1-r2, it-architect validation, editor; Chapter 5: draft, critic r1-r3, fact-check r1-r3, editor. Chapter 4 critic r4 verdict: closable. Chapter 5 critic r3 found three substantive objections, all fixed in the final revision; a final verification pass on the last text (critic r4, with its own recomputation of prices, premiums and conversions) found two wording-sized substantive objections and seven minor ones; all were fixed in a last edit (`critic_05_r4_response.md`) that has not itself been re-reviewed. The stop rule is met for Chapter 4; for Chapter 5 only the final wording edit is unreviewed.

## What could not be done in this session

- `bookengine` could not be installed (the engine repository was not reachable from the container). Not run: `bookengine test`, `audit_references`, `format_citations`, `check_doc_numbering`, `validate_diagram_readability`, `check_mermaid_diagrams`, `fetch_eu_law`. Diagram limits were checked by hand. Citation labels were derived by the writers' own rule: run `format_citations --fix` and expect label differences for organisations. The multi-citation form `([N, A, Y](...), [M, B, Z](...))` may need splitting.
- The audited MLPerf results tables were not read for Chapter 4 (JavaScript dashboard). Chapter 5 read the MLCommons summary files for Inference v5.0 to v6.1 only.
- AMD pages were unreachable for most of the session and reachable at the end; Chapter 4's AMD cells were re-read from AMD's own pages in the last pass.
- Not re-read in full: Broadcom and NVIDIA earnings press releases (read through a relaying tool); Qualcomm pages; Chapter 4 table 8 ranks 51-100 (stated as a separate count).
- DORA article citations in Chapter 5 were read from the Publications Office text but `fetch_eu_law` has not been run.

## For the integrators

1. **Bibliography.** Fragments are consistent, but numbering has gaps. Cited sources: every cited number is listed and none is listed uncited in either chapter. **Keep 452** (GTC press release, cited three times in Chapter 4) and the sources Chapter 5 cites from Chapter 4's range (401, 407, 412, 413, 415, 419, 421, 423, 450, 451, 459, 462, 465, 470). Entries uncited by any chapter should be dropped at `renumber_sources --apply` (see `source_aliases.md` and the open-issues files). `source_aliases.md` lists duplicate numbers (use the canonical one). Source 15 (*AI Export Control*) is cited from both chapters.
2. **Chapter 2 and Appendix A are stubs.** Chapter 4 points to Chapter 2 for the roofline, MFU and the E1 definition, and to Appendix A for the long script. Chapter 2 should own MFU (and the MFU against HFU distinction), the roofline, and the E1 to E5 definitions. Chapter 10 owns sparsity, Chapter 11 the scale-up fabric.
3. **MLCommons announcements** are graded "E3 by analogy" in Chapter 4; adjust if Chapter 2 defines grades differently.
4. **Cross-chapter figure to reconcile:** B200 memory is 180 GB (DGX B200 page) in Table 5.7 and 192 GB (Blackwell column of the Blackwell Ultra blog) in Chapter 4's balance paragraph; each chapter says which page it uses.
5. **Facts other chapters should know:**
   - Rack power is documented by NVIDIA only for GB200 NVL72 (about 120 kW); AMD publishes no Helios rack power; the Rubin rack figure is not published (Chapters 16 and 17).
   - Rubin figures differ between NVIDIA pages (19.2 against 22 TB/s HBM bandwidth per GPU); 50 PFLOPS NVFP4 is a sparse figure.
   - JUPITER Booster (GH200) is the only European exascale system on the November 2026 TOP500; AI Gigafactories are not yet selected (expected early 2027).
   - US export-control status: the AI Diffusion Rule was formally removed on 19 November 2026 (91 FR 74970); "licence-free for the EU" is unverified and not claimed (Chapter 20 and *AI Export Control*).
   - On-demand Trainium2 and Trainium3 are not listed in AWS Stockholm, Ireland or Frankfurt price files, and Capacity Blocks for Trn2 and Trn3 are not listed in Europe, as of the price list version 20261203190139 (Chapters 14, 15 and 21).
   - No audited MLPerf result exists for Trainium, Inferentia, Maia or MTIA in Inference v5.0 to v6.1; one Google TPU entry (four Trillium chips, SDXL) in v5.0; Ironwood first appears in Training v6.1 (Chapter 15).
6. **Conflicts with other chapters' briefs:** none found. Chapter 5 cites Broadcom's Q3 FY2026 10-Q; the 10-Q passages were read in full from sec.gov in the last rounds.
7. **Dated forward statements to re-check at the next as-of date:** TPU 8t and 8i general availability, Qualcomm AI200, Huawei Ascend 950DT (Q4 2026), SiPearl Rhea1 availability, Broadcom Q4 results, AMD OEM Helios systems, Rubin independent confirmation.

## Unverified items and open issues

See `research/open_issues_04.md` and `open_issues_05.md` (every gap with its cause). The main ones: MLPerf tables (Chapter 4); independent first-delivery record of GB200 NVL72 and Rubin; Google's dense or sparse basis for Ironwood peaks; Huawei 950DT label rests on the book's reading of two keynotes; Chapter 5 propositions 1, 6 and 8 cannot fail on the present record (the falsifier column names the record that would test each); other Cloud AI 100 deployments and European accelerator programmes (Graphcore, Kalray, Semidynamics, Chips JU) not examined.

## Glossary words

SIMT, warp, streaming multiprocessor, tensor core, ridge point, arithmetic intensity at the ridge, MFU and HFU, systolic array, XPU, custom silicon, design partner, NRE, capacity block, displacement (as defined in Chapter 5). Full definitions in `glossary_04.md` and `glossary_05.md`.

## Artefacts

Chapter 4: YAML `HWD-NR-0401` (21 lines) and a 26-line Python script reproducing Table 6, both parsed and run. Chapter 5: a 24-line YAML and a script (Appendix A.5.1) reproducing Table 5.7. All identifiers are illustrative and inside the book's reserved ranges.
