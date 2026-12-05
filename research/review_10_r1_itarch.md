# Chapter 10 review, round 1: IT architecture (artefacts and arithmetic)

Scope: `docs/10_numerical_formats.md` (line numbers below), `research/appendix_a_10.md`, `research/tools_10.md`, `docs/images/diagram_10_numerical_formats.mmd`. Scratch work under /tmp/claude-0/s/091632450505/scratchpad/ (ext.py, blk_*.py). The chapter was not edited.

## Verdict

No blocking arithmetic error. 4 YAML and 2 Python blocks parse and run. Every table figure that can be recomputed from the chapter's own inputs matches. Main issues: one missing PNG, one fit conclusion that flips on the real parameter count, a tolerance in the Hansa fragment that the chapter's own power rule cannot resolve, and fragments that omit fields the guide requires.

## 1. Artefact validation

Blocks found: Python at lines 129 and appendix A.10.1; YAML at 260 (Listing 10.2), 328 (Nordvik), 347 (Hansa) and appendix A.10.2. There is no JSON block.

| Block | Result |
|---|---|
| Listing 10.1 (line 129) | Runs under `python3 -I`. Output: BF16 49.5 (spare 18.5), FP8 87.5, NVFP4 131.5 tok/s with kv_bits 8, context 131,072, 180 GB, 8 TB/s. |
| Appendix A.10.1 | Runs. Its four asserts pass (47.9, 203.2, `[131072, 42.9, 42.5, 21.5, 52.5]`, fraction 0.54). Tables 10.3 and 10.4 are reproduced cell for cell. |
| YAML x4 | All parse with PyYAML SafeLoader. No duplicate keys. `as_of: 2026-12-04` loads as a date, `date: null` as null (intended). |

Findings:

1. **Listing 10.1 does not reproduce any printed table value** (line 145 to 152, caption line 154). The caption says it is "the sizing function behind Tables 10.3 and 10.4", but `__main__` prints B200 rows at 131,072 tokens with an FP8 cache (49.5, 87.5, 131.5), a case no table shows. The prose at line 125 quotes 203.2 and 97.2 for B200 NVFP4 at weights-only and at BF16 cache. Fix: make `__main__` print the B200 NVFP4 pair that the text quotes (context 0, then context 131,072 with `kv_bits=16`, giving 203.2 and 97.2), or change the caption to "the function behind".

2. **`ledger_entry: TKL-NR-1001` sits in the generic template** (line 262, and appendix A.10.2). The template is neither organisation's record, so the Nordvik ID is used as a placeholder and the same ID then recurs in the Nordvik fragment. This is a reuse, not a collision. Fix: use `TKL-<NR|HM>-10SS` in Listing 10.2 and the appendix, and keep TKL-NR-1001 and TKL-HM-1001 only in the two fragments.

3. **Identifier format passes.** TKL-NR-1001 and TKL-HM-1001 follow TKL-{NR,HM}-NNSS with NN=10, SS=01, as `research/WRITING_PLAN.md` section 5 and `docs/EXAMPLE_ORGANISATIONS.md` ("Programmes and identifiers") require. No AIDR, HWD or SRD identifiers appear in the chapter, so the AIDR-1700 to 1799 ranges are untouched. Chapter 11 uses TKL-NR-1101 and TKL-HM-1101, so there is no clash. No later volume is referenced.

4. **Artefact against prose: decision and sign-off keys disagree.** Listing 10.2 (line 296) has `approved_by: service-owner`. Step 7 (line 255) says the validation function states pass or fail and "the owner signs". Appendix A.10.2 uses `signed_by: [validation-function, model-owner]` plus `approvers: [service-owner, compliance-officer]`. The Hansa fragment (line 360) has `approved_by: head-of-model-validation`. Fix: one vocabulary, for example `signed_by` (validator, owner) and `approved_by` (tolerance agreed by service owner), in all four blocks.

