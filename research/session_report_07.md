# Session report, Chapter 7 (CPUs, NPUs and the edge)

Date: 2026-12-04. Branch `chapters/06-dataflow-wafer-scale-fpgas` (shared with Chapter 6).

## What was written
- `docs/07_cpus_npus_and_the_edge.md`: about 6,490 words of prose by a plain count, seven propositions, Tables 7.1 to 7.4, one YAML artefact (placement record HWD-NR-0701, illustrative), worked arithmetic (on-device decode ceiling, host CPU memory-bandwidth ceiling, fibre latency).
- Diagram `docs/images/diagram_07_edge_or_datacentre.mmd` and `.png`.
- Fragments: `claims_07.md`, `bibliography_07.md` (sources 701 to 799 used; 71 or 72 cited), `glossary_07.md`, `appendix_a_07.md`, `tools_07.md`, `open_issues_07.md`.

## Rounds
Five rounds of critic and fact-check, a revision after each, and one editor pass (`critic_07_round1..5.md`, `factcheck_07_round1..5.md`, `revision_07_round1..4.md`, `editor_07.md`). Round 5: fact-check zero mismatches (four unverifiable items, hedged in the text); critic one substantive objection (S1: the H200 "rdi" row graded E1 on an inferred independence). It was fixed by marking the grade provisional; that edit and the dropped "not commercially available" wording have had no further fact-check (recorded in `open_issues_07.md`). A sixth round was not run. The stop rule is therefore met except for that last edit.

## Checks (throwaway copy; `docs/29_references.md` restored)
Same as Chapter 6: 0 citation problems, numbering and readability pass, YAML parses, `bookengine test -q` 262 passed and 3 failed outside this chapter.

## Findings the integrators and other chapters must know
- **Cross-chapter source:** Chapter 7 cites source 685 (the MLCommons v6.1 results post of 16 September 2026), which sits in Chapter 6's range. Keep it.
- **Chapter 15:** do not place the Guégain and Coignion figure (phone battery against server counters) beside Google's 0.24 Wh per prompt; boundaries differ.
- **Chapter 20:** Mobileye buys all EyeQ chips from a single supplier, STMicroelectronics (source in ledger 7C).
- **Chapter 22:** Machinery Regulation (EU) 2023/1230 applies from 14 January 2027 (the brief said 20 January; the text says 14); the Digital Omnibus on AI is adopted law, Regulation (EU) 2026/1744 of 8 July 2026, published 24 July 2026, in force 27 July 2026: high-risk obligations apply from 2 December 2027 (Annex III) and 2 August 2028 (Annex I); machinery moved to Annex I Section B; CRA reporting from 11 September 2026 and application from 11 December 2027; Article 2(2) of the AI Act as consolidated on 2026-07-27 reads differently from the as-adopted text; no CRA harmonised standard gives a presumption of conformity as of the check, and EN 18031 is cited only with restrictions (Implementing Decision 2025/138).
- **MLPerf v6.1:** the closed Llama 3.1 8B rows include H200, B300 and AMD Instinct systems; the CPU node is 15 and 25 per cent of one H200 row (Server, Offline) and 5.6 and 9.0 per cent of one B300 row. No MLPerf row has power data. The grade rule: audited does not mean a row was audited; the plan's E1 needs an independent submitter, shown only provisionally for the H200 row.
- **Chapter 2** was a stub; the grade definitions come from the plan and blueprint.

## Unverified or open
See `open_issues_07.md`. Main items: no independent CPU LLM decode measurement; no named forecast of the edge share of inference; Gartner and IDC pages blocked; MDR Annex XI and class rules for imaging not read in full; no Swedish edge case with a primary source; Orin and Hailo availability years not established; Corneo medians not opened; v6.0 Intel values not checked.

## Glossary words
TOPS, NPU, NVLink-C2C, operations per byte (decode), edge (as defined in the chapter), placement record (see `glossary_07.md`).
