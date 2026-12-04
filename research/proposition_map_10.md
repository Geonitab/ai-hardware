# Proposition map, Chapter 10 (Numerical formats, quantisation and sparsity), revision 2

As of 2026-12-04. Ledger IDs are those of `research/claims_10.md` (slices A to G). "Supports" lists the ledger rows cited in the sections that argue the proposition; "weakens or limits" lists the rows that bound it and how the chapter treats them. Slice F rows (revision 1) are taken from the fact-check reports.

## P1. Precision is a hardware feature fixed in silicon
Supports: C10-A01, C10-A02, C10-A03, C10-A07 to A14, C10-A20, C10-A27, C10-A42, C10-A46, C10-A55, C10-A66, C10-B04, C10-B07, C10-B11, C10-B15, C10-B16, C10-B17, C10-B24 to B28, C10-B30, C10-B31, C10-B33, C10-B36, C10-B40, C10-F02, C10-F03, C10-F04, C10-F06, C10-F07, C10-G01, C10-G02.
Weakens or limits: the doubling rule holds on the current parts of several vendors, so "not a law" rests on exceptions in three directions: Gaudi 3 below two (B33), Trainium3 for 4-bit at 1.0 (A46, F03) and Trainium3 MXFP8 above two at 3.75 per chip (B31, F03; the 2,517 equals the sparse BF16 figure, so a mixed convention is possible); TPU v5p has no native FP8 (B28) and v6e is not stated (B28). Rubin FP8 row is a training row (B16): no inference ratio derived. B40 and F04: peaks are not sustained. F06: the 5.58x is a consortium summary (E2). Rubin 1.43 against 1.48 (B16, F02): both conditional on the rows differing only in sparsity.

## P2. In decode, precision pays through bytes, less than the byte ratio at batch
Supports: C10-A10, C10-A40, C10-B09, C10-D12, C10-D13, C10-D24, C10-D25, C10-G03, C10-D47 to D49, C10-D52, C10-L01, C10-F01, C10-C43 (prefill).
Weakens or limits: D24, D25 and G03 (measured FP8 over BF16 1.46x at batch 1 and 1.33x at batch 64 against a weight-byte ratio of 15.0/8.5 = 1.76, the BF16 embeddings and head being included in the weight memory; batch 1 reaches 0.825 of that ratio; one 8B model, E5; not carried to the 70B ceilings); D24 (54 per cent of the ceiling); C10-F01 and D52 (large batch and long context shift the limit to the KV cache); D13 (B200 per-GPU figures derived); no ledger row for the exact Llama 3.1 70B parameter count (nominal 70 billion used and stated); C10-C43 (prefill gain up to 50 per cent is a builder's report against a different baseline) and the absence of a BF16 prefill row in D24: the W2 Prefill half is not measured.

## P3. The energy evidence stops short of the claim usually made (no FP8, FP6 or FP4 figure per operation was found in the sources read)
Supports: C10-G05, C10-A43, C10-A57, C10-A58, C10-A60 to A64, C10-A65.
Weakens or limits: A64 (Qualcomm gate counts, E5); A65 (77 and 87 per cent of tensor-instruction energy is arithmetic, set against the 195 to 352 times fetch ratio from A61 and A62, which mixes scopes); A57 and A58 (values read by eye); D24 (batch-64 aggregate used for the reuse argument). Audited system-level energy-per-token results were not searched (open_issues_10_writer.md).

## P4. Quality evidence: small loss at 8 bits (within about 3 per cent per task) within the tested families, small loss at 4-bit weight-only, recipe-dependent at W4A4; the average hides failures
Supports: C10-A38, C10-A39, C10-C01 to C10-C06, C10-C08, C10-C10 to C10-C20, C10-C21, C10-C26, C10-C28, C10-C30 to C10-C37, C10-C38, C10-C44, C10-C46 to C10-C49, C10-C51 to C10-C56, C10-F05, C10-B38, C10-D47.
Weakens or limits (counter-position): C10-C20 (one family, tuned recipes, authors' affiliation), C10-C22 and C10-C23 (96.1 to 97.4 per cent cells; GPQA and MuSR near random belongs to the Llama-3.1-Instruct results, not to the R1-Distill table; AIME24 intervals larger than the gap), C10-C25 (Kurtic did not quantise the KV cache; no multilingual), C10-C28 (Liu's KV is bundled; plain MXFP4; 11.8 and 2.9 are points; FlatQuant lost 10.9 and 11.8 points on the 1.5B and 7B models (C10-H01), plain MXFP4 took the 1.5B from 49.0 to 4.0), C10-C30 to C10-C37 (flips, languages, long context), C10-C44, C10-C45 (Meta), C10-C48 (NVFP4 code scores lower), C10-C51 to C10-C55 and C10-F05 (permissive gate; audits at most two submissions per round; audit guidelines not read; no claim about gaming), C10-C56 (the +/- 3 points belongs to the RAG workload). No KV-cache-only quality row exists.

## P5. Structured sparsity realised less than its datasheet factor
Supports: C10-B30, C10-D01, C10-D02, C10-D03, C10-D07, C10-D16, C10-D17, C10-D20, C10-D21, C10-D22 to D26, C10-I01 (INT8 H100 kernel 2.39x, the exception to 'below two').
Weakens or limits: D01, D02, D07 (vendor's own 2x and nearly 2x); D23, D24 (prefill +27 per cent, decode +16 to +18 per cent, 28 per cent fewer bytes; E5; different checkpoint); D25 (BF16 path slower); D26 (retraining restores perplexity before reasoning); D20 and D21 (A6000, CUTLASS simulation, E2; D20's 1.24x latency is not a test of the factor); decode gains are bound by bytes and do not test it. C10-D28 (the vLLM pull request, relayed, HTTP 403) is no longer used: cut in revision 1. No E1 measurement found.

## P6. Law reaches precision only indirectly
Supports: C10-D30 to D38, C10-D42 to D45, C10-E01 to E13, C10-F08.
Weakens or limits: E13 (the search covers the articles and annexes of the consolidated text, which has no recitals, and the as-adopted text gave the same result; not delegated acts, guidelines, standards or codes of practice); E01 to E03 (the Act does not say whether a precision change is a substantial modification: the book's reading); E11 (Article 43 date not stated); E10 (Annex XI items 2(d) and 2(e)); E12 (two causes of the postponement); F08 (a publisher's listing, not a CEN schedule; adoption labelled speculation). Dates are *expected* (D42, E11, E12) or *observable* (D44).

## P7. The ledger must carry precision and quality (the chapter's own conclusion; no new ledger rows)
Rests on: C10-F06 and C10-B36 (the 5.58x is not decomposable; both live, E2), P1, P2 and P4; the term extends Chapter 2's precision term and states model-level average bits and tensors kept higher (C10-A39, A40).

## Facts taken from open issues, not from a ledger row
None remain in the chapter: the Williams and Pope facts are C10-L01, L02 and F01; the AI Act search is C10-E13.

## Every ledger ID cited in the chapter
C10-A01, A02, A03, A07 to A14, H01, I01, I02, A20, A27, A38 to A40, A42, A43, A46, A55, A57, A58, A60 to A66, B04, B07, B09, B11, B15 to B17, B24 to B28, B30, B31, I02 (derived 632 against 671), B33, B36, B38, B40, C01 to C06, C08, C10 to C23, C26, C28, H01, C30 to C37, C38, C43 to C49, C51 to C56, D01 to D03, D07, D12, D13, D16, D17, D20, D21, D22 to D26, D30 to D38, D42 to D45, D47 to D49, D52, E01 to E13, F01 to F08, G01 to G05, L01.
