# Fact-check A, Chapter 10, round 2 (sources 1001 to 1045, 1080, 1081; ledger C10-F01 to F08 in range)

Method: 2026-12-04. Re-opened live: 1001, 1002 (IEEE pages), 1004, 1005, 1007 (OFP8 PDF), 1008, 1009, 1011, 1012, 1013, 1014, 1017, 1018, 1019, 1020, 1026, 1027, 1029, 1030, 1032, 1036, 1041 (opened for the first time, raw HTML table), 1042, 1080, 1081. Arithmetic recomputed in Python.

## Round 1 corrections confirmed in text and ledger
A1 (1001 status only), A2 (1041: 50 and 35 PFLOPS per Rubin GPU, footnotes "Sparse specification" and "Dense specification", 50/35 = 1.43; 1027: 400/270 = 1.48, C10-F02), A3/C10-F03 (1030: 315 TFLOPS of FP16/BF16/TF32; "three formats"), A4/C10-F01 (Pope: "e.g. 2048+ tokens with batch size 512+", PaLM 540B; arXiv v1 shows no venue), A5/C10-F07, A6 (16/4.5 = 3.56, 8/4.5 = 1.78), A7/C10-A20, A9/C10-A46 (4x and group 32 are on 1029), A10 (text cites 1013), A-U1 (1011: "idea ... was conceived" at Google Brain), B1/C10-F04 are all fixed. 1042 confirmed: quarter ended 25 October 2026, "has shipped". Rubin per-generation rows reproduce: A100 312/624, INT8 624, INT4 1,248; H100 and H200 989 TF32, 1,979 BF16, 3,958 FP8 and INT8, "with sparsity"; B200 FP4 72 dense, FP8 36 dense, so 4-bit : FP8 2.0; B300 108/36 = 3.0; Rubin FP8/FP6 training 17.5, BF16 4, 35/17.5 = 2.0. Also reproduced: 6.34 and 3.17; 4.25/4 and 4.5/4 = 6.25 and 12.5 per cent; 62.5 to 112.5 pJ / 0.32 = 195 to 352; 18.5; 3.0; 315/79 = 3.99; 2,517/671 = 3.75; 3,600/72, 2,520/72, 1,260/72 = 50, 35, 17.5.

## Mismatches

1. **Table 10.2, Vera Rubin NVL72 row.** The formats column lists "NVFP4, FP8/FP6, INT8" and cites 1041. The Vera Rubin NVL72 page has no INT8 row (its rows are NVFP4 inference and training, FP8/FP6 training, FP16/BF16, TF32, FP32, FP64). INT8 250 TOPS is on the HGX Rubin NVL8 page (1027, "Individual GPU Specifications"). Cite 1027 for INT8, or drop INT8 from the 1041 row.
2. **Missing ledger row for 1041.** The chapter (line 86 and Table 10.2) cites 1041 for the per-GPU 50, 35 and 17.5 PFLOPS. No ledger row with source 1041 holds them: C10-B18 (1041) has the rack figures (3,600; 2,520; 1,260) and memory, and C10-B16 files the per-GPU figures under 1027. The live 1041 page does print the per-GPU column (50, 35, 17.5, 4, 2 PFLOPS; footnotes 2 and 3), so the text is right and the ledger needs a row (source 1041, E3, per-GPU column, 2026-12-04).
3. **Stale ledger statements about Rubin.** C10-F02 says the per-GPU 35 PFLOPS "was not found on this page" (1027). It is: the HGX page's "Individual GPU Specifications" block prints NVFP4 inference 50, training 35, FP8/FP6 training 17.5, INT8 250, BF16 4, TF32 2 PFLOPS or TOPS. Open issue 12 (writer) is therefore resolved, not open. C10-B04 says "the Rubin tables list INT8 only": the NVL72 page lists no INT8 (see 1).
4. **Ledger C10-A10 source field.** It gives 1005 for the NVFP4 4 + 8/16 = 4.5 derivation, while the chapter now cites 1013; the supporting row is C10-A33 (1013). Cite 1013 in A10 or cross-refer.
5. **Line 165, 18.5 times (1019).** Sze et al.: "An 8-bit fixed point multiply consumes ... 18.5x less energy ... than a 32-bit floating point multiply". The chapter says "an 8-bit multiply" and omits fixed point. Add "fixed-point".
6. **Table 10.2, H200 row (1036), E3.** The H200 page marks its specification table "Preliminary specifications. May be subject to change." Neither the table caption nor the ledger grade note says so (C10-B09 records it). State it in the caption.
7. **Table 10.2, B200 row, "FP4 (NVFP4)" (1027).** The HGX B200 and B300 table labels the row "FP4 Tensor Core" and does not use the name NVFP4; NVFP4 appears on the Rubin rows only. Write "FP4".

## Unverified
- 1014 Figure 6 and 7 values (seven benchmarks behind "1 per cent or less"; the 25x and 50x chart): images, text sentences match; the blog's baseline is the H100 and the 50x chart is for GPT-MoE 1.8T (the chapter gives no model; acceptable).
- 1016 Horowitz Figure 1.1.9 and 1003 interim report: not re-opened this round (round 1 agreed).
- 1081 venue "MLSys 2023": the arXiv v1 page shows none; the Sources entry says so, the bibliography fragment states the venue without a source in the record.

MISMATCHES: 7; UNVERIFIED: 3
