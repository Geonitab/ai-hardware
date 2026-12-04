# Editor pass, Chapter 6

File: `docs/06_dataflow_wafer_scale_and_fpgas.md`. Diagram source `docs/images/diagram_06_dataflow_memory_wall.mmd` checked: British spelling, 6 words at most per label, 8 boxes; no change.

## Changed (three edits, prose length unchanged or shorter)

- Terminology, currency: "0.76 dollars against CoreWeave's 0.0727" became "USD 0.76 against CoreWeave's USD 0.0727", matching the USD used in the Table 6.3 header and elsewhere. No number changed.
- Spelling consistency: "queueing" became "queuing" (the chapter used "queuing" in Proposition 4).
- Style: "a buyer buys this family" became "a buyer procures this family" (Proposition 6, repeated stem).

## Checked, no change needed

- No em-dashes or en-dashes in prose, tables or captions; no "--".
- British spelling (the only "center" and "Optimiz" hits are in source titles); serial comma; sentence-case headings; ISO or long-form dates; "per cent".
- Series titles (*AI Governance*, Chapter N) and usage-mode names match the registry; AI Act vocabulary unchanged.
- No "decides", rhetorical-question transitions, marketing language or filler openers. One "I" (Proposition 3, MLPerf check) is first person used sparingly, as AUTHOR_PERSONA allows.
- Structure order (H1 with anchor, opening, research box, diagram, figure caption "*Figure 6.1: ...*", usage modes, Nordvik and Hansa, Summary of three paragraphs, Sources) is correct.
- Throwaway copy: `integrate_refs.py` 0 problems, `format_citations --check` 0 problems, `check_doc_numbering` passed. `docs/29_references.md` in the real tree untouched.

## Left for the author (content or layout decisions)

1. Table 6.3: Amazon Bedrock accuracy "104" has no decimal while the other rows have one; CoreWeave and DeepInfra costs carry four decimals while the others carry two. These are values from the page; confirm whether to show them as read.
2. Arithmetic written with ASCII "x" and "10^9" (Proposition 1, counter-position). A typographic "×" and a Pandoc superscript would render better, but the repository convention is not stated, so left as is.
3. Proposition 1, third bullet of readings: "so, if 450 is a per-user speed (the source does not say), 450 over a ceiling is a lower bound ..." is a hard sentence to follow. A rewrite would need to restate the claim; left for the author.
4. Table 6.4 Corsair "Limitation" cell is very long (about 110 words); consider moving the Gimlet Labs detail to prose.
