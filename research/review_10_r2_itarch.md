# Chapter 10 review, round 2: IT architecture (artefacts and arithmetic)

Scope: `docs/10_numerical_formats.md` after revision round 1, `research/appendix_a_10.md`, `research/tools_10.md`, `docs/images/diagram_10_numerical_formats.mmd` and its PNG. Scratch work under /tmp/claude-0/s/091632450505/scratchpad/r2/. The chapter was not edited. `bookengine` is not installed in this session, so `bookengine test`, `check_mermaid_diagrams` and `validate_diagram_readability` were not run.

## Verdict

No blocking error. All 3 YAML records plus the appendix record parse, both Python blocks run, and every recomputed figure matches. Nine findings remain, all low or medium: three on record content (Hansa slice set, Hansa and Nordvik `retest_on`, Hansa `agreed_by`), two on the diagram, one on the decision-rule wording, and three on provenance and the profile.

## 1. Artefacts

Blocks: Python at line 120 (Listing 10.1) and in A.10.1 and A.10.3; YAML at 256 (Listing 10.2), 328 (Nordvik), 355 (Hansa) and A.10.2. No JSON block. Run with `python3 -I`; YAML with PyYAML SafeLoader.

| Block | Result |
|---|---|
| Listing 10.1 | Runs. Prints 114.3, 203.2, 97.2; the caption states exactly these. 114.3 and 203.2 are Table 10.3 cells (B200 FP8, NVFP4); 97.2 is the text figure at line 114. PASS |
| A.10.1 | Runs; reproduces Table 10.3 cell for cell and the H200 context cases (8,192: 2.7/66.0/1.3/67.3; 32,768: 10.7/59.5/5.4/63.7; 131,072: 42.9/42.5/21.5/52.5); asserts pass; 8B ceiling 367, fraction 0.54. PASS. The chapter no longer prints a Table 10.4 for KV (it is now the energy table) but the appendix function `table_10_4` still carries the old number; rename to avoid confusion with the chapter's Table 10.4 (energy). |
| A.10.3 | Runs, asserts pass. |
| YAML x4 | All parse; no duplicate keys; `date: null` loads as null; `as_of` loads as a date. |

Consistency across records:

| Key | Template (L256) | Nordvik | Hansa | Appendix | Result |
|---|---|---|---|---|---|
| `owner`, `validator` | model-owner, validation-function | omitted, said to equal the template | same | same | PASS |
| `tolerance.agreed_by` | service-owner | service-owner | head-of-model-validation | service-owner | MISMATCH (finding 1) |
| `decision.signed_by` | [validation-function, model-owner] | same | same | same | PASS (the Step 7 prose "it and the model owner sign" agrees) |
| `ledger_entry` | "TKL-<NR\|HM>-10SS" | TKL-NR-1001 | TKL-HM-1001 | placeholder | PASS; format TKL-{NR,HM}-NNSS with NN=10; no clash (Chapter 11 uses 1101); no AIDR, HWD or SRD identifiers in the chapter |
| effective bits for weights, activations, KV | all three | all three | all three | all three | PASS |
| `average_bits_all_parameters`, `kept_higher` | yes | yes | yes | yes | PASS |
| `retest_on` | 7 items | 3 items | 5 items | 7 items | see finding 2 |

Findings:

