# Revision log, Chapter 12 (Systems and software), round 3 (closing)

Date: 2026-12-04. Inputs: `research/critic_12_round3.md` (S1 to S3, C4 to C16) and `research/factcheck_12_round3.md` (F41, M07, N1, N2, N3, N5, N7). Prose count (whitespace split; headings, caption and answer box included; tables, code, citations and Sources excluded): 6,977 before, 6,976 after (ceiling 6,977).

## Substantive

| Item | Status | Change |
|---|---|---|
| S1 | fixed | Answer in brief and counter-position: "throughput matches are shown in a few dated configurations with no cost or energy result"; proposition 3: "the dated throughput comparisons are few". |
| S2 | fixed | Counter-position: "The documented vendor-specific items matter most to ...". |
| S3, N1 | fixed | Answer in brief and Summary: "specify by function, where under paragraph 6 a tenderer whose offer complies with a listed standard shows in its tender that it meets the requirements"; "(paragraph 6)" removed from the general statement. Recommendation 6 and the Nordvik sentence left as they are (the book's recommendation, not a statement about paragraph 6; fact-check F08). |

## Fact-check

| Item | Status | Change |
|---|---|---|
| F41 / S08 | fixed by dropping | Citation 1234 removed from the vLLM sentence under Table 12.2; Sources item and bibliography entry 1234 removed (`research/bibliography_12.md`); no renumbering of bibliography IDs (gap at 1234). Ledger row 12B-04 kept as a record with a note. In the throwaway copy `integrate_refs.py`, `format_citations --check` and `audit_references` show no problem for Chapter 12 (no missing anchors, no malformed citations). |
| M07 | fixed | Step 4: "recording lines changed, kernels replaced, libraries with no equivalent, translation tools used, and patches needed upstream" (matches `porting.record`). |
| N2 | fixed | "Article 67(1) bases the award on the most economically advantageous tender, which under Article 67(2) is identified on price or cost ..." Verified with `fetch_eu_law get procurement --article 67`. 68(2) condition ("where ... life-cycle costing") not added (word ceiling). |
| N3 | fixed | Table 12.4: "the driver's README says some GPU allocation features are 'not yet officially supported'". 12C-21 extended with the full README sentence. |
| N5 | fixed | Ledger row 12C-51 (Articles 67 and 68, DORA 28(8) and 2(3)(b)), E2, text read with `fetch_eu_law get procurement --article 67|68`, `get dora --article 28|2`. |
| N7 | fixed | Table 12.4 Slurm row: "present in SchedMD's 23.11.0 topology.conf man page (as BlockLevels, renamed BlockSizes by 24.05), absent from 23.02; the SchedMD pages read give no date". Ledger row 12C-52 (E3) with quotes from the man page at tags slurm-23-11-0-1 (has the section) and slurm-23-02-7-1 (none), and the 24.05 `RELEASE_NOTES` line, fetched with curl. New bibliography entry 1291 (SchedMD, 2023, source tags) so the table cell carries a citation; Sources item added after 1268. 12C-14 annotated. |
| N4, N6 | not done | Optional notes (vLLM TPU subpage in navigation; "facility class" against NVIDIA's "design standards"); no headroom. |

## Cosmetic

| Item | Status | Change |
|---|---|---|
| C4 | fixed | "Chapter 22 treats the AI Act (Regulation (EU) 2024/1689)." |
| C5, C6 | skipped | Currency form and Sources form (instructed). |
| C7 | fixed | Table 12.1: "64 OAMs (OCP Accelerator Modules)". |
| C8 | fixed | Sovereignty paragraph: body restatement replaced by "(proposition 8)"; Answer, proposition 8 and Summary keep the statement. |
| C9 | fixed | Answer and section opener: "at or below the framework tier"; "closed kernels sit inside one engine". Proposition 4 text, heading and recommendation 4 keep "below the framework" (word ceiling); integrators may harmonise. |
| C10 | fixed | T5: "this chapter reads only the software part", "that part is neither met nor ruled out"; T1 falsifier quoted with "at stated latency, at scale". The Chapter 1 stub still holds no falsifier text (critic note for the integrators). |
| C11 | fixed | Table 12.3 scope "W2 Prefill and W3 Decode"; Summary "one W2 and W3 configuration". |
| C12 | fixed | "ten and seven" removed ("list several platforms each"); "the same README" now "the FlashAttention README"; "platform counts" now "platform lists". |
| C13 | fixed | Anthropic: "was stated in October 2025 for 2026 and is not verified here"; label dropped. |
| C14 | fixed | "On the book's reading, optionality has a price ...". |
| C15 | fixed | English glosses after both French quotations, marked as the book's translation. "Preponderant" kept for "prépondérante" (the Autorité does not write "dominante"). |
| C16 | fixed | YAML `equivalent_min` and `equivalent_effect` renamed `comparable_min` and `comparable_effect`; `not-portable-at-this-budget` renamed `not-completed-at-this-budget`; step 4 "not completed at that budget"; `research/appendix_a_12.md` kept in step. The dependence definition and Article 42 keep "equivalent" in their own senses. |

## Offsets for the added words (about 86 words net added, offset by cuts)

Deleted: the ratio sentence "2.0 / 1.2 = 1.67" (the T3 paragraph states that the two figures are not comparable); "The practical guide proposes a way to measure it."; the first sentence of the identifiers note under the manifest (the YAML comment says the identifiers are illustrative); "Chapter 13 treats Europe's training systems." (the Summary points to Chapter 13); the parenthetical on AMD's MLPerf rounds in the optionality paragraph (the same finding stands in Table 12.3 and the Defaults paragraph); "a vendor-reported early deployment" (repeats "AMD reports"); the sovereignty restatement (C8). Sources list renumbered locally 1 to 83 after the removal and addition of two items (list numbering only; bibliography IDs untouched).

## Checks (throwaway copy `/tmp/claude-0/s/972179347546/scratchpad/ch12_final`)

`integrate_refs.py` (two problems, both in `bibliography_13.md`), `format_citations --check` (no Chapter 12 line; six problems, all in `13_training_hardware.md`), `audit_references` (0 malformed, 0 missing anchors), `check_doc_numbering` (passed), `bookengine test -q -k 12` (1 passed, 2 skipped). The full suite there has 4 failures that do not involve Chapter 12 (stub chapters below minimum length, the Chapter 13 citation labels, a LaTeX filter fixture). YAML blocks parse. `docs/29_references.md` is unmodified in the real tree.
