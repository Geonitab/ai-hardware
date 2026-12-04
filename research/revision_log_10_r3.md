# Revision log, Chapter 10, round 3 (2026-12-04)

Reports: C = critic, A = fact-check A, B = fact-check B, I = IT architect. Prose: 6,496 words by the narrow body-paragraph metric (7,089 wide); material was cut before and after additions. Ledger rows touched: C10-F02, B36, B37, C28, new C10-H01.

| Report # | Disposition | Change or reason |
|---|---|---|
| C1 | FIXED | P5 rewritten: kernel gains (Wanda 1.54 to 1.63, D21; Qin 1.3 to 1.7, D23) and prefill 27 per cent test the factor; decode gains do not, because decode is bound by bytes; CUTLASS simulation caveat on Wanda; Answer in brief, proposition 5 and Summary agree; dense-figure rule cites P1 and P5. |
| C2 | FIXED | Ceiling clause: embedding table is indexed, not streamed, so 54 per cent is uncertain in both directions; 83 per cent called the reported-weight-byte ratio; Summary "about 54 per cent (uncertain in both directions)". Layer shapes not read (no ledger row). |
| C3 | FIXED | "reported here from one 8B model". |
| C4 | FIXED | Step 5 says z is 2.39 for six; Hansa paragraph says five slices at 2.33, a sixth raises it to 2.39. |
| C5 | FIXED | "one standard error is 1.6 points and the term at z of 2.33 is 3.7". |
| C6 | FIXED | Trainium3 row text: per-NeuronCore 79 and 315 give 632 for eight cores, not 671; may be a page discrepancy. |
| C7 | FIXED | Points throughout; 10.9 and 11.8 (1.5B, 7B) and 3.0 (14B) per Table 1 (C10-H01). |
| C8 | FIXED | "Near lossless" replaced by "within about 3 per cent per task" (Answer in brief, P4, Reading, Summary). |
| C9 | FIXED | T1 in the opening: premise supported, rank claim open. |
| C10 | FIXED | "assumed below nameplate". |
| C11 | FIXED | Cut to 6,496 narrow words (Hansa arithmetic, INT4 sentence, Meta MFU, Summary clause, others). |
| C12 | REJECTED | AWQ duplicates are `renumber_sources` work at the merge (open issue 15, 23). |
| A1 | FIXED | "energy-efficiency gain per token, up to 25 and 50 times, vendor-reported (E4)" in P3 and Table 10.4. |
| A2 | FIXED | 45 nm attributed to Horowitz (1016); Sze gives the 18.5 times only. |
| A3 | FIXED | Trainium3 4-bit sentence: conversion cited to 1030; "saves storage and bandwidth but not arithmetic" marked as the book's inference; 1029's different wording noted. |
| A4 | FIXED | "its headline run is one 12B model". |
| A-unv | FIXED | TF32 in the A100 cell now also cites 1012. 1081 venue and 1014 chart values stay in the open issues. |
| B1 | FIXED | "two of four" in Answer in brief and Summary; C10-C28 states four sizes. |
| B2 | FIXED | "about 195 to 352 times" (351.6); proposition map updated. |
| B3 | FIXED | C10-F02 and C10-B36 no longer marked SUPERSEDED; each states that it is a live row and where the companion row is. |
| B4 | FIXED | C10-B37 graded E4 with the per-source rule; not used in the chapter. |
| I1 | FIXED | 62.9 dropped (it is the 8B R1-Distill average, C10-C23); text gives 11.8 and 2.9 points and 71.9 against 74.8 (74.8 less 71.9 is 2.9); C10-H01 added from the fact-checker's reading of Table 1. |
