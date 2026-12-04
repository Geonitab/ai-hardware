# Session report, Chapter 6 (Dataflow, wafer-scale and reconfigurable chips)

Date: 2026-12-04. Branch `chapters/06-dataflow-wafer-scale-fpgas`. Owner session also wrote Chapter 7 (see `session_report_07.md`).

## What was written
- `docs/06_dataflow_wafer_scale_and_fpgas.md`: about 6,500 words of prose by a plain count (tables and code excluded), six propositions, Tables 6.1 to 6.4 (capacity arithmetic, Artificial Analysis snapshot, dated record, Europe), one YAML artefact (hardware demand profile HWD-NR-0602 with a screening section, illustrative), worked capacity and KV-cache arithmetic.
- Diagram `docs/images/diagram_06_dataflow_memory_wall.mmd` and `.png` (passes the readability check).
- Fragments: `claims_06.md` (merged ledger, 6A to 6E sub-ledgers in `work_06/`, 6X to 6Z rows for the book's own arithmetic), `bibliography_06.md` (sources 601 to 699), `glossary_06.md`, `appendix_a_06.md`, `tools_06.md`, `open_issues_06.md`.

## Rounds
Six rounds of critic and fact-check, with a writer revision after each, and one editor pass (`critic_06_round1..6.md`, `factcheck_06_round1..6.md`, `revision_06_round1..5.md`, `editor_06.md`). Round 6 critic: one substantive objection (two senses of "off-chip ceiling"); it was fixed in three phrases afterwards and has had no independent fact-check, because six rounds are the maximum. This is recorded in `open_issues_06.md`. The round 6 fact-check mismatch (gpt-oss quantisation wording) was fixed and is likewise unchecked. The stop rule (a) to (d) is therefore met except for those two last edits.

## Checks (throwaway copy with fragments merged; `docs/29_references.md` restored)
`integrate_refs`: 0 problems. `format_citations --check`: 0. `audit_references`: 0 malformed, 0 missing anchors. `check_doc_numbering`: pass. `validate_diagram_readability`: pass. YAML parses. `bookengine test -q`: 262 passed, 3 failed (stub-chapter length and paragraph tests, one LaTeX caption test), none in this chapter. The engine installed is the default-branch head of Geonitab/book-engine, not the commit pinned in `requirements.txt`.

## Findings the integrators and other chapters must know
- **Cross-chapter source:** Chapter 6 cites source 716 (NVIDIA H200 page, Chapter 7's range). Keep it, with the same title, in the merged bibliography.
- **Chapter 15** can reuse Table 6.2 (Artificial Analysis snapshot, 5-day averages to 2026-12-04, provider-level, not hardware-level; speed times time per task is constant at 73,460 tokens, so time per task is the same measurement as speed) and the ceiling method (E5).
- **Chapter 9** holds the KV-cache sizing in general; Chapter 6 gives one worked case from the Llama 3 architecture parameters (source 606).
- **Chapter 2** was a stub when this chapter was written: the definitions of binding constraint, token ledger and evidence grades were taken from `WRITING_PLAN.md` and `BOOK_BLUEPRINT.md`. Re-check wording against Chapter 2 once written.
- **Chapter 20** is cited for dependency (T5).
- **Facts that conflict with the briefs or with common belief:** no MLPerf Inference submissions by Cerebras, Groq, SambaNova, Tenstorrent, d-Matrix or an FPGA vendor in v5.0, v5.1, v6.0 or v6.1 (submitter lists); the brief's "Brainwave retirement" is unsupported (only the Azure NP-series retirement on 2027-05-31 is verified); the Groq/NVIDIA deal price conflicts between sources and is not stated as fact; Etched is announced only.
- **No European operating wafer-scale or SRAM-first capacity** was verified (EPCC Cerebras systems are verified; others rest on announcements).

## Unverified or open
See `open_issues_06.md`. Main items: Groq papers (622, 623) read at abstract level only; no decode-only metric, measured GPU speed, B200 datasheet or high-batch cost per token; no FPGA prices; source 602 year from file metadata; Gimlet article affiliations not stated.

## Glossary words
SRAM-centric design, wafer-scale integration, dataflow architecture, operations per byte, ceiling (bandwidth ceiling), reconfigurable logic (FPGA), spatial accelerator (see `glossary_06.md`).