5. **Fragments omit fields the guide treats as required.** Step 1 (line 249) requires effective bits per element for weights, activations and KV cache. Listing 10.2 gives `effective_bits` for weights only; the appendix adds the KV cache; neither gives it for activations. Both fragments lack `owner`, `validator`, `as_of`, `calibration` and `repeats`. The Hansa fragment also lacks `retest_on`, though the prose (line 345) makes notice of "any change of format, engine or kernel" the point of its supplier terms. Fix: add `retest_on: [format, inference_engine, kernel]` to the Hansa fragment, `effective_bits` for activations and KV cache everywhere, and say in the lead-in that fragments omit unchanged fields.

6. **Nordvik slices do not meet Step 3.** Step 3 (line 251) requires a slice for the hardest task class and for any declared accuracy metric. The Nordvik fragment (line 338) lists swedish_case_text, swedish_citizen_questions and long_context_32k only. Fix: add `hard_task_class` and `declared_accuracy_metric`, or state why they are out of scope.

7. **Hansa tolerance is below the chapter's own resolution limit.** Step 5 (line 253) says a 200-item slice cannot resolve differences below about 3 points. Recomputed: sqrt(0.05 x 0.95 / 200) = 0.0154 (MATCH, 1.5 points), 2 SE = 3.1 points. The Hansa fragment sets `slice_score_delta_max: 0.02` and `flip_rate_max: 0.03`. For p = 0.03, n = 200, SE = 1.2 points and 2 SE = 2.4 points, both above the 2-point slice tolerance. Fix: state the Hansa slice size (at least about 500 items for a 2-point tolerance), or loosen the tolerance, or add a comment that the tolerance needs a larger slice.

8. **Slice sizes exceed the workload set.** Appendix A.10.2: slices sum to 300 + 4 x 200 = 1,100 against `workload_set.items: 1000`. Slices may overlap, but nothing says so. Fix: add "slices may overlap; items are counted per slice" or set `items: 1100`.

## 2. Arithmetic recomputation

Inputs in the chapter: 70e9 parameters, 80 layers, 8 KV heads, head dimension 128 (8,192 / 64); H100 80 GB and 3.35 TB/s; H200 141 GB and 4.8 TB/s; B200 180 GB and 8 TB/s (1,440 / 8 and 64 / 8). Spot-checks against `research/claims_10.md` for per-chip rates are in the last block.

### Bits per element and sizes

| Item | Chapter | Recomputed | Result |
|---|---|---|---|
| MX element + scale (d + 8/32) | MXFP8 8.25, MXFP6 6.25, MXFP4 4.25 | 8.25, 6.25, 4.25 | MATCH |
| NVFP4 (4 + 8/16) | 4.5 | 4.5 | MATCH |
| INT4 group 128 (4 + 16/128) | 4.125, "about 4.1" | 4.125 | MATCH |
| "6 and 12.5 per cent more" (line 37) | 6 and 12.5 | 6.25 and 12.5 | MATCH, rounded; write 6.25 |
| Footprint ratios 16/4.5 and 8/4.5 | "about 3.5" and "1.8" | 3.556 and 1.778 | MATCH |
| KV bytes per token, BF16 | 327,680 (320 KiB) | 327,680 | MATCH |
| OPT-13B 800 KB (line 115) | 800 KB | 2 x 40 x 5,120 x 2 = 819,200 B = 800 KiB | MATCH if KB means KiB |

### Table 10.3 (weights GB; ceiling tok/s; spare GB)

| Format | Weights | H100 | H200 | B200 | Result |
|---|---|---|---|---|---|
| BF16 | 140.0 | does not fit | 34.3 (1.0) | 57.1 (40.0) | MATCH all |
| FP8 | 70.0 | 47.9 (10.0) | 68.6 (71.0) | 114.3 (110.0) | MATCH all |
| INT4 g128 | 36.1 | 92.8 (43.9) | 133.0 (104.9) | 221.6 (143.9) | MATCH all |
| MXFP4 | 37.2 | not native | not native | 215.1 (142.8) | MATCH |
| NVFP4 | 39.4 | not native | not native | 203.2 (140.6) | MATCH |

