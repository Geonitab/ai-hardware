# Critic review, Chapter 10, round 2

Chapter: `docs/10_numerical_formats.md` after revision round 1. Date: 2026-12-04. Judged against `research/QUALITY_RUBRIC.md` (30 items), the Chapter 10 brief (WRITING_PLAN section 2.1), `claims_10.md` (Slices A to F), `open_issues_10.md`, `open_issues_10_writer.md`, and the round-1 reports and log. The chapter was not edited. `bookengine` is not installed in this session, so no engine check was run. I recomputed Tables 10.3, the KV figures, the 54 per cent, 1.46, 1.33 and 43-fold figures, the 195 to 350 ratio, the practical-guide bounds (1.6, 3.7, 109, 218, 1.2, 3.3, 1.4 points) and the three YAML tolerances; they agree with the text.

Result: 6 SUBSTANTIVE (items 1 to 6), 15 COSMETIC (items 7 to 21). The chapter is not closeable.

## A. Round-1 SUBSTANTIVE objections: were they resolved?

Resolved: C2, C4, C5, C6, C8, C9, C10, C11, C12, C14, C16, C21, C22, C25, C27, C28 (checked against the text and the ledger rows).

Resolved badly or incompletely:

- **C1 (T1 verdict)**: the verdict was downgraded to "open" correctly, but the text now says "the one order reversal" (P2 Reading, Summary, "What this means"). That is false against Table 10.3 (see item 1).
- **C3 (P2 measured ratios)**: the measured 1.46 and 1.33 were added, but they are set against a bytes ratio of 2.0 that the preprint's own FP8 weight size does not support (see item 2).
- **C7 (energy)**: "per operation" was restored, but the Answer in brief and P3 still assert that no figure "exists" (see item 6).
- **C13 (like with like, exceptions)**: v5p and v6e were repaired and Trainium2 added, but the list of exceptions still omits the largest one in the table (see item 4).
- **C24 (11.8 against 1)**: the juxtaposition was removed from the Summary, but P4 states the 11.8 and 2.9 in per cent without the unit and omits the small-model losses from the same table (see item 5).
- **C31 (length)**: the log claims about 6,430 words. A count over prose only (tables, code, citations removed, headings, captions and alt text kept) gives about 6,920, at the 7,000 ceiling (item 17).
- **Fact-check A2 (Rubin per-GPU 35 PFLOPS)**: the figure is still cited to 1041 although fact-check A did not find it there (recorded in open issue 12, so rubric 12 is met), but the two Rubin ratios are not reconciled (item 8).

## B. New objections

**1. SUBSTANTIVE. Rubric 2, 21, 23. P2, Reading, last two sentences; Summary paragraph 2; "What this means", paragraph 2: "the one order reversal".**
Table 10.3 holds several rank reversals across precisions, not one. H200 at INT4 (133.0) is above B200 at FP8 (114.3) and at BF16 (57.1). H100 at FP8 (47.9) is above H200 at BF16 (34.3). H100 at INT4 (92.8) is above H200 at FP8 (68.6), B200 at BF16 (57.1) and H100 itself at FP8. The T1 verdict ("the tables rank the chips in the same order at every precision") is true only within a precision, and the text's "the one reversal" is a factual error in the step that carries the verdict. The conclusion (open) survives, and becomes clearer: reversals occur whenever an older chip runs a narrower format than a newer one, and all of them compare unequal, untested quality.
Remedy: say "within one precision the order is the same; across precisions an older chip at a narrower format passes a newer chip at a wider one (for example H200 INT4 above B200 FP8), always at unequal and unmeasured quality", in P2, the Summary and the closing section.

