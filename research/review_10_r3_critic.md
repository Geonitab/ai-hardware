# Critic review, Chapter 10, round 3

Chapter: `docs/10_numerical_formats.md` after revision round 2. Date: 2026-12-04. Judged against `research/QUALITY_RUBRIC.md` (30 items), the Chapter 10 brief (WRITING_PLAN 2.1), `claims_10.md` (Slices A to G), `open_issues_10.md`, `open_issues_10_writer.md`, `review_10_r2_critic.md` and `revision_log_10_r2.md`. The chapter was not edited. `bookengine` was not run. I recomputed Table 10.3, the KV figures (42.5, 52.5, 97.2), the 367, 54 per cent, 1.46, 1.33, 1.76, 83 per cent, 43-fold figures, the 109, 217, 407, 814 and the YAML bounds; they agree with the text.

Result: 2 SUBSTANTIVE (items 1 and 2), 10 COSMETIC (items 3 to 12). The chapter is not yet closeable under the stop rule; both substantive items are small, local repairs.

## A. Round-2 SUBSTANTIVE objections: were they resolved?

Resolved in the text and the ledger: C1 (reversals now stated correctly, in P2, Summary and closing section), C2 (1.76, batch-64 reasoning, "one 8B model, E5" scope; see new item 2 for a residue), C3 (Trainium3 above two), C5 ("none was found in the sources read" in Answer in brief, P3, Summary), C6 (scope sentence), plus C7 to C16, C18 and C21 as logged. The Rubin 33.75 against 35 is stated.

Partly resolved: C4. The units are now points for the 32B figures, but the ">10 per cent ... in the source's own unit" for the 1.5B and 7B models is set beside "2.9 points" without saying whether the two are the same unit (item 7, cosmetic, since the conclusion "not solved" holds in either unit).

## B. New objections

**1. SUBSTANTIVE. Rubric 2, 4, 23. P5; Answer in brief ("in the one end-to-end measurement found"); Summary; "What this means" ("so the entry carries the dense figure (on the P5 evidence)").**
The step from the evidence to "realised less than its datasheet factor" is not like with like, and the strongest like-with-like evidence in the ledger is left out.
(a) The chapter itself says the "2" is a bound on the matrix instruction, then sets it against decode gains (18 and 16 per cent) and an end-to-end latency gain (Wanda 1.24 times). Decode is bandwidth-bound; a 2:4 format cuts bytes by 28 per cent (Qin), so a decode gain near two was never what the datasheet promised. Only the prefill figure (27 per cent, compute-bound, E5) and kernel-level figures test the factor of two.
(b) Ledger rows C10-D21 (Wanda per-layer 2:4 speed-ups of 1.54 to 1.63 times for LLaMA-65B at batch 1) and C10-D23 (Qin: 2:4 speeds up linear layers by 1.3 to 1.7 times depending on GPU) are the direct tests of the factor of two and appear nowhere in P5.
(c) Ledger C10-D20 limits are not carried: the Wanda 1.24 is a latency figure whose kernel is a CUTLASS "simulation analysis", not a production serving stack. The chapter calls it "measured" and the Summary counts it as "one E2 measurement".
(d) The Answer in brief says "the one end-to-end measurement found", while P5 and the Summary name two (A6000 latency; H100 preprint). The Answer in brief and the Summary disagree with P5.
(e) The closing section's "so the entry carries the dense figure (on the P5 evidence)" does not follow from P5 as it stands; the case for the dense figure rests on P1 (conventions differ) and on the 27 per cent prefill gain.
Remedy: restate P5 as "kernel and prefill gains of 1.3 to 1.7 times (Wanda per layer, Qin linear layers) and 27 per cent end-to-end prefill sit below the factor of two; decode gains are not a test of it because decode is bound by bytes"; add the simulation caveat to the Wanda figure; make the Answer in brief and the Summary say "two end-to-end measurements, neither on current data-centre hardware with a production kernel except the one preprint"; cite P1 and P5 together for the dense-figure rule.