Derived statements: FP8 to NVFP4 on B200 is 203.2 / 114.3 = 1.778 and 8 / 4.5 = 1.778 (MATCH, "1.78"). About 30,500 tokens in 10 GB (10e9 / 327,680 = 30,518; MATCH). H100 FP8 to INT4 lift 47.9 to 92.8 (MATCH).

### Table 10.4 (H200, FP8 weights, weights-only 68.6)

| Context | KV BF16 GB / tok/s | KV FP8 GB / tok/s | Result |
|---|---|---|---|
| 8,192 | 2.7 / 66.0 | 1.3 / 67.3 | MATCH |
| 32,768 | 10.7 / 59.5 | 5.4 / 63.7 | MATCH |
| 131,072 | 42.9 / 42.5 | 21.5 / 52.5 | MATCH |

Text at line 125: one BF16 sequence fits in 71.0 GB (42.9 < 71.0; MATCH). At FP8 three fit (71.0 / 21.5 = 3.30; MATCH). B200 NVFP4 with BF16 cache: 8,000 / (39.375 + 42.95) = 97.2 (MATCH); cache 42.9 exceeds weights 39.4 (MATCH).

### Measurement and ratios

| Item | Chapter | Recomputed | Result |
|---|---|---|---|
| Llama 3.1 8B FP8 ceiling | 367 tok/s | 3.35e12 / (8.5 x 2^30) = 367.05 | MATCH |
| Measured fraction (the 54 per cent figure) | 54 per cent | 198 / 367.05 = 0.539 | MATCH |
| Batch 64 aggregate / batch 1 | 43 times; 134 per stream | 8,556 / 198 = 43.2; 8,556 / 64 = 133.7 | MATCH |
| Weights 8.5 to 6.1 GiB, "28 per cent" | 28 | 1 - 6.1 / 8.5 = 28.2 | MATCH |
| H100 6.3 against 3.2 (line 87) | 6.3; 3.2 | 1,979 / 312 = 6.34; 989 / 312 = 3.17 | MATCH |
| Rubin 50 / 35 | 1.43 | 1.4286 | MATCH (see 12) |
| Trainium2 sparse 2,563 | 1.97 x FP8; 3.84 x BF16 | 2,563 / 1,299 = 1.973; 2,563 / 667 = 3.843 | MATCH (inputs from claims C10-B30, not printed in the chapter) |
| Energy: INT8 vs FP32 multiply | 18.5 times | 3.7 / 0.2 = 18.5 | MATCH |
| Energy: INT8 vs BF16 at 7 nm | 3.0 times | 0.210 / 0.070 = 3.00 | MATCH |
| Fetch of one BF16 weight | 62.5 to 112.5 pJ; 195 to 350 times | 250 / 4 and 450 / 4; 62.5 / 0.32 = 195.3, 112.5 / 0.32 = 351.6 | MATCH ("350" is 352 rounded down; write "about 195 to 350" as is) |
| Binomial SE, 200 items, 5 per cent | 1.5 points; about 3 points | 1.54; 3.08 | MATCH |

### Table 10.2 ratios (the chapter prints ratios, not the underlying figures; checked against `research/claims_10.md`)

| Chip | FP8 : BF16 | 4-bit : FP8 | Recomputed | Result |
|---|---|---|---|---|
| H100 | 2.0 | n/a | 3,958 / 1,979 = 2.00 | MATCH |
| A100 INT8 | 2.0 | n/a | 624 / 312 = 2.00; INT4 / INT8 = 2.00 | MATCH |
| B200 | 2.0 | 2.0 | 4.5 / 2.25; 9 / 4.5 | MATCH |
| B300 | 2.0 | 3.0 | FP4 dense 108 / FP8 dense 36 = 3.0 | MATCH |
| Rubin | 4.4 | 2.0 | 17.5 / 4 = 4.375; 35 / 17.5 = 2.0 | MATCH (4.375 rounds to 4.4) |
| MI355X | 2.0 | 2.0 | 5.0332 / 2.5166; 10.0663 / 5.0332 | MATCH |
| TPU v5p, v6e | 1.0 | none | 459 / 459; 918 / 918 | MATCH |
| Ironwood | 2.0 | none | 4,614 / 2,307 | MATCH |
| Trainium2 | 1.95 | none | 1,299 / 667 = 1.947 | MATCH |
| Trainium3 | 4 "as stated by AWS" | 1.0 | per core 315 / 79 = 3.99; per chip 2,517 / 671 = 3.75 | MISMATCH at chip level (see 11) |
| Gaudi 3 | 1.0 (Gaudi 2: 2.0) | none | 1,678 / 1,678; 865 / 432 = 2.0 | MATCH |

