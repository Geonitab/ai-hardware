# Session report: Chapter 10, Numerical formats, quantisation and sparsity

Date: 2026-12-04. Branch `chapters/10-numerical-formats` (shared with Chapter 11, the lower number). Not merged, no pull request.

## What was written
- `docs/10_numerical_formats.md`: P1 to P6 in their own sections, P7 as "What this means for the token ledger" and the Summary; Table of formats; per-generation precision table that cross-refers to Chapters 4 to 6; worked decode example (Llama 3.1 70B at several formats); practical guide "a precision acceptance test" with a `precision-record` artefact; Nordvik and Hansa sections; four YAML/Python artefacts that parse or run.
- `docs/images/diagram_10_numerical_formats.mmd` and `.png` (a decision flow from workload to format choice with the evidence needed at each step; passes readability).
- Fragments: `research/claims_10.md` (ledger, slices A to I), `bibliography_10.md` (sources 1001 to 1099, 1080 and 1081 added by the lead), `glossary_10.md`, `appendix_a_10.md`, `tools_10.md`, `proposition_map_10.md`, `open_issues_10.md`, `open_issues_10_writer.md`.
- Review trail: `review_10_r1_*` to `review_10_r4_*` and `revision_log_10_r1..r4.md`.

## Word count
About 6,350 words by the body-paragraph metric (citations, tables, code, headings excluded); about 7,100 counting headings, the research-question box, figure caption and lists. Ceiling in the plan is 7,000.

## Rounds
Four full rounds of critic, two fact-checkers (split by source range), IT-architect and a revising writer; a fifth short fix pass for the last fact-check items. Round 4: critic 0 substantive; fact-check 4 minor mismatches, fixed; IT-architect no mismatch. Stop rule (a) to (d) met; (e) see checks below.

## Checks run (bibliography fragment merged in a throwaway state, then `docs/29_references.md` restored)
`format_citations --check`: 0 problems. `audit_references`: no malformed citations, no missing anchors. `check_doc_numbering`: pass. `validate_diagram_readability`: pass for diagrams 10 and 11. `bookengine test -q`: 262 passed, 3 failed, none in Chapters 10 or 11 (two clarity tests fail on the other chapters' stubs; one engine test, `test_latex_has_captions_lists_and_index`, fails independently of the manuscript).

## Unverified or open (details in `open_issues_10*.md`)
- IEEE 754-2019 text is paywalled; format widths are taken from other sources. IEEE P3109 is a draft; "expected 2027" rests on working-group statements.
- No E1 measurement of 2:4 sparsity speed-ups on LLMs; the one H100 figure is a single-author preprint (E5). The vLLM kernel-removal statement could not be re-opened (GitHub 403) and was cut.
- No independent, published-method energy per operation for FP8, FP6 or FP4 was found; the chapter says "none was found in the sources read".
- Rubin per-GPU figures and several product pages change without version numbers; as-of date 2026-12-04. Rubin memory bandwidth differs between two NVIDIA pages (19.2 and 22 TB/s) and is not used.
- First general availability years for V100, TPU v5p, Gaudi 3, Maia 100 not verified; the chapter's table carries no availability column for them.
- Whether a change of numerical precision is a substantial modification (AI Act Articles 3(23), 25, 43(4)) is not answered by the Act; the chapter says so and labels the reading as the book's.
- The AI Act "no precision vocabulary" finding rests on a text search of the consolidated version (27 July 2026) and of the as-adopted text.

## For the integrators
- Duplicate sources across chapters (same address, different numbers): run `renumber_sources --apply`. Within Chapter 10: AWQ 1022 and 1063, scaling laws for precision 1023 and 1067, MLPerf rules 1059 and 1076; across chapters several NVIDIA and AWS pages.
- The engine's `format_citations` derives labels badly from entries written `Surname et al. (Year)`; the fragments use `Surname, et al. (Year)` and organisation names without `(n.d.)` to make the labels come out right. Other fragments written in the plan's literal format will report "et al et al".
- Facts the Nordvik and Hansa profiles in `docs/EXAMPLE_ORGANISATIONS.md` do not yet hold (used illustratively in Chapter 10): see `research/open_issues_10_writer.md` items 1 to 4 (workload slices, acceptance sign-off roles, test-set sizes). I did not edit the profile.
- Application dates of the high-risk obligations rest on Regulation (EU) 2026/1744 as read in the ledger (Slice E); Chapter 22 should confirm.
- Series references used: *AI Governance*, Chapter 22 (labels), *AI Environment*, Chapter 10 (rebound) only as pointers.

## Glossary words
See `research/glossary_10.md`: block scale, microscaling (MX) format, NVFP4, weight-only quantisation, weight-and-activation quantisation, post-training quantisation, flip rate, 2:4 structured sparsity, dense and sparse specification, precision record.

## Conflicts with other chapters' briefs
Chapter 4 to 6 per-chip tables must state dense versus sparse peak explicitly; Chapter 9 owns KV-cache sizing (Chapter 10 keeps one sentence and a pointer); Chapter 15 should record precision as a ledger term (this chapter's P7).