**2. SUBSTANTIVE. Rubric 4, 25, 26. P2, "The ceiling is not a prediction"; Summary ("54 per cent"; "83 per cent" of the weight-byte ratio).**
The ceiling of 367 tokens per second and the 54 per cent divide all 8.5 GiB of reported weight memory into the bandwidth. The preprint's reported weight memory (ledger C10-G03) is what vLLM reports after loading and includes the BF16 embeddings and head. The chapter itself attributes the 1.76 byte ratio to those tensors. But the input embedding table is looked up by row, not streamed, at each token; only the output head is read in full. For Llama 3.1 8B (untied, vocabulary of about 128 thousand, model dimension 4,096, which is the book's own architectural knowledge here and is not in the ledger) the table is about 1 GiB of the BF16-kept tensors, so the bytes read per token are about 7.5 GiB at FP8 and 14 GiB at BF16. The ceiling then rises to about 416, the measured fraction falls to about 48 per cent, and the read-byte ratio is about 1.87, so the 83 per cent of the byte ratio is about 78 per cent. None of this reverses a conclusion, but the chapter presents 54 per cent and 83 per cent as the result and the "lower-bandwidth variant" is the only direction of error it names. The error runs the other way as well, and a hardware reviewer will find it first.
Remedy: add one clause: the ceiling counts all reported weight memory, including the input embedding table that a decode step only indexes, so it is a lower ceiling and 54 per cent is an upper estimate of the fraction; read the layer shapes of the model from the model card (needs a ledger row) or state the fraction as "at most 54 per cent". Carry "at most" to the Summary.

**3. COSMETIC. Rubric 29. Answer in brief, first sentence: "measured here only for one 8B model on one H100".**
The chapter reports a preprint's measurement; it measured nothing. Say "reported here from one 8B model on one H100 (E5)".

**4. COSMETIC. Rubric 26. Practical guide step 5 and the Hansa fragment.**
Step 5 says z is 2.33 "for up to five slices". The Hansa fragment lists five named slices and a placeholder for each other production language, so at least six, yet uses z of 2.33. Either raise z for six or more slices (about 2.39 for six) or say the fragment holds five until the languages are named.

**5. COSMETIC. Rubric 26. Step 5: "With f of 5 per cent and 200 items the term is 1.6 points, so at z of 2.33 such a slice cannot show a degradation inside 3.7 points".**
1.6 is sqrt(f/n); the term z × sqrt(f/n) is 3.7. Say "one standard error is 1.6 points, and the term at z of 2.33 is 3.7".

**6. COSMETIC. Rubric 4, 25. Table 10.2, Trainium3 row.**
Ledger C10-A46 gives per-core BF16 79 and MXFP8 315 TFLOPS (ratio 3.99); eight cores give 632 for BF16, whereas the chip table gives 671 (C10-B31). The 3.75 may therefore be a discrepancy between two AWS pages rather than a property of the chip. Say so in the row note, next to the sparsity-convention caveat.

**7. COSMETIC. Rubric 23. P4 ("the same method dropped the 1.5B and 7B models by more than 10 per cent, in the source's own unit") and Summary ("losing more than 10 per cent on two of three model sizes").**
The 32B figures are in points; the ">10 per cent" sits next to them with an unstated unit. If the source's unit is the same as the 2.9, write points; if relative, say so and give the relative 32B figure (3.9 per cent).

**8. COSMETIC. Rubric 4, 23. Answer in brief and Summary: "near lossless at 8 bits".**
The chapter's own evidence includes INT8 W8A8 at 97.3 per cent recovery on a harder suite (70B), 1 to 3 per cent losses per task, MT-Bench falling 5 per cent for Llama-2-70b, and Meta's corrupted responses. "Near lossless" is defined only by the qualifier "within the families tested under tuned recipes". State the threshold ("within about 3 per cent") or say "small loss at 8 bits, none detected on averages".

**9. COSMETIC. Rubric 21. Opening paragraph: "T1 (fit beats rank, so a chip's standing depends on the precision it runs at)".**
That is the premise of T1, which Table 10.3 supports; the Reading then says the dependence "is not the same as fit beating rank". Give T1 the verdict form used for T2: premise supported, rank claim open.

**10. COSMETIC. Rubric 8, 25. P2 Reading: "with usable memory below nameplate".**
No ledger row. The H200 BF16 "no room" conclusion rests on a 1 GB margin and this unsourced sentence. Cite a source or say "assumed".

**11. COSMETIC. Rubric 28. Length.**
My count over prose (code, tables, citations removed) is about 6,720 words excluding headings and captions and about 7,230 including them, against the 4,500 to 7,000 range. The log's 6,486 (narrow) and 7,207 (wide) agree with the wide figure, which is above the ceiling. Confirm with the repository's counter. Candidates to cut: the second half of the Hansa paragraph (the arithmetic repeats the guide) and the P1 paragraph on INT4 reallocation.

**12. COSMETIC. Rubric 13, 15. Sources 18 and 40 (AWQ); the Sources list in general.**
Duplicates remain (open issues 15 and 23). They are `renumber_sources` work before merging to `main`, and no text objection remains.

## C. Checks passed in this round

No em-dashes. No later volume referred to. No anthropomorphism. The diagram PNG is newer than its source. The AI Act statements match Slice E; dates and standards carry the three labels; conclusions are confined to the closing section and Summary; the Summary adds no claim absent from the body. Arithmetic recomputed throughout. No ledger-less numeric claim found except the "usable memory" clause (item 10).