**2. SUBSTANTIVE. Rubric 4, 9, 23, 25. P2, "The ceiling is not a prediction"; proposition P2; Answer in brief; Summary paragraph 2: "1.33 to 1.46 times ... against a byte ratio of 2.0".**
Three problems with one comparison.
(a) The preprint's FP8 weights are 8.5 GiB for Llama 3.1 8B, which the chapter itself uses in the 367 tokens-per-second ceiling. Half of the BF16 weights of an 8B model (about 16 GB, 15 GiB, nominal) would be about 7.5 GiB. The difference is the embeddings and output head kept at 16 bits, which is the chapter's own `kept_higher` point. The weight-byte ratio of that measurement is therefore below 2.0 (about 1.76 on nominal counts; the BF16 GiB of the preprint's Table 5 is not in ledger C10-D24 and should be read). Setting 1.46 against 2.0 overstates the shortfall and is not like with like, in the section that argues for like-with-like.
(b) At batch 64 a ratio below the bytes ratio is expected, because the batch is not bytes-bound; it is not a finding that contradicts the ceiling, and the text does not say so.
(c) The proposition, the Answer in brief and the Summary state "less than the byte ratio at batch" and "1.33 to 1.46" without the scope that the Reading gives (one 8B model, one H100, one engine, single-author preprint, E5). The 70B ceilings of Table 10.3 are then qualified by an 8B measurement, where kept-higher tensors weigh more.
Remedy: read the BF16 weight size from the preprint and give the measured weight-byte ratio; state (b); put "one 8B model, E5" into the proposition and the Summary sentence; say that the 8B ratio is not carried to the 70B ceilings.

**3. SUBSTANTIVE. Rubric 3, 4, 23. P1, "Three observations", first paragraph: "The exceptions are Gaudi 3 ... and Trainium3 for 4-bit".**
Table 10.2 shows Trainium3 at 3.75 per chip (AWS: 4 per NeuronCore) for FP8 against BF16. That is the largest departure from "twice" in the table and goes the other way (more than double), yet the paragraph lists Trainium3 only for 4-bit and the Summary says only "not on Gaudi 3". A rival would say the exception list is incomplete and that the doubling rule is stated more cleanly than the table supports. (This is the same family of fault as round-1 item 13, now in the opposite direction.)
Remedy: add Trainium3 FP8 at 3.75 (and say the table does not show whether the BF16 and FP8 rows share a sparsity convention, if the page does not) to the exceptions; restate "doubling is a rule of some chips" with the three kinds of exception (below 2, about 2, above 2).

**4. SUBSTANTIVE. Rubric 4, 8, 23. P4, "For 4-bit weights and activations the recipe determines the result".**
(a) Units. The ledger (C10-C28, Table 1 of Liu et al.) gives 74.8 for BF16 and 71.9 for FlatQuant: a drop of 2.9 points, which is 3.9 per cent of the score, and the 11.8 is the paper's own "%↓" label. The chapter writes "lost 11.8 per cent of the average score ... 2.9 per cent", which reads as relative loss. State points or relative loss, and which.
(b) Selection. The same table (C10-C28) shows FlatQuant dropping the 1.5B and 7B models by more than 10 per cent, and plain MXFP4 taking the 1.5B model from 49.0 to 4.0. The chapter reports only the 32B result for the best method, which makes the best-recipe case look benign and omits the finding the source states ("not solved"). The Summary's "depend on the recipe" is then weaker than the source.
Remedy: carry the unit and the small-model result into the paragraph; say that the best recipe tried still lost more than 10 per cent on two of three sizes.

**5. SUBSTANTIVE. Rubric 1, 4, 16. Answer in brief ("No independent energy figure per operation exists for FP8, FP6 or FP4"); P3 proposition.**
"Exists" is an absence claim about the world. The evidence is a search of the sources read (open issue 6: none "from a peer-reviewed or independent source" found), and the chapter itself says audited system-level results were not examined. A rival can name a synthesised FP8 multiplier energy figure in the literature. The Table 10.4 caption ("No row gives ...") is correctly bounded; the Answer in brief and the proposition are not.
Remedy: "none was found in the sources read"; carry the same words into the Summary and the proposition.

**6. SUBSTANTIVE. Rubric 5, 21; brief of Chapter 10. Opening paragraph ("It bears on ... W1 Train"); brief item "post-training and quantisation-aware methods".**
After the cut of the training subsection the chapter has no section on W1 Train and no pointer to Chapter 13, yet its opening names W1 Train as a concern and the Summary does not mention it. Quantisation-aware training, which the brief names alongside post-training methods, appears nowhere (Table 10.5 has QLoRA, a fine-tuning method, and the scaling-law fit). The chapter states no scope sentence for what it leaves out (training precision, QAT, activation functions and accumulator widths).
Remedy: one scope sentence in the opening or after the propositions: training precision is Chapter 13's, quantisation-aware training is not covered and why (no source read), accumulators are not covered; remove W1 Train from the opening or give it a pointer.

**7. COSMETIC (verdict wording). Rubric 21. Summary, paragraph 1: "T2 ... is supported as a method claim and not tested against its falsifier."**
"Supported" and "not tested against its falsifier" sit uneasily in one verdict. The 6.3 against 3.2 case is a sparsity-convention confound, and only the 5.58-fold MLPerf figure concerns precision. A consistent label would be "open as to the falsifier; the premise (precision is a confounding term) is supported". Does not change a conclusion, so cosmetic.

**8. COSMETIC. Rubric 25. P1, "Headline figures", Rubin sentence.**
The text gives 1.43 (50 over 35 per GPU, page 1041) and 1.48 (400 over 270 system figures, page 1027). 270 over 8 is 33.75, not 35, so the two pages disagree on the training row, which neither the text nor the caption says. Add one clause: the per-GPU figure on 1041 (35) differs from one eighth of the system figure on 1027 (33.75) and the pages do not explain it.

**9. COSMETIC. Rubric 17, 21. Opening paragraph: "bears on T0, because precision is one way the binding constraint moves from arithmetic towards memory."**
This is the book's thesis stated as a reason, with no proposition or section behind it (FP8 doubling the arithmetic rate while bandwidth is unchanged would be the argument, and the chapter does not make it). The Summary says only "touched". Reword to "bears on T0 only in that rates and bytes change together, which the chapter does not test".

**10. COSMETIC. Rubric 27. Table 10.6, Mode 1 row: "decode-bound at small batch, so weight bytes dominate".**
A hosted conversational service runs large continuous batches, and P2 has just shown that at batch the weight-byte route is weaker and sharing across streams matters. Say "for a self-hosted, lightly loaded deployment" or "at small batch; at production batch, see P2". Mode 0: "the deployer cannot run the test" is an assertion; a black-box test of outputs is possible. Say "cannot run it on the model internals".

**11. COSMETIC. Rubric 26, 27. P6 step 5 and the defaults (flip rate 5 and 3 per cent).**
The chapter cites flips of up to 13.6 per cent for 0 to 2 per cent accuracy change (Dutta et al.). The default flip caps (5 and 3 per cent) are below that, so a 4-bit candidate may fail the cap by construction; the text does not say where 5 per cent comes from. State that the cap should be set from the reference-against-reference noise floor and that the cited range exceeds the default.

**12. COSMETIC. Rubric 3. P4, Kumar and Kurtic.**
Kumar's warning (loss dominant below about 5 bits for over-trained models) is set beside Kurtic's finding that 4-bit weight-only is competitive on Llama 3.1, which is itself heavily over-trained. The chapter calls the former "a warning, not a result" but does not say that the direct measurement outweighs the extrapolation for weight-only 4-bit. A quantisation researcher will ask which governs.

**13. COSMETIC. Rubric 23. P3, third limit: "The two bound the answer".**
Dally's 77 and 87 per cent exclude off-chip memory; the 195 to 350 ratio is HBM I/O against a BF16 multiply-add. They measure different boundaries and do not bound one quantity. Say "the two sit on either side of the answer for different boundaries".

**14. COSMETIC. Rubric 10. P3, first limit: Sze et al.**
Sze et al. reproduce Horowitz's 45 nm figures; the 18.5 ratio is the same evidence as the Horowitz row, not a second source. Say so.

**15. COSMETIC. Rubric 4, 11. Table 10.3 inputs (H200).**
Open issues record that the H200 page carries "Preliminary specifications". The chapter does not say so, and the H200 column carries a conclusion (BF16 leaves no room).

**16. COSMETIC. Rubric 25. P2, 4-bit ceilings.**
The INT4 and NVFP4 ceilings carry no measured fraction of ceiling (the only measured fraction, 54 per cent, is for FP8 on an 8B model), and dequantisation cost is named in P1 but not in P2. Add "the 4-bit ceilings have no measured counterpart in the evidence".

**17. COSMETIC. Rubric 28. Length.**
Prose count about 6,920 words by my method (tables, code and citations removed), against the log's 6,430. Confirm with the repository's counter. Candidates to cut if over: the KV-cache paragraph and the Hansa and Nordvik narrative sentences that repeat the guide.

**18. COSMETIC. Rubric 6. P2, "KV cache" paragraph.**
Still carries the formula, the 320 KiB figure and three derived ceilings; Chapter 9 owns KV sizing. One precision effect at one context would do.

**19. COSMETIC. Rubric 30. Figure 10.1.**
Within limits (8 boxes, labels short; PNG now present). It places the speed measurement before the quality test, so a candidate that fails quality has already cost an engine run; the guide's order is cheaper first. It largely repeats the guide's steps. Reorder or note that the order is by evidence type, not by cost.

**20. COSMETIC. Rubric 13, 15. Sources entries 18 and 40.**
AWQ appears twice (1022 and 1063). Merge in `renumber_sources` before the merge to `main`; open issue 15 already records it.

**21. COSMETIC. Rubric 29. Table 10.4, Qualcomm row.**
Grade E5 and "at least 50 per cent less efficient" are fine; the row sits in a table headed "energy per operation" but gives a relative area and energy estimate from gate counts. Label the column "what it reports (relative, not measured)".

## Checks passed in this round

No em-dashes. No later volume of the series referred to. No anthropomorphism found ("determines" for the recipe is acceptable). The AI Act statements match Slice E (Articles 3(23), 13(3), 15(1) and (3), 16, 25(1)(b), 26(1) and (5), 43(4), Annex IV 1(e), 2(b), 2(g), Annex XI 2(d) and 2(e)). Future statements are labelled (P3109, MI455X, Omnibus dates *expected*; prEN 18229-2 *speculation*; EN 18286 *observable*). Conclusions are confined to the closing section and Summary. The Summary adds no claim absent from the body except the wording noted in items 2 and 7. The practical-guide arithmetic and the three YAML records are mutually consistent. No ledger-less claims were found beyond the Rubin per-GPU figure (item 8) and the Mode table assertions (item 10).
