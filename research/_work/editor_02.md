# Editor notes, Chapter 2 (docs/02_foundations.md)

## Changed (all in docs/02_foundations.md)
- Redundancy cut: sentence on the four tests that repeated the worked-example intro and Summary; "These are specification bounds, not measurements" (stated in the script intro); closing "Chapters 4, 14 and 15 can test proposition 7" (stated earlier in the paragraph); "These observations concern peaks..." (repeated in Summary); "and nothing else" after the grade rule; opener sentences "A price list states what a provider charges" and "The proxy deserves its best statement".
- Sentence shortening: Summary sentence on the four tests; claim-card lead-in; Pope et al. shorthand sentence merged to one claim; "A consistency check uses a published figure" folded into the next sentence; "Four reading rules keep the table honest" to "apply".
- Style: one rhetorical-style checklist question line (step 5 of the practical guide) rewritten as an instruction; "Everything that decides delivered rate" (peak specification, table) to "sets"; "which must be produced" to "are produced" (active); trailing whitespace removed; "ratio of the layer" clarification ("cannot say which layer").
- No figure, grade, source number, citation, quotation, canon definition, falsifier, code or YAML changed.

## Checked
Subsections "Across the usage modes" and "Nordvik Region and Hansa Mutual", Summary and "## Sources" are present. No em-dashes or en-dashes in the file. Heading check passes.

## Left for the author
- Word count is above target. Strict method (paragraphs and list items; tables, code, headings, figure caption excluded; citation links removed; Sources list excluded): 7,743 words (was 7,834). Including citation links: about 8,060. Including Sources list entries: 8,888. My count does not reproduce the earlier "about 7,000" of ch02_notes.md; reaching 7,000 needs about 740 more words, which cannot be cut from repetition alone. The WRITING_PLAN ceiling for Chapter 2 is 8,000, which it meets. Candidates if the author wants 7,000: the "Scope of this arithmetic" and mixture-of-experts paragraphs (merge), the NVIDIA reading-rules paragraph, the second MLPerf paragraph on divisions, and part of Case 2. All carry claims, so I did not cut them.
- "Wrong if" wording and E-grades untouched. The AMD datasheet caveat ("could not be re-opened for the final check") remains in the text; it is an admission in the body, which the author may prefer to move to open issues.
- The chapter's own opening paragraph and "Answer in brief" overlap on T1/T2 and the chapter pointers; merging would change structure, so left.

## Checks
- `format_citations --check` reports 394 problems across the repository, including every source number cited in Chapter 2 (201 to 280): these sources are not yet merged into the bibliography file (research/bibliography_02.md holds them). The citation form in the chapter is unchanged and was not touched by my edits.
- `validate_heading_capitalization`: passes.
- `bookengine test -q`: 5 failed, 261 passed; failures are the bibliography-consistency tests for the same unmerged sources.
