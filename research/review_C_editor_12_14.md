# Review C (editor): chapters 12 to 14

Scope: docs/12_systems_and_software.md, docs/13_training_hardware.md, docs/14_inference_hardware.md. Read-only; docs/ not edited.
Tool results: `validate_figure_captions` and `validate_heading_capitalization` both pass for all 50 files. Em-dashes and en-dashes in prose: none found. Marketing language in the authors' prose: none (hits were only in quoted source titles or quotations). Citation form: all 577 links match `([N, Author, Year](29_references.md#source-N))`. American spellings only inside quoted titles and quotations (12:66, 12:111, 13:198, 13:363, 13:409, 14:295, 14:325), which is correct.

## Findings

| # | File:line | Current text | Replacement / action |
|---|-----------|--------------|----------------------|
| 1 | 13:48 | table header `Where it wants to run` | `Preferred placement` (anthropomorphic "wants" for a parallelism family) |
| 2 | 13:11 | Figure 13.1 caption ends `Illustrative: the book's own arrangement of sources cited in the text.` | Form required is `*Figure N.M: ... Source: ...*`. Same for 12:11 and 14:11. Replace the last sentence by `Illustrative. Source: the book's own arrangement of sources cited in the text.` (all three figures) |
| 3 | 12:32, 12:60, 12:83, 12:119, 12:156 | Table captions are bold and above the table: `**Table 12.1: ... .**` | Chapters 10 and 14 use an italic caption below the table: `*Table 12.1: ... Source: ...*`. Move below and italicise for consistency (the validator does not catch it). Add a `Source:` sentence to each (the grade-and-source column covers it only partly) |
| 4 | 13:36, 13:48, 13:64, 13:91, 13:116, 13:168, 13:181, 13:216, 13:230, 13:244, 13:336 | Eleven tables with no numbered caption (the intro text is plain prose, and 13:126 has only an uncaptioned `Source for all rows:` line) | Add `*Table 13.1: ...*` to `*Table 13.11: ...*` below each table, with `Source:` and, for worked sizings (13:36, 13:91, 13:168, 13:216), `Illustrative` or `derived, E5`. Turn 13:126 into the `Source:` sentence of the caption of the MLPerf table (13:116). Renumber any in-text mentions |
| 5 | 14:49, 14:66, 14:86, 14:122, 14:269 | Captions of Tables 14.1, 14.2, 14.3, 14.4 and 14.6 have no `Source:` | Append `Source: ...` as in 14.5 (14:160). 14.1 and 14.2: `Source: the book's own arithmetic from the model configurations and the datasheet figure cited above.` 14.3 and 14.4: name the cited sources. 14.6: `Source: the book's reading.` |
| 6 | 14:158 and 14:160 | Caption of Table 14.5 and the `*Source: ...*` line are separate paragraphs | Merge into one caption paragraph |
| 7 | 13:282 | `the AI Act compliance lead decides whether the organisation is a provider` | Human role, so no anthropomorphism. Optional: `determines`, to avoid "decides" without delegation if the style check is strict. Left as it is otherwise |
| 8 | 12:3, 13:3, 12:355 (T3 wording) | `the site and the power are decided before the chip` | Passive, about people and procurement, not a system. Acceptable; if the author wants it exact, `are fixed before the chip is chosen` |
| 9 | 13:3 | `vendors release a new generation about once a year (*expected*)` | Labelled. Good. But `buyers keep accelerators for about five to six years (accounting life)` is a present fact, not future; no change |
| 10 | 13:286 | `whether the organisation will be a provider of a general-purpose AI model for this run` | Future in a checklist item, a planning question not a prediction. No label needed; if the check is strict, `is to be a provider` |
| 11 | 12:71 | `repository "will be archived on November 15, 2026"` | Date has passed (today 2026-12-05, state as of 2026-12-04). Quote is fine, but add a status check: `(archival on 2026-11-15 not confirmed)` or mark observable if verified. Column "Limitation" already says "not confirmed" |
| 12 | 13:235 | `"will deliver 10X the performance of the world's fastest supercomputer today"` | Marketing quote of a vendor claim, correctly graded E4 and flagged as announced. Add `(*expected*, vendor statement)` to carry the label; currently the row says "Announced, future tense" only |
| 13 | 13:252 | `installation "will start in 2026"` | Add label: `(*expected*, a programme statement)`; the year ends in four weeks, so check whether the installation has started and, if so, change to *observable* |
| 14 | 14:120 | `it was expected at the end of 2026` | Past statement by NVIDIA, with its status stated. The end of 2026 is within a month: add `*expected*` or restate as `NVIDIA wrote ... that it would ship at the end of 2026; no shipment found by 2026-12-04` |
| 15 | 13:263 | `EuroHPC JU states up to seven gigafactories, selection in early 2027 ... (*expected* ...) ... (*speculation*)` | Correct use of labels. No change |

## Left for the author
- Whether the T3 sentence (12:3, 13:3, 13:355) should be reworded to avoid the passive "decided".
- The caption form for tables across the book: if bold-above (chapter 12) is intended, chapters 10, 13 and 14 need changing instead of 12.
- Items 11, 13 and 14 depend on facts that may have changed in the last four weeks; verify before labelling.
