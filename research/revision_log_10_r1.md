# Revision log, Chapter 10, round 1 (2026-12-04)

Dispositions: FIXED, REJECTED, CUT. Reports: C = critic, A = fact-check A, B = fact-check B, I = IT architect (numbering of each report's own list; IT findings use the numbers 1 to 22 of that report, sections 1 to 5 in sequence). New rows are in `research/claims_10.md`, Slice F (C10-F01 to F08); two ledger rows were corrected in place (A20, A46, B40 limitation).

## Critic (33)

| # | Disposition | Change or reason |
|---|---|---|
| C1 | FIXED | T1 verdict is now "open": the tables rank chips alike at every precision, the one reversal (H100 INT4 above H200 FP8 and B200 BF16) is drawn in P2 and stated as unequal, unmeasured quality; Summary says what a test needs. |
| C2 | FIXED | T2 "supported as a method claim, not tested against its falsifier"; the peak-against-ledger prediction comparison is stated as not made. |
| C3 | FIXED | P2 retitled; measured FP8 over BF16 1.46x (batch 1) and 1.33x (batch 64) from C10-D24/D25 set against the bytes ratio 2.0; what the ceiling omits listed; capacity route named, not derived. |
| C4 | FIXED | Answer in brief and diagram no longer assert W2 Prefill by rate; Prefill paragraph gives Meta's up to 50 per cent (E4, different baseline) and states that no chip-level ratio is in the evidence. |
| C5 | FIXED | Family, tuned recipes, authors' affiliation, no KV cache, no multilingual, interval limits and the 97.2 per cent beside the 1 per cent are in P4; "near lossless" defined; Kumar linked to 15.6T tokens with its limit. |
| C6 | FIXED | KV-cache quality: none read, stated; FP8 cache figures called capacity arithmetic. |
| C7 | FIXED | "per operation" restored in Answer and Summary; usual claim attributed (NVIDIA 25x/50x; book's paraphrase); physical case stated at its best; audited system-level energy-per-token results recorded as not searched. |
| C8 | FIXED | Dally 77 and 87 per cent set beside the 195 to 350 times ratio as bounds; large-batch statement labelled the book's inference with its basis. |
| C9 | FIXED | "below the datasheet's factor of two"; pro-sparsity case stated and answered; evidence grades stated (E2, E5, E4 vendor). |
| C10 | FIXED | Planning advice moved to the closing section ("the book's conclusion, on the P5 evidence"); P5 ends with an observation. |
| C11 | CUT | vLLM sentence and source 1091 removed; recorded in open issues. |
| C12 | FIXED | Rubin FP8 cell now "not comparable: the FP8 row is a training row"; 4-bit cell "2.0 (both training rows)". |
| C13 | FIXED | v5p "emulated", v6e "not stated whether native"; Trainium2 in the doubling list; exceptions are Gaudi 3 and Trainium3 for 4-bit. |
| C14 | FIXED | INT4 absence cited to 1026, 1036, 1027, 1041; 1032 only for the A100; white papers stated as not opened. |
| C15 | FIXED | Table 10.4 (KV) and capacity counts cut; one formula sentence, one precision effect at one context, pointer to Chapter 9; roofline reduced to one sentence with pointer to Chapter 2 plus Pope's boundary. |
| C16 | FIXED | C10-L01 and L02 exist; C10-F01 adds the Pope quote; both now cited as such. |
| C17 | FIXED | Availability column dropped; pointer to Chapters 4 to 6; two status sentences kept for reading the table. |
| C18 | FIXED | Training subsection cut; no longer repeats the 12B run or the MXFP4 recipe. |
| C19 | FIXED | Captions of Tables 10.1 and 10.3 state grade (derived, E5 by the book's rule; E3 inputs) and that INT4 4.125 is a lower bound (no zero-point). |
| C20 | FIXED | 989 stated once as the book's arithmetic from the dense-is-half convention; the H100 white paper claim removed. |
| C21 | FIXED | Search stated as a finding with scope, terms and method (C10-E13); "to be repeated" deleted; "therefore requires nothing" replaced by "no requirement expressed in terms of numerical format; accuracy requirements apply whatever the format". |
| C22 | FIXED | Substantial modification (Articles 3(23), 25(1)(b), 43(4)), provider and deployer roles (Articles 16, 26), high-risk scope, "the Act does not say" statement, counsel and provider, not legal advice; dates per Slice E. Article 43 date not stated (E11). |
| C23 | FIXED | prEN 18229-2 adoption relabelled *speculation* (publisher's listing, not a CEN schedule). |
| C24 | FIXED | The 11.8 against 1 per cent juxtaposition removed from Summary; P4 states the two differ in model, benchmarks, unit and cache format. |
| C25 | FIXED | "this chapter found no report ...; audit coverage two submissions a round, audit guidelines not read; no claim about gaming"; the +/- 3 points assigned to the RAG workload (97 per cent threshold) and called a warning about method. |
| C26 | FIXED | AWQ cell cites 1068 for the GPTQ variant. |
| C27 | FIXED | Decision rule as an upper bound (z, flip rate, items), paired-difference approximation marked as an assumption, minimum and default slice sizes, five-slice z, repeats caveat; all tolerances and sizes in the three records made consistent and checked (Appendix A.10.3). |
| C28 | FIXED | Ledger term now model-level average bits plus tensors kept higher; `average_bits_all_parameters` and `kept_higher` in the template and both fragments. |
| C29 | FIXED | P7 states that it extends Chapter 2's precision term and that Chapter 2's ledger should be read with it (no claim about other chapters' content). |
| C30 | FIXED | Mode 1 row recast as a contract term requiring notice of change. |
| C31 | FIXED | Prose cut from about 6,650 to about 6,430 words by the repository's word count with new material added; deletions listed in C11, C15, C17, C18 and by condensing P1 to P6. |
| C32 | FIXED | Diagram redesigned as a decision flow from workload and tolerance to ledger entry with the evidence at each step (8 boxes, labels within 7 words and 45 characters); figure caption and alt text updated. PNG not rendered (lead). |
| C33 | FIXED | "recipe decides" now "determines"; "Rubin breaks the rule" now "does not follow the rule"; AWQ duplicate source noted for `renumber_sources` (open issue 15). |

## Fact-check A (10 mismatches, 4 unverified)

| # | Disposition | Change or reason |
|---|---|---|
| A1 | FIXED | Sentence on IEEE 754 binary formats cut; 1001 cited only for the status in Table 10.1. |
| A2 | FIXED | Rubin 50 and 35 cited to 1041 (1.43); 1.48 on the HGX NVL8 system figures 400 and 270 (1027, C10-F02); both conditional on the rows differing only in sparsity. 1041 per-GPU figures flagged for re-reading (open issue 12). |
| A3 | FIXED | Trainium3 "three formats" and "equal to the MX rate" (C10-F03). |
| A4 | FIXED | Pope stated as an example for a 540B model on TPU v4 (C10-F01). |
| A5 | FIXED | "OCP publishes both; neither comes from a standards body (the book's classification)", no 1005 citation for the classification (C10-F07). |
| A6 | FIXED | "agree with 16/4.5 = 3.6 and 8/4.5 = 1.8". |
| A7 | FIXED | "in a post-training quantisation experiment"; ledger C10-A20 corrected. |
| A8 | CUT | AWQ arithmetic-intensity sentence removed. |
| A9 | FIXED | Ledger C10-A46 source detail corrected (4x and group size 32 are on 1029). |
| A10 | FIXED | NVFP4 4.5 cited to 1013. |
| A-U1 | FIXED | BF16 "not an IEEE format" removed; Table 10.1 says "conceived at Google Brain" with 1011. |
| A-U2 | FIXED | See A2. |
| A-U3 | FIXED | 1081 venue: Sources entry says the arXiv page shows no venue (open issue 13). |
| A-U4 | REJECTED | 1014 chart values cannot be inspected by the writer; the text keeps "vendor-reported, one model"; recorded in open issue 16. |

## Fact-check B (12 mismatches, 3 unverified)

| # | Disposition | Change or reason |
|---|---|---|
| B1 | FIXED | MFU stated as 38 to 43 per cent across the configurations of Table 4, on 8,192 and 16,384 GPUs; dense peak called the book's derivation (C10-F04; B40 corrected). |
| B2 | FIXED | As A3. |
| B3 | FIXED | Trainium3 3.75 per chip (1053), AWS's 4 per NeuronCore stated as AWS's (1029); caption says so. |
| B4 | FIXED | MLPerf bullet: long-input set for Llama3.1-405B acknowledged; "rules read describe no long-context, safety or multilingual test" (C10-F05). |
| B5 | FIXED | "mostly 99 or 99.9 per cent, 97 per cent for some workloads". |
| B6 | FIXED | +/- 3 points on a score of about 35 per cent, RAG workload, threshold 97 per cent; "against a 1 per cent tolerance" removed. |
| B7 | FIXED | "published MLPerf gain"; consortium summary E2; not stated to be audited (C10-F06). |
| B8 | FIXED | As C14. |
| B9 | FIXED | "emulated on v4 and v5p and native on Ironwood" (1051); v6e not stated; Ironwood cell cites 1051. |
| B10 | FIXED | Annex XI items 2(d) and 2(e) named; "neither it nor Article 53(1)(a) mentions serving precision". |
| B11 | FIXED | Both causes of the postponement given; Omnibus amends Article 11(1), not Article 15 or Annex IV. |
| B12 | FIXED | Helios 72-GPU rack, expected 2H 2026 on AMD's statement; not shown as shipped on 2026-12-04. |
| B-U13 | CUT | vLLM PR; see C11. |
| B-U14 | CUT | V100 row and announcement date removed with the availability column. |
| B-U15 | FIXED | "CEN/CENELEC JTC 21" removed from the Sources entry and from `bibliography_10.md`. |

## IT architect (22)

| # | Disposition | Change or reason |
|---|---|---|
| I1 | FIXED | Listing 10.1 `__main__` now prints the B200 cells quoted in the text (114.3, 203.2, 97.2); caption states the output. |
| I2 | FIXED | Template `ledger_entry` is "TKL-<NR\|HM>-10SS"; the real IDs sit only in the two fragments. |
| I3 | FIXED | No change needed (identifier format passes). |
| I4 | FIXED | One vocabulary: `owner`, `validator`, `agreed_by`, `signed_by` in all four blocks. |
| I5 | FIXED | Activation and KV effective bits, `average_bits_all_parameters`, `kept_higher` in every record; Hansa `retest_on` added; lead-in says fragments omit unchanged fields. |
| I6 | FIXED | Nordvik slices include `hard_task_class` and `declared_accuracy_metric`. |
| I7 | FIXED | Hansa slices 800 items against 0.02 with a stated bound of 1.4 points; Nordvik 400 against 0.04; template headline 0.02 on 1,000 items. |
| I8 | FIXED | "slices may overlap; items are counted per slice"; workload items raised in the fragments. |
| I9 | FIXED | Nominal 70 billion stated; exact count not in the evidence base; BF16 H200 cell "about 1, no practical room"; 1.4 GB per cent sensitivity stated. |
| I10 | FIXED | (a) SXM assumption stays; a lower-bandwidth variant would raise the fraction (qualitative, no number invented); (b) 8.5 GiB called the preprint's figure then cut for length (the E5 and single-author caveats stay); (c) already cited; (d) inputs for Table 10.2 ratios added as Appendix A.10.4. |
| I11 | FIXED | As B3. |
| I12 | FIXED | As A2. |
| I13 | FIXED | B300 INT8 mixing removed; sentence now compares dense FP4 only and notes INT8 and FP64 cut. |
| I14 | FIXED | H100 and H200 MXFP4 and NVFP4 cells "not sized (no native rate)". |
| I15 | FIXED | As B9. |
| I16 | FIXED | As B12. |
| I17 | FIXED | As C14. |
| I18 | REJECTED (lead) | PNG is rendered by the lead; the `.mmd` is ready. |
| I19 | FIXED | Diagram redesigned (see C32). |
| I20 | FIXED | Profile not edited; new facts listed in `open_issues_10_writer.md` (items 1 to 4); chapter marks scenario facts as this chapter's. |
| I21 | FIXED | Other-language slice placeholder in the Hansa fragment. |
| I22 | FIXED | "compliance function" in the chapter and appendix; generic roles recorded (open issue 3). |
