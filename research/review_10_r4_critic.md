# Critic review, Chapter 10, round 4 (closing)

Chapter: `docs/10_numerical_formats.md` after revision round 3. Date: 2026-12-04. Judged against `QUALITY_RUBRIC.md` section 6 and the Chapter 10 brief (WRITING_PLAN 2.1). The chapter was not edited. `bookengine` was not run.

Result: 0 SUBSTANTIVE, 6 COSMETIC. CLOSEABLE on the critic's side (stop rule (b) to (e) are for the fact-check, editor and file checks).

## A. Round-3 SUBSTANTIVE objections

1. P5 like-with-like (round-3 B1): RESOLVED. P5 now separates kernel and compute-bound tests (Wanda 1.54 to 1.63, Qin 1.3 to 1.7, prefill 27 per cent) from decode, says decode is byte-bound (28 per cent fewer bytes), carries the CUTLASS simulation caveat, calls the Wanda 1.24 not a test, and the Answer in brief, proposition 5, Summary and closing section agree with it.
2. Ceiling and 54 per cent (round-3 B2): RESOLVED. P2 states the embedding-table direction of error alongside the lower-bandwidth-variant direction, says the net is unsettled, and the Summary carries "uncertain in both directions". Reading the layer shapes remains undone and is honestly disclosed.

Round-3 cosmetic items 3 to 10 were also applied (checked in the text: "reported here", z of 2.39 for six, 1.6 and 3.7 wording, Trainium3 page discrepancy, points as unit, "within about 3 per cent per task", T1 premise/rank split, "assumed below nameplate").

## B. Fresh review: substantive

None found. New round-3 claims (kernel figures, Trainium3 632 against 671, 10.9, 11.8, 3.0 and 2.9 points, 195 to 352 times) follow from the cited rows; verdicts follow from evidence; the Summary repeats body claims only; T1 and T2 verdicts are consistent between the opening, Reading, closing section and Summary; no term is used in two senses that I found.

## C. Cosmetic

1. Length: my crude prose count is about 7,270 words (log: 6,496 narrow, 7,089 wide), at or just above the 7,000 ceiling on the wide metric. Confirm with the repository counter; Hansa fragment and Table 10.6 could lose a sentence each.
2. Summary, last sentence of paragraph two: "Chapters 9 and 15 carry the T0 case" is a pointer, not a claim sourced in the body. Acceptable; could be dropped.
3. Summary: "open as to its falsifier" is opaque; "open: no test that could refute it was run" is plainer.
4. Brief gap: quantisation-aware training is declared untreated in the opening (no source read). Disclosed, so not blocking; list in open_issues_10.md if not already.
5. Answer in brief: "8-bit within about 3 per cent per task" sits beside MT-Bench 5 per cent (Llama-2-70b, method mix not stated as 8-bit) in the counter-position. The two are different measurements; one clause saying so would pre-empt a reader.
6. Duplicate sources (AWQ) are `renumber_sources` work at the merge (open issues 15, 23).

## D. Checks passed

No em-dashes seen; no later volume cited; no anthropomorphism; tolerance arithmetic (109, 217, 3.7) recomputed; 83 per cent, 1.46, 1.33, 1.76 and 367 recomputed; claims graded no higher than ledger rows as far as read.
