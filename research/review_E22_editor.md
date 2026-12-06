# Editor review: docs/22_law_regulation_and_reporting.md (branch fix/E)

Chapter not edited. `bookengine` is not on PATH in this session, so `format_citations --check` and `bookengine test -q` were not run; run both after the fixes. Checked by reading and grep: no em-dashes or en-dashes in prose, no American spellings in prose (the one "center" at line 341 is in the title of a cited article, so keep it). Figure 22.1 caption (line 11) conforms ("Illustrative: ..."). Citation shape `([N, Author, Year](29_references.md#source-N))` is consistent and matches `references_file` in `book.yaml` (STYLE_GUIDE.md still says `34_references.md`; the guide is stale, not the chapter).

## Must fix

1. L177, L286 (Ellagen, 4 kap. 1, 2, 5, 8 §§): bibliography entry 907 states the Ellag is repealed on 2027-01-01 by Lag (2026:1282). The chapter presents the Ellag as the standing law and never mentions the repeal. Add a sentence on the repeal and its successor, labelled *expected* (dated provision), or state that the §§ cited may be renumbered. The Nordvik register row (L286) needs the same note.
2. L303: "on Chapter 17's evidence a first operation in 2027 is not realistic" is a statement about the future with no label. Add *expected* (the book's reading of Chapter 17) or recast in the present tense ("Chapter 17 gives a later earliest date").
3. L108: "the book predicts reuse concentrated where heat networks and off-takers exist and negligible elsewhere" is a future-oriented prediction without a label. Label it (*expected*, the book's own test prediction), or rephrase as "the thesis implies that reuse data would show ...".
4. L161 last sentence: "the burden falls on those who comply" is stated as fact, but Proposition 7 (L157, L165) says burden is not measured and no cost data were read. Change to "on the evidence read, the reporting duty falls on those who comply; its cost was not measured".
5. L324 (Sources item 8) versus L50/L85: the entry is described as the Code of Practice Transparency Chapter by "European Commission, AI Office", but the citation label is "Oliver & Bommasani, 2025" (the bibliography records that author string). Ask the author to correct entry 716 (author: European Commission, AI Office) and rerun `format_citations --fix`; the label in the text and in Sources then follows.

## Should fix

6. L81: "(*observable*: open on the date of writing)" labels the consultation's state, but "closing on 14 December 2026" is a future event. Split: open now is *observable*, the closing date is *expected* (dated, attributed to the Commission's page).
7. L143: "decides nothing about the site" personifies the rules. Write "does not determine the site" or "does not affect the site".
8. L50: "the Act answers part of Hooker's objection" personifies the instrument. Write "the Act contains provisions that address part of Hooker's objection".
9. L3, L7 (and passim): "T3 is consistent with ...", "law reaches ..." are figurative but acceptable. No change needed. L3 is a single sentence with nested parentheses (the T3 definition inside "tests **T3**"); consider moving the parenthesis to its own sentence for readability.
10. L89 and L91: two blank lines before "### The bridge". Reduce to one.
11. L333 (Sources item 17): "Publisher: European Commission." is a template leftover; write "European Commission." only.
12. L20 to L26 table and L275 to L299 registers: the tables have no caption. Not required by the style guide, but L275 marks the worked example "Illustrative", which is correct; keep.

## Checked and found correct

- Serial comma, ISO or long-form dates, sentence-case headings (all "Proposition N: ..." headings are sentence case).
- Usage modes (L193 to L198) use the exact names Mode 0 Ambient AI to Mode 5 Autonomous production agents.
- "Decides" is used only for humans (L204: "legal counsel decides what is confidential").
- Earlier volumes referred to in plain text ("*AI Governance*, Chapter 22", "*AI Export Control*"), no links, no later volumes.
- Future dates in the L116 to L132 table all carry a label; passed dates are marked "none (passed)".
- Every cited source number (2, 7, 8, 43, 677, 716, 725, 726, 885, 927, 928, 926, 907, 972, 973, 977, 979, 989, 1057, 1085, 1141, 1179 to 1209, 3401 to 3403) appears in `## Sources`.
