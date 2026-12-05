# Editorial review: docs/24_choosing_hardware.md (branch fix/E)

Reviewed against docs/STYLE_GUIDE.md. The chapter was not edited. Line numbers refer to the file as read. `bookengine` is not installed in this session, so `format_citations --check` and `bookengine test -q` were not run; citation findings come from reading docs/29_references.md directly.

Clean: no em-dashes in prose; no American spellings found (organis-, optimis-, utilis-, colour, centre, judgement, artefact, licence as noun all correct); serial commas present; headings in sentence case; dates in long or ISO form; Figure 24.1 caption (line 11) follows the form (ends "Illustrative: ..."). No marketing language found.

## Blocking (citations)

1. Lines 137, 348 (Sources item 27/28 at lines 347 and 348): sources 3450 (Meta Platforms, 2026) and 3451 (Amazon, 2026) have no entry in docs/29_references.md (no `{#source-3450}` or `{#source-3451}`; the file ends at source-1294). The links are dead. Add the two 10-K entries to the bibliography (verify first, never invent) or remove the claims in line 137. Ask the author.
2. Lines 102 and 341: label `[1142, CoreWeave & Inc, 2026]` is wrong. The bibliography entry (line 1159 of 29_references.md) is "CoreWeave, Inc. (2026)", so the label is `CoreWeave`. Run `bookengine run format_citations --fix`; confirm it also normalises `[1155, AWS, 2026]` (lines 94, 343) against "Amazon Web Services (2026)" and `[1156, Microsoft, 2026]`.
3. Line 329 (Sources item 9): "(2023)" disagrees with the bibliography and the inline label on lines 70 and 329, both 2022 (arXiv v1, 9 November 2022). Change to "(2022)".
4. Line 153: citation wrapped in a second pair of parentheses: `(*AI Platform and Security*, Chapter 5, ([3, Nordqvist, 2026](...)), building on ... *Architecture as Code*, Chapter 4) ([1, Nordqvist, 2025](...))`. Rewrite as: `The series' AI Decision Record (*AI Platform and Security*, Chapter 5) ([3, Nordqvist, 2026](29_references.md#source-3)), building on the architecture decision record of *Architecture as Code*, Chapter 4 ([1, Nordqvist, 2025](29_references.md#source-1)), is the form ...`.
5. Lines 321 to 348 (Sources list): entries give author, year and title but no publisher or URL, which the style guide's Sources format requires ("the publisher or URL"). Add them from the bibliography entries, or record a deliberate exception.

## Labels on statements about the future

6. Line 138: the dates 10 January 2027, 27 January 2027 and 17 February 2027 are future events stated without a label. Add *observable* (scheduled in a published instrument) or *expected*, as Chapter 20 does.
7. Line 127: "(*expected*, an instrument already decided)" labels a fixed legal date as *expected*. Use *observable* for the date of application (11 December 2027) and keep *expected* only for the consequence for hardware bought today.
8. Line 116: Svenska kraftnät's pause "until 30 June 2027" and "the legal form is open" carry E4 but no future label. Add *observable* for the announced period.
9. Line 112: "vendors release a new generation about once a year (*expected*)" and line 136 are correctly labelled. Line 19 and lines 285, 315 label late binding *speculation*; no change.

## Anthropomorphism and "decides"

10. Line 88: "The screens do not see the change; the ledger does" gives screens a perception. Write "The screens do not register the change; the ledger does."
11. Lines 18 and 92 and 110 ("The sourcing form decides ...", "decides what the buyer still decides", "decide in this order"): "decides" is used of an abstraction, not of a system with delegated decision rights. The style guide limits "decides" to delegated systems. Suggest "determines which later decisions the buyer owns" (line 18) and "The sourcing form fixes what the buyer still decides" (line 92). Line 110 is about the buyer deciding and is acceptable. Line 3 "sequence of decisions" is fine.
12. Line 177: `decision: {option: O1, status: provisional}` is a record field for a human decision (deciders at line 162); acceptable, no delegation to a system.

## Figures, tables and captions

13. Line 294: the table "Across the usage modes" (lines 292 to 301) has no number or caption, and lines 34 and 292 refer to it by description. Add `*Table 24.4: Steps that carry the decision at each usage mode, and the usual depth of record. Illustrative: the book's reading.*` after line 301 and fix the references.
14. Lines 78, 106, 270: table captions are acceptable, but Table 24.1 (line 78) states no source or "Illustrative" marker. Add "Sources: the chapters named in the cells" or "Illustrative: the book's reading", for consistency with Figure 24.1.
15. Lines 264 to 268 (Table 24.3): rows 2 and 3 put the evidence in the "Case" column and the interpretation in "What the record shows" (row 2: "Hardware reserved against arriving work can be nearly idle ..."; row 3: "A price is a supplier's choice ..."), while rows 1, 4 and 5 put the evidence in the second column. Align the columns; the citations in rows 2 and 3 belong with the evidence they support. Author's call.

## Evidence and citation gaps

16. Line 71: "Anthropic's statement" (a buyer choosing by workload among three platforms) has no inline citation here. Add the bibliography entry used in Chapter 5 or point to it with its citation.
17. Line 266: the TPU claim (list price tracking memory bandwidth across four TPU generations; purchase model moving one chip's price by 2.2 to 2.4) cites only [337], which supports the provider-snapshot clause. Cite the source Chapters 5 and 6 use for the TPU clause.
18. Lines 36 and 130: runs of adjacent citations (`([776 ...]) ([353 ...])`) are correct in form; no change.

## Left for the author

Items 1, 5, 6 to 8, 13 to 17 need a decision or a bibliography entry. Items 2 to 4, 10 and 11 are mechanical and can be applied on request. After changes run `bookengine run format_citations --fix`, `bookengine run renumber_sources --check` and `bookengine test -q`.