## 3. Findings on inputs and interpretation

9. **BF16 on H200 "leaves 1 GB" rests on the nominal 70 billion** (line 113, Table 10.3). The input says "70 billion nominal parameters". The published Llama 3.1 70B parameter count is about 70.6 billion (model card; not in the bibliography, verify before use). At 70.6 billion the BF16 weights are about 141.1 GB, which exceeds the H200's 141 GB, so the cell "34.3 (1.0)" would read "does not fit". Usable memory is also below nameplate. Fix: write "fits with about 1 GB to spare on the nominal count, and not at all on the actual count (about 70.6 billion)", cite a source for the count, or change the cell to "no room for a KV cache". The conclusion drawn ("no room for a KV cache") is safe either way.

10. **Input not cited and not marked as an assumption:** (a) H100 SXM against PCIe for the Qin measurement is flagged as an assumption, which is good; but the result is sensitive: at a PCIe-class 2.0 TB/s the same measurement is 90 per cent of the ceiling (recomputed 219 tok/s), against 54 per cent at 3.35. Add one sentence of sensitivity at line 127. (b) The 8.5 GiB weight size is cited to Qin and is not consistent with 8.03 billion parameters at one byte each (about 7.5 GiB); the preprint figure may include other tensors, so say that it is the preprint's figure. (c) "Pope: 2,048 tokens and batch 512" at line 93 is cited. (d) The Rubin and B300 FP4 and FP8 figures behind the ratios are cited only by source number; the chapter prints no inputs. Fix for (d): add the rate figures in an appendix table or a note, so the ratios are recomputable from the book.

11. **Trainium3 "4 as stated by AWS" (Table 10.2, line 76).** The per-core figures give 3.99, the per-chip figures 2,517 / 671 = 3.75. The cell is honest ("as stated"), but the caption says ratios are "the book's arithmetic". Fix: "4.0 per NeuronCore as stated by AWS; 3.75 on the chip figures".

12. **Rubin sparse/dense ratio (line 87, line 221).** 50 / 35 = 1.43 is arithmetically right, but the 50 is the NVFP4 inference row and the 35 the NVFP4 training row. A ratio between an inference row and a training row is a sparse/dense ratio only if nothing else differs between the rows. Fix: add "if the two rows differ only in the sparsity convention, which the page does not say".

13. **B300 reallocation sentence mixes conventions** (line 85). "INT8 at 3 POPS against 72 for the B200" compares figures whose convention the chapter itself says is sparse for Blackwell rows, in the same sentence as "dense FP4". Fix: mark the INT8 values "(per 8-GPU baseboard, as printed)" and state their convention or that it is not stated.

14. **Table 10.3 "not native" for H100 and H200 MXFP4 and NVFP4** conflicts with the Reading (line 113), which says software-dequantised 4-bit still lifts the H100 ceiling. By the same bytes logic an MXFP4 weight store on an H100 would give 3,350 / 37.2 = 90.1 tok/s (derived), but only if software dequantisation of MX formats exists on that chip, which no source in the chapter shows. Fix: change the cells to "no source" or "storage only, not sized".

15. **"native only on Ironwood" (line 83).** Google's quote covers v4 and v5p as emulated and Ironwood as native; it says nothing of v6e. Table 10.2 and the sentence group v6e with v5p. Fix: "emulated on v5p; v6e's table row equals its BF16 row; Google states native FP8 for Ironwood".

