# Editor pass, Chapter 7

File: `docs/07_cpus_npus_and_the_edge.md`. Diagram source `docs/images/diagram_07_edge_or_datacentre.mmd` checked: British spelling, 10 boxes, labels within 7 words and 45 characters; no change.

## Changed (consistency only; no number, claim, grade, label or citation touched; length unchanged or shorter)

- Precision names: lower-case "fp8", "fp4", "fp16" became "FP8", "FP4", "FP16" (opening answer, MLPerf paragraph, Table 7.1, edge-rows paragraph), matching "FP4", "INT8" and "FP32" elsewhere. "Int8" became "INT8" in Table 7.3 (Core Ultra row).
- Unit: "TFLOPS" became "teraflops" in Table 7.3 (Jetson AGX Thor and DRIVE AGX Thor rows), as in the prose.
- Table 7.3: "E3 (spec)" became "E3 (specification)".
- Dates in Tables 7.2 and 7.3 written in long form: "2 Dec 2027", "2 Aug 2028", "14 Jan 2027", "11 Sep 2026", "11 Dec 2027", "1 Aug 2025", "27 Aug", "10 Nov", "3 Aug 2026" now spell the month in full.

## Checked, no change needed

- No em-dashes or en-dashes in prose, tables, captions or code; British spelling (the "datacenter" in Source 10 quotes the repository's own wording); serial comma; sentence-case headings; "per cent".
- Series titles (*AI Governance*, Chapter 2), usage-mode names, AI Act vocabulary, observable, expected and speculation labels unchanged. "Decided text" (Regulation (EU) 2026/1744) is a legal sense, not a system deciding; "decided_by" and "undecided" in the record are artefact keys.
- No anthropomorphism, marketing language or filler openers. Structure order, figure caption, table captions 7.1 to 7.4 in sequence, heading hierarchy correct.
- Throwaway copy (`/tmp/claude-0/s/834816370416/scratchpad/ch7copy`): `integrate_refs.py` 0 problems, `format_citations --check` 0 problems, `check_doc_numbering` passed. `docs/29_references.md` in the real tree untouched.

## Left for the author

1. Line 119: four questions to put to a supplier ("Which instrument classifies the product ...?"). They are a checklist, not transitions, but a rewrite as statements would avoid any reading as rhetorical questions.
2. Table 7.3, Source column: the EPYC 9996 and R-Car X5H rows carry full citation labels while the other rows give bare source numbers. Unifying would remove two labels, so it was left.
3. Passive "was not read", "were not opened" recurs throughout (the author's evidence-gap register). Converting to "this chapter did not read" lengthens the prose, so left.
4. Arithmetic written with ASCII "x" and "10^9" in prose and tables; repository convention not stated, left.
5. The "Grade rule" paragraph (line 63) is about 330 words and mixes the grade definitions with the CPU-row observations; consider splitting it.
