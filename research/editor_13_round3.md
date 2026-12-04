# Editor report, Chapter 13, round 3

File edited: `docs/13_training_hardware.md`. Prose word count (whitespace split; headings, caption and answer box included; tables, code, citations and Sources excluded): 6,978 before, 6,977 after (cap 6,978).

## Classes of change

| Class | Count | Examples |
|---|---|---|
| Serial (Oxford) comma added to lists of three or more | 33 | "building, and power"; "compute, memory, and fabric" (research question, caption, one heading); "2Ψ for gradients, and 12Ψ"; "mean time to failure M, and restart time R"; "grade, scope, and tense"; "three, six, or twelve months"; "language, text-to-image, or text-to-video" |
| Anthropomorphism removed | 3 | "fleet statistics do not decide the estate" became "do not size the estate"; "the 10^23 FLOP criterion helps decide whether" became "indicates whether"; table header "Where it wants to run" became "Where it runs best" |
| Exact usage-mode name | 1 | "the fine-tune of Mode 4" became "**Mode 4 Built AI applications**" (+3 words, offset below) |
| Filler removed to stay within the word cap | 3 | "therefore" (2), "also" (1) |
| Tense consistency | 1 | "adopt ... and found" became "and find" |
| Typography | 2 | Double space after "hardware change." removed; "pre-views" became "previews" |
| Em-dashes, en-dashes as dashes | 0 found | |
| Spelling, headings, dates, rhetorical questions, filler openers, citation form, figure caption | 0 changes needed | Headings are sentence case; dates are ISO or long form; the caption follows "Figure 13.1: ..." as in Chapter 12 |

Not changed on purpose: the chapter title; quotations; lists of two items; Sources entries.

## Content problems for the author (not fixed)

1. "run" is defined as a full pre-training or fine-tuning job, but the MLPerf bullet "the benchmark's three measured runs" and the code comment "another run" use it for benchmark executions or results. Consider "measured executions" and "another result".
2. "MLPerf entry", "submission", "row" and "benchmark result" all occur for the one defined term "benchmark result".
3. Line 3 "It tests T0 ..." and "It touches T5" take "Training" as subject across a long sentence; the referent is ambiguous.
4. The text mentions "the A.13 sections are held in `research/appendix_a_13.md` until the integrators copy them across": a build-process remark in the manuscript; remove before release.
5. Statements about the future labelled correctly in most places; "selected in early 2027 and operating within 18 months" and the 4 February 2027 deadline are labelled; "the Commission has not said" (proposition 7, Summary) is a present-tense statement and needs no label.
6. The worked-sizing sentence "989 TFLOP/s ... that the Commission's guidelines use" and the GH200 990 TFLOP/s are consistent, but "A100 Berzelius installed in 2021 remains in service" in the Summary has no label and no citation there (the table cites NSC).
7. The research question and the Summary are very long single sentences; shortening them would help the reader and gives headroom, but changes structure, so left for the author.
8. Sources list: items 46 to 48 and 73 to 75 are not in bibliography order of citation; harmless.
9. The Sources list has 80 entries and the integrate step adds 169 entries to the shared bibliography, of which 20 remain uncited orphans (other chapters).

## Checks (throwaway copy `/tmp/claude-0/s/972179347546/scratchpad/ch13_ed`)

- `python3 research/integrate_refs.py`: added 169 entries; 2 problems, both in `bibliography_13.md` (sources 1359 and 1375 duplicate 1203 and 1283); none in the chapter text.
- `bookengine run format_citations --check`: 0 citation problems.
- `bookengine run audit_references`: 0 non-standard headers, 0 malformed citations, 0 missing anchors; 20 orphaned anchors; 4 chapters missing `## Sources` (other, not yet written chapters).
- `bookengine run check_doc_numbering`: passed.
- `bookengine test -q -k 13`: 262 passed, 9 skipped, 3 failed, none in Chapter 13: `test_clarity` minimum length and paragraphs fail for the 22 placeholder chapters (2 to 11, 14 to 25) and `test_book_filter` fails in an engine fixture. The completeness test warns that Chapter 13's whole-file length is 10,969 words, 8,865 over the engine's limit (tables and code included).
- Real tree: only `docs/13_training_hardware.md` and this report changed; `docs/29_references.md` is untouched.