16. **Future statement already past** (line 87): "volume deployments of the announced MI455X are *expected* in the second half of 2026". On 2026-12-04 that half-year is almost over. Fix: "expected by AMD in the second half of 2026; not confirmed as shipped on 2026-12-04".

17. **Citation attribution** (line 85): the claim that the H100, H200, Blackwell and Rubin tables list no INT4 row cites [1032] (the A100 datasheet) a second time. Fix: cite [1026], [1036] and [1027] for the absence.

## 4. Diagram

`docs/images/diagram_10_numerical_formats.mmd` against `docs/DIAGRAM_STYLE_GUIDE.md`:

| Check | Result |
|---|---|
| Boxes at most 12 (10 preferred) | 8, PASS |
| Labels at most 7 words and 45 characters | Longest: "Ledger entry: precision and quality delta" (6 words, 41 characters), PASS |
| GEON classes | geon-primary, geon-accent, geon-highlight, geon-pattern, all valid, PASS |
| Layout `TB`, no edge labels, one level, width under 1,000 px | PASS |
| Matches caption and alt text | Caption says the first two effects are chip and memory properties and the third is measured; the colours (accent, accent, highlight) encode this, PASS |

18. **PNG missing.** `docs/images/diagram_10_numerical_formats.png` is not in the repository, only the `.mmd`; line 9 links the PNG. `check_mermaid_diagrams` will fail. Fix: `bookengine run check_mermaid_diagrams --write-missing` and commit both files.

19. **The diagram adds little the prose does not state.** Its structure (one choice, three effects, one entry) repeats the research question and P1, P2 and P7. What it adds is the pairing of each effect with its limiting term (W2 by operations, W3 by bytes, quality by an acceptance test) and the convergence into one entry. Gaps against the prose: it omits W1 Train, named in the first paragraph, and omits that activations act on the native rate while weights and KV cache act on bytes (the point of the closing section). Fix: add a W1 note to the caption or to node E, or relabel B as "Weights and activations: native rate" and C as "Weights and KV cache: bytes", staying within 45 characters.

## 5. Nordvik and Hansa against `docs/EXAMPLE_ORGANISATIONS.md`

Agreement (PASS): Nordvik has no data centre, uses a regional shared-services platform and a public cloud contract, has modest mixed demand with citizen-facing and case-handling assistants at W2 and W3, and is constrained by sovereignty of health and social-care records and public procurement. Hansa runs commercial cloud inside the Union and German colocation for a fixed-size inference estate, has a separate model validation function, and is constrained by DORA third-party risk, the AI Act obligations of Chapter 22 and cost per claim handled. Role titles "Head of model validation" and "Model validation function" exist in the profile. No prices are stated, and figures are marked illustrative. The identifiers follow section 5.

20. **New facts not in the profile.** The profile says new facts go into it in the same change. Facts introduced here: Nordvik's platform operator chooses the accelerator and states formats (line 326); Nordvik keeps a Swedish-language held-out set inside its boundary; a supplier proposes moving Hansa's colocation estate from FP8 to NVFP4 on a newer accelerator (line 345); Hansa writes a notice duty into supplier terms. Fix: add one line each to "In this book" in `docs/EXAMPLE_ORGANISATIONS.md`, or mark them "illustrative scenario of this chapter".

21. **Hansa language slices.** The profile has Hansa in seven countries with claims handling "across seven labour regimes", but the fragment tests only German slices (line 357), while Step 3 requires one slice per language in production. Fix: add the other production languages or a slice placeholder (`other_production_languages`), or state that only Germany is named in the book.

22. **Roles outside the profile.** `compliance-officer` (appendix) and `service-owner` are generic roles; Nordvik's profile names a data protection officer and legal counsel but no compliance officer. Low. Fix: in the appendix use "compliance function" for Nordvik, or leave as generic roles and say so.

## Priority

Fix before merge: 18 (PNG), 9 (fit on H200), 7 (Hansa tolerance), 1 (listing output), 4 and 5 (record vocabulary and fields), 20 (profile). The rest are wording and consistency fixes.
