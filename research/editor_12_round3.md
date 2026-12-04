# Editor report, Chapter 12, round 3

File edited: `docs/12_systems_and_software.md`. Prose word count (whitespace split; headings, caption and answer box included; tables, code, citations and Sources excluded): 6,977 before, 6,977 after.

## Classes of change

| Class | Count | Examples |
|---|---|---|
| Serial (Oxford) comma added to lists of three or more | 62 replacements (about 75 occurrences, including 5 recurring "precision, context length, and latency target" forms and the repeated layer and workload lists) | "**L1 Silicon**, **L2 Memory**, and **L3 Interconnect**"; "price, throughput, and availability"; "Articles 18, 67, and 68" |
| Multiplication sign for "x" in arithmetic | 2 | "8 × 72" (prose), "9,216 × 192 GB" (Table 12.1) |
| Ambiguous pronoun replaced by its noun | 1 | "It also tests the proposition" became "The table tests the proposition" (net 0 words with the next class) |
| Citation placed outside a parenthetical (no citation wrapped in a second pair of parentheses) | 1 | proposition 6 paragraph, MLPerf rounds clause: citation now follows the closing parenthesis |
| Abbreviation defined at first use | 1 | "(CADA)" added to the Table 12.5 row; the prose uses "CADA" |
| Em-dashes, en-dashes as dashes | 0 found | The only en-dash-like hits are in quotations and titles |
| Spelling, headings, dates, rhetorical questions, filler openers, anthropomorphism | 0 changes needed | Headings are sentence case; dates are ISO or long form; no "decides" for a system; "Decide against the thresholds" addresses the buyer |

Not changed on purpose: the chapter title (the serial comma is missing in "servers, racks, compilers and lock-in", but the title is canonical in `book_index.json`, `mkdocs.yml`, `BOOK_REQUIREMENTS.md`, `scripts/toc_definition.py`, `BOOK_BLUEPRINT.md` and `book_structure.md`); quotations (for example the CUDA licence "reverse engineer, decompile or disassemble"); lists where a following ", and" clause already closes the list.

## Content problems for the author (not fixed)

1. The AI Act is mentioned ("Chapter 22 treats the AI Act") without a first introduction as Regulation (EU) 2024/1689; the style guide asks for it. Adding it costs words.
2. Mixed currency forms: "EUR 180 million" (Cloud Sovereignty Framework paragraph) against "$132.3 billion" and "euro per million tokens". Choose one convention.
3. Sources list entries are inconsistent in form: some carry "(2025)" after the bold author (CoreWeave, AMD, Patel, et al.), others carry the year only in the citation (NVIDIA n.d. entries). This mirrors the bibliography, so it is a bibliography decision.
5. "OAM" (Table 12.1, Gaudi 3 row) is never defined.
6. "no text opened sets a requirement on an accelerator purchase" recurs in the answer box, proposition 8, the sovereignty paragraph and the Summary; cutting one gives headroom under the word cap.

## Checks (throwaway copy `/tmp/claude-0/s/972179347546/scratchpad/ch12_ed`)

- `python3 research/integrate_refs.py`: added 170 entries; 2 problems, both in `bibliography_13.md` (sources 1359 and 1375 duplicate 1203 and 1283); none in Chapter 12.
- `format_citations --check`: 0 citation problems.
- `audit_references`: 0 non-standard headers, 0 malformed citations, 0 missing anchors; 20 orphaned anchors (other chapters' sources, not yet cited).
- `check_doc_numbering`: passed.
- `bookengine test -q -k 12`: 1 passed, 2 skipped.
- Real tree: only `docs/12_systems_and_software.md` and this report changed; `docs/29_references.md` is untouched.
