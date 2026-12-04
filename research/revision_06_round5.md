# Revision log, Chapter 6, round 5 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md`. Prose about 6,294 words by the round 4 rule (tables, code, headings, citation links, Sources excluded; my script reads 6,302 now against 6,283 on the round 4 text). Checks ran in a throwaway copy (`scratchpad/r5copy`); `docs/29_references.md` in the real tree is untouched; no git run. Copy results: `integrate_refs` 0 problems; `audit_references` 0 malformed, 0 missing anchors; `format_citations --check` 0 problems; `check_doc_numbering` passed; `bookengine test -q` 262 passed, 3 failed (the same three as rounds 1 to 4, none concerns Chapter 6). YAML parses. Diagram and Sources list unchanged.

## Critic, substantive (3)
1. Open question: "Neither reading can be excluded" removed. The chapter now shows (6Z-22): four WSE-3 at 62.5 PFLOPS dense each (125 sparse, half if dense) make about 1.8 million tokens/s at 1.4e11 operations per token; 450 per stream needs about 4,000 streams; their caches at 1,000 tokens (0.33 MB per token) are about 1.3 TB against 36 GB spare; the spare holds about 110 users at 1,000 tokens, 27 at 4,000, one at 100,000; 110 users at 450 is under 3 per cent of dense peak. Concurrency alone explains little unless utilisation is far below peak; the first reading, low utilisation or a 450 that is not per user remain. All numbers recomputed by me. T0 stays open.
2. Proposition 1: "Three kinds of evidence are consistent with SRAM changing the outcome; none isolates the cause".
3. Summary: the italic label removed; "What would settle it is a published, audited result from a vendor of the family, of which none was found".

## Fact-check
B11 (L154): "3.3 times SambaNova's plain mean of four workloads, 418" (headline over mean, 3.348). Ledger 6Z-20 aligned. Cerebras Europe sentence now quotes the release, "expands Cerebras' European capacity", and keeps "no European customer is named". Groq Helsinki: "in collaboration with Equinix", the Equinix director's "hosting" quote attributed.

## Cosmetic
4 Nordvik "at one stream and short context". 5 GPU capacity cap clause (eight H100 hold at most about 15 such users: 640 - 140 = 500 GB over 32.8 GB). 6 "all providers whose hardware the page does not state". 7 Summary "304 to 607". 8 "in Edinburgh, in the United Kingdom". 9 YAML rule: "Llama 3.1 70B shape with a 16-bit cache". 10 left (acceptable). 11 left to the editor. 12 carried (open issues). Stale open_issues removed (15, 25, 40, 44); 52 to 55 added. About 130 words of repetition cut elsewhere to stay within length.

## Files changed
`docs/06_dataflow_wafer_scale_and_fpgas.md`; `research/claims_06.md` (6Z-20 amended, 6Z-22 added); `research/open_issues_06.md`; this file.
