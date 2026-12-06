# Revision log, Chapter 10, round 2 (2026-12-04)

Dispositions: FIXED, REJECTED, CUT. Reports: C = critic (items 1 to 21), A = fact-check A (1 to 7), B = fact-check B (1 to 10), I = IT architect (findings numbered as in the report). New ledger rows: Slice G (C10-G01 to G05); rows corrected in place or marked SUPERSEDED: C10-F02, B04, A10, B36, C56, B28, E13. Prose: 6,486 words (narrow method: body prose, no headings, captions, box or tables); 7,207 by the wide method. Prose was cut before material was added.

## Critic

| # | Disposition | Change or reason |
|---|---|---|
| C1 | FIXED | "One reversal" removed everywhere. Reading, closing section and Summary now say: within one precision the order is the same; across precisions an older chip at a narrower format passes a newer chip at a wider one (H200 INT4 above B200 FP8; H100 INT4 above H200 FP8), at unequal, unmeasured quality. |
| C2 | FIXED | Qin Table 5 read: BF16 weights 15.0 GiB, FP8 8.5 GiB, ratio 1.76 (embeddings and head in BF16; C10-G03). Batch 1 reaches about 83 per cent of it; batch 64 below the ratio is expected and not a contradiction; scope "one 8B model, E5" in the proposition, Answer in brief, Summary; not carried to the 70B ceilings; lower-bandwidth clause added. |
| C3 | FIXED | Exceptions now run three ways; Trainium3 MXFP8 3.75 per chip is listed as above two, with the note that 2,517 equals the sparse BF16 figure and the page does not say whether conventions mix. Summary states below and above two. |
| C4 | FIXED | Liu: 11.8 and 2.9 are points (74.8, 62.9, 71.9); FlatQuant lost more than 10 per cent on the 1.5B and 7B models (source's unit); plain MXFP4 took the 1.5B from 49.0 to 4.0; Answer in brief and Summary say so. |
| C5 | FIXED | "None was found in the sources read" in Answer in brief, P3, Summary. |
| C6 | FIXED | Scope sentence in the opening: W1 Train is Chapter 13's; quantisation-aware training not treated (no source read); accumulator widths not covered; "and on W1 Train" removed. |
| C7 | FIXED | Summary: T2 "open as to its falsifier; premise supported". |
| C8 | FIXED | Rubin: 33.75 against 35 stated, pages do not explain. |
| C9 | FIXED | T0 reworded: "only in that rates and bytes change together, which it does not test". |
| C10 | FIXED | Mode 0 "cannot run the test on the model's internals, though it can test outputs"; Mode 1 "self-hosted, lightly loaded; at production batch see P2". |
| C11 | FIXED | Step 5 says the 5 per cent cap is the book's default, below Dutta's up to 13.6 per cent, and is to be set from the reference-against-reference flip rate. |
| C12 | FIXED | Sentence: the direct measurement (Kurtic) governs over the Kumar extrapolation for 4-bit weight-only on Llama 3.1 (the book's reading). |
| C13 | FIXED | "The two sit on either side of the answer for different boundaries". |
| C14 | FIXED | Sze row marked as Horowitz's evidence reproduced, not a second source (C10-G05). |
| C15 | FIXED | H200 "preliminary" in Table 10.2 (row and caption). |
| C16 | FIXED | "The 4-bit ceilings have no measured counterpart in the evidence and ignore dequantisation cost." |
| C17 | FIXED | Cut about 500 prose words net of additions (Summary, standards, KV, P1, P3, P5, Nordvik and Hansa, inputs, Plain 8-bit sentence). Count 6,486 narrow, 7,207 wide; the lead to confirm the counter. |
| C18 | FIXED | KV paragraph reduced to one H200 case, one B200 case and a pointer to Chapter 9. |
| C19 | FIXED | Caption: order is by type of evidence, not cost; step C reworded. PNG to be re-rendered by the lead. |
| C20 | REJECTED | AWQ duplicate (1022, 1063) is a `renumber_sources` task at the merge to `main` (open issue 15, 23); merging here would change the shared bibliography. |
| C21 | FIXED | Table 10.4 column header "What it reports (Qualcomm: relative, not measured)". |

## Fact-check A

| # | Disposition | Change or reason |
|---|---|---|
| A1 | FIXED | Rubin row: INT8 cited to 1027 (HGX NVL8), not 1041; ledger B04 corrected. |
| A2 | FIXED | Ledger rows C10-G01 and G02 added under Slice G for the 1041 per-GPU 50, 35, 17.5 and ratio 1.43. |
| A3 | FIXED | C10-F02 marked SUPERSEDED in part by G01; open issue 12 closed; B04 corrected. |
| A4 | FIXED | C10-A10 source field now names 1013 for the 4.5. |
| A5 | FIXED | "8-bit fixed-point multiply" with the 18.5 times. |
| A6 | FIXED | H200 "preliminary" disclosed in the Table 10.2 caption and row. |
| A7 | FIXED | B200 row reads "FP4" as the page does; NVFP4 appears on Rubin rows only. |

## Fact-check B

| # | Disposition | Change or reason |
|---|---|---|
| B1 | FIXED | Method statement now "articles and Annexes I to XIV of the consolidated text, repeated on the as-adopted Regulation (EU) 2024/1689 with the same result"; no recitals claimed; E13 corrected. The 395,327 count is flagged as not reproduced in E13. |
| B2 | FIXED | GPQA and MuSR remark attached to the Llama-3.1-Instruct results (smaller models show higher variance). |
| B3 | FIXED | Points, not per cent (see C4). |
| B4 | FIXED | "the 43 per cent being the 8,192-GPU run". |
| B5 | FIXED | "the performance gains, which they attribute to precision, accelerators and software together". |
| B6 | FIXED | C10-B36 corrected in place to E2, marked SUPERSEDED by C10-F06, with the gains-as-a-whole note. |
| B7 | FIXED | C10-C56 claim text corrected (points on a score of about 35 per cent). |
| B8 | FIXED | C10-B28 no longer says "only". |
| B9 | FIXED | Chapter says 109 minimum and 217 by default (twice the unrounded 108.6), formula and inputs shown; Appendix A.10.3 asserts 217 and, new, 407 and 814 for Hansa; the Hansa paragraph states 407 and 814 and that 800 gives a 1.4-point bound. |
| B10 | FIXED | "compliance with the Section 2 requirements, accuracy and robustness among them". |

## IT architect

| # | Disposition | Change or reason |
|---|---|---|
| I1 | FIXED | Hansa `agreed_by: service-owner`. |
| I2 | FIXED | `retest_on` in both fragments uses the template vocabulary (driver, kernel, inference_engine, model, calibration, precision, hardware_generation). |
| I3 | FIXED | Hansa `hard_task_class` slice (800 items) added. |
| I4 | FIXED | Lead-in: "omits the fields that equal or fill in Listing 10.2". |
| I5 | REJECTED | The reviewer states no fix is needed (overlap makes z of 2.33 conservative). |
| I6 | FIXED | A.10.4 B200 and B300 row: FP8/FP6 72 sparse and 36 dense (derived); FP16/BF16 36 sparse and 18 dense (derived); ratio 2.0 on either convention. |
| I7 | FIXED | Lower-bandwidth clause and the preprint's weight size added (see C2). |
| I10 | FIXED | Diagram step C: "Native rate, or bytes only? Datasheet, E3"; caption: a format without a native rate still acts through bytes. |
| I11 | REJECTED | Rectangles kept for all decision boxes: a presentation choice that does not change content, and the PNG is re-rendered by the lead. |
| I13 | FIXED | The Swedish held-out set and the notice duty are marked as scenario facts of this chapter; the profile file is not edited (lead's decision). |
| I-extra | FIXED | `table_10_4` renamed `context_cases` in A.10.1; `flip_rate` clause (observed in the test, assumed only sizes the slice) added to step 5. |