1. **Hansa `agreed_by: head-of-model-validation`** (line 375) contradicts the Roles paragraph (line 241: "The service owner agrees the tolerance") and the same key elsewhere. The Head of model validation is the validator's head, who in the book's own design should not also set the tolerance. Fix: `service-owner` (or the Chief claims officer's role) and keep the validation head in `validator`.
2. **`retest_on` narrower than Step 8** (line 252 requires re-test on every change of driver, kernel, engine, model version, calibration set, precision or hardware generation). Nordvik lists `[operator_engine_change, model_version, kv_cache_format]`, which also uses names not in the template vocabulary; Hansa omits calibration, precision and hardware_generation, although its trigger is a hardware and precision change. Fix: use the template vocabulary and add the missing items, or state in the lead-in that the fragments list only the triggers the scenario names.
3. **Hansa has no `hard_task_class` slice** (lines 368 to 373). Step 3 requires one; Nordvik has it. Add it, or say why it is out of scope.
4. **Lead-in omission list is short** (line 324): it names `as_of, owner, validator, calibration, repeats, results_ref`, but the fragments also omit `retest_interval_months`, `tolerance.fixed_on`, `workload_set.name` and `sha256`, `hardware.driver_runtime`, and (appendix only) `declared_in_instructions_for_use`. Say "the fields that equal or fill in Listing 10.2".
5. **Slice overlap not bounded.** Nordvik: five slices of 400 against 1,000 items; Hansa four of 800 against 2,000. The chapter says slices may overlap, which is acceptable, but the per-slice standard error then assumes each slice has its own items; with this much overlap the five tests are strongly dependent and z of 2.33 is conservative, not wrong. No fix needed; optional one clause.

Sizes against the rule (bound = z x sqrt(f / n), recomputed):

| Record | Bound | Tolerance | Result |
|---|---|---|---|
| Template headline: 1.645, f 0.05, n 1,000 | 1.16 points ("1.2") | 2 | MATCH, passes |
| Template slice: 2.33, 0.05, 250 | 3.30 ("3.3") | 5 | MATCH, passes |
| Nordvik slice: 2.33, 0.05, 400 | 2.61 | 4 | passes |
| Nordvik headline: 1.645, 0.05, 1,000 | 1.16 | 2 | passes |
| Hansa slice: 2.33, 0.03, 800 | 1.43 ("1.4") | 2 | MATCH, passes |
| Hansa headline: 1.645, 0.03, 2,000 | 0.64 | 1 | passes |
| Step 5 example: 2.33, 0.05, 200 | 3.68 ("3.7"); sqrt(0.05/200) = 1.58 ("1.6") | 5 | MATCH |

Sample-size and minimum-detectable-difference assumptions: z 1.645 (one-sided 95 per cent) and 2.33 (one-sided, Bonferroni for five slices, 0.05/5 = 0.01 gives 2.326) MATCH. The term sqrt(f/n) follows from a paired difference of two-sided flips with E[d²] = f, so SE = sqrt(f/n) when flips run in both directions; it is marked as the book's assumption. Minimum size z² f / T²: 2.33² x 0.05 / 0.05² = 108.6, rounded up to 109 (MATCH); the default "twice that" is 218 in the chapter (2 x 109) and 217 in A.10.3 (`round(2 x 108.58)`). Minor MISMATCH of 1; align A.10.3 to 218 or say "twice the rounded minimum". Wording point 6: the rule uses `flip_rate` as observed or as assumed? `flip_rate_max` is "compared as observed" and `assumed_flip_rate` is used for sizing; say in the rule line that `flip_rate` is the observed rate in the test and the assumed rate only plans the slice size.

## 2. Arithmetic recomputation

Inputs stated in the chapter: 70e9 nominal parameters, 80 layers, 8 KV heads, head dimension 128 (8,192/64, derived), H100 SXM 80 GB and 3.35 TB/s, H200 141 GB and 4.8 TB/s, B200 180 GB and 8 TB/s (derived from 1,440 GB and 64 TB/s per eight).

| Item | Chapter | Recomputed | Result |
|---|---|---|---|
| MX bits per element (d + 8/32) | 8.25, 6.25, 4.25 | same | MATCH |
| NVFP4 (4 + 8/16) | 4.5 | 4.5 | MATCH |
| INT4 g128 (4 + 16/128) | about 4.1; 4.125 | 4.125 | MATCH |
| Overhead of "4-bit" | 6.25 and 12.5 per cent | 6.25, 12.5 | MATCH |
| Footprint ratios | "16/4.5 = 3.6 and 8/4.5 = 1.8" | 3.556, 1.778 | MATCH (3.6 is rounded; NVIDIA's "about 3.5" is its own) |
| Weights GB: BF16, FP8, INT4, MXFP4, NVFP4 | 140.0, 70.0, 36.1, 37.2, 39.4 | 140, 70, 36.09, 37.19, 39.375 | MATCH |
| Table 10.3 ceilings and spare GB, all 11 sized cells | as printed | as in A.10.1 | MATCH |
| H200 BF16 spare | about 1 | 1.0 | MATCH; "does not fit" on a 70.6 B actual count is now covered by the nominal-count note and the 1.4 GB per cent sensitivity (1 per cent of 140 GB = 1.4) MATCH |
| FP8 to NVFP4 on B200 | 114.3 to 203.2, 1.78 | 1.778 = 8/4.5 | MATCH |
| H100 FP8 to INT4 | 47.9 to 92.8 | same | MATCH |
| KV bytes per token, BF16 | 327,680 (320 KiB) | 2 x 80 x 8 x 128 x 2 | MATCH |
| H200, FP8 weights, 131,072 tokens | BF16 cache 42.9 GB, 68.6 to 42.5; FP8 cache 21.5 GB, 52.5 | same | MATCH |
| B200 NVFP4, BF16 cache, 131,072 | cache 42.9 > weights 39.4; 203.2 to 97.2 | 8,000/(39.375 + 42.95) = 97.2 | MATCH |
| Llama 3.1 8B FP8 ceiling | 367 | 3.35e12/(8.5 x 2^30) = 367.05 | MATCH |
| Measured fraction | 54 per cent | 198/367.05 = 0.539 | MATCH |
| FP8 over BF16, batch 1 and 64 | 1.46, 1.33; bytes ratio 2.0 | 198/136 = 1.456; 8,556/6,424 = 1.332 | MATCH |
| Batch 64 against batch 1 | 43 times, 64 times the streams | 8,556/198 = 43.2 | MATCH |
| A100 to H100 | 6.3 printed; 3.2 like for like | 1,979/312 = 6.34; 989.5/312 = 3.17 | MATCH |
| Rubin sparse/dense | 1.43 (50/35); 1.48 (400/270) | 1.4286; 1.4815 | MATCH |
| Trainium3 | 3.75 per chip; 4 per NeuronCore as stated | 2,517/671 = 3.751; 315/79 = 3.99 | MATCH |
| Table 10.2 ratios (A.10.4 inputs) | 2.0 H100/B200/MI355X/Ironwood; 1.95 Trainium2; 1.0 Gaudi 3, v5p, v6e; B300 4-bit 3.0; Rubin 2.0 | 1,299/667 = 1.947; 108/36 = 3.0; 35/17.5 = 2.0; 10.0663/5.0332 = 2.0 | MATCH |
| Energy: INT8 against FP32 multiply (45 nm) | 18.5 | 3.7/0.2 | MATCH |
| Energy: INT8 against BF16 (7 nm) | 3.0 | 0.210/0.070 | MATCH |
| Fetch of one BF16 weight | 62.5 to 112.5 pJ; 195 to 350 times | 250/4, 450/4; 0.32 = 0.210 + 0.110; 195.3 and 351.6 | MATCH ("about 350" rounds 351.6 down; acceptable) |

Inputs neither cited nor marked as assumption:

6. **A.10.4 B200 and B300 row is ambiguous.** It lists "FP8/FP6 72" and "FP16/BF16 36" without saying that the 72 is sparse (dense 36) while the FP4 figure 72 is dense. The ratio "FP4 dense : FP8 dense = 72/36" is correct only on that reading (C10-B11 states it). Fix: write "FP8/FP6 72 sparse, 36 dense (derived)" and "FP16/BF16 36 sparse, 18 dense"; and the FP8:BF16 ratio 2.0 then holds on either convention.
7. **Qin comparison.** The chapter calls the SXM bandwidth an assumption and the variant "not stated", which is adequate, but the round-1 fix to "say that a lower-bandwidth variant would raise the fraction" (revision log I10a) is not in the chapter text (searched for "PCIe" and "lower-bandwidth"). One clause at line 116 would close it. The 8.5 GiB against about 7.5 GiB for 8.03 billion parameters at one byte each is also not remarked; the chapter says "reports" only for the speed, so say "the preprint's weight size".
8. **Horowitz and Jouppi inputs** are cited, 0.32 pJ is derived from two cited figures and is shown; the "quarter of that word" step (16 of 64 bits) is the book's assumption and is labelled "indicative", PASS.
9. **Rubin FP8 cell and the 4-bit : FP8 "2.0 (both training rows)"** is arithmetic on cited rows and correctly hedged. PASS.

## 3. Diagram

`docs/images/diagram_10_numerical_formats.mmd` against `docs/DIAGRAM_STYLE_GUIDE.md` (readability section, lines 436 to 454):

| Check | Result |
|---|---|
| `flowchart TB`, one column, no side-by-side beyond 1 | PASS |
| Boxes at most 10 (12 hard) | 8, PASS |
| Label at most 7 words and 45 characters | Longest: C "Native rate on this chip? Datasheet, E3" (7 words, 39 characters) and D (7, 40); F 43 characters. PASS at the limit |
| Edge labels none; one level; no diamonds | PASS |
| Classes valid | geon-primary, geon-accent, geon-highlight, geon-muted, all valid; PASS |
| PNG present, at most 1,800 px wide, ratio at most 1.8 | 1,676 x 1,178 px, ratio 1.42, PASS. Whether the PNG matches the current `.mmd` was not checked (no `bookengine`, no `mmdc`); run `check_mermaid_diagrams` |
| Matches the caption (evidence per step; failed format returns to the candidate step) | PASS: C datasheet E3, D derived bytes, E measured speed, F own quality test, G back to B |

Findings:

10. **Step C gates on "Native rate on this chip?" and the text contradicts the gate.** The Reading at line 112 states that H100 lifts its ceiling from 47.9 to 92.8 with software-dequantised 4-bit without a native 4-bit rate, and Table 10.3 sizes it. As drawn, a format without native rate would fail at C, which the text does not do. Fix: "Native rate, or bytes only? Datasheet, E3" (5 words, 41 characters), or state in the caption that "no" at C means the format acts through bytes only.
11. **Decision boxes are rectangles without a question mark in E and F.** The style guide asks for a decision written as a rounded box ending in a question mark. C and D end with a statement of evidence after the question; E "Speed on own engine and batch? Measure" and F "Quality within tolerance? Own slices, flips" are fine as questions but all four are rectangles. Low; convert to `("...")` rounded boxes or accept.
12. Round-1 point 19 (W1 and the weights/activations against KV split) is not shown in the figure; the text covers it in the closing section, so no fix is required.

## 4. Nordvik and Hansa against `docs/EXAMPLE_ORGANISATIONS.md`

| Statement in the chapter | Profile | Result |
|---|---|---|
| Nordvik: no data centre, regional shared-services platform, public cloud contract | "has no data centre of its own and runs most of its workloads on a regional shared-services platform and a public cloud contract" | MATCH |
| Citizen-facing and case-handling assistants at W2 and W3, interactive latency | same | MATCH |
| Deployer of vendor high-risk systems with Article 26 duties | same (Article 26 and 27(1)) | MATCH |
| Language: Swedish case text | Sweden, Swedish kronor | MATCH |
| Hansa: commercial cloud inside the Union, German colocation fixed-size inference estate, W2 and W3 at volume | same | MATCH |
| Constraints DORA third-party risk, AI Act of Chapter 22, cost per claim handled | same | MATCH |
| Separate model validation function; Head of model validation role | exists | MATCH |
| Annex III point 5(c) for life and health pricing; claims assistant not placed there | profile gives 5(c) for life and health pricing; health and life lines are hypothetical | MATCH, the claims-assistant reading is the book's inference |
| German slices only, "one slice per other production language" placeholder | seven countries, only Germany named | MATCH |
| Identifiers TKL-NR-1001, TKL-HM-1001 | TKL-NR-NNSS, TKL-HM-NNSS | MATCH |
| "No prices"; figures illustrative | profile says illustrative | MATCH |

13. **New scenario facts are still not in the profile.** The platform operator chooses Nordvik's accelerator; Nordvik holds a Swedish held-out set inside its boundary; a supplier proposes FP8 to NVFP4 on a newer accelerator for Hansa's colocation estate; Hansa writes a notice duty into supplier terms. The profile requires a new fact to enter in the same change and says "In this book" is the only part this book may extend. The chapter labels the Hansa trigger a "scenario fact of this chapter" and the operator choice "in this scenario", but not the Swedish held-out set or the notice duty; the open-issues file records the four. The profile edit is outside this task and the lead decides; if it stays deferred, add "(a scenario of this chapter)" to those two statements.

## 5. Round-1 IT-architect findings

| # | Resolution in the chapter now | Status |
|---|---|---|
| 1 listing output | Listing prints 114.3, 203.2, 97.2 as the caption says | RESOLVED |
| 2 template ID | `"TKL-<NR\|HM>-10SS"` in Listing 10.2 and A.10.2; real IDs only in fragments | RESOLVED |
| 3 identifier format | unchanged, passes | RESOLVED |
| 4 sign-off keys | `owner`, `validator`, `agreed_by`, `signed_by` in all four | RESOLVED except Hansa `agreed_by` role (new finding 1) |
| 5 missing fields | KV and activation bits and `average_bits`, `kept_higher` in all; Hansa `retest_on` added; lead-in names omissions | PARTLY: `retest_on` content (2) and omission list (4) |
| 6 Nordvik slices | `hard_task_class` and `declared_accuracy_metric` added | RESOLVED; Hansa lacks `hard_task_class` (3) |
| 7 Hansa tolerance | 800 items, 1.4 against 2 points, verified | RESOLVED |
| 8 slice overlap | "slices may overlap; items are counted per slice", workload items 1,000 and 2,000 | RESOLVED |
| 9 H200 BF16 fit | "about 1, no practical room"; nominal count and 1.4 GB sensitivity stated | RESOLVED |
| 10 inputs | (a) clause not added (7); (b) preprint attribution partly; (c) cited; (d) A.10.4 added but ambiguous (6) | PARTLY |
| 11 Trainium3 | 3.75 per chip, AWS 4 per NeuronCore | RESOLVED |
| 12 Rubin ratio | "only if the rows differ in nothing else, which neither page says" | RESOLVED |
| 13 B300 INT8 | compares dense FP4 only; INT8 and FP64 cut noted | RESOLVED |
| 14 "not native" | "not sized (no native rate)" in Table 10.3 | RESOLVED |
| 15 v6e and Ironwood | emulated v4 and v5p, native Ironwood, v6e "not stated whether native" | RESOLVED |
| 16 MI455X past date | "expected, on AMD's statement; the page read on 2026-12-04 does not state shipment" | RESOLVED |
| 17 INT4 absence citations | 1026, 1036, 1027, 1041; 1032 only for A100 | RESOLVED |
| 18 PNG missing | PNG present, 1,676 x 1,178 px | RESOLVED (render match not verified here) |
| 19 diagram adds little | redesigned as decision flow | RESOLVED, with 10 and 11 as new low points |
| 20 profile | not edited; open-issues list | OPEN, lead's decision (13) |
| 21 Hansa language slices | placeholder slice added | RESOLVED |
| 22 roles outside profile | "compliance function"; `service-owner` generic | RESOLVED |

## Priority

Fix before merge: 1 (Hansa `agreed_by`), 2 (`retest_on`), 3 (Hansa hard-task slice), 10 (diagram gate against the H100 INT4 text), 6 (A.10.4 sparse and dense labels). Wording only: 4, 7, 11, the 217/218 alignment, the `flip_rate` observed-or-assumed clause, rename `table_10_4` in A.10.1. Lead decision: 13.
