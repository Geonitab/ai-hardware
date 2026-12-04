# Trace, Chapter 4 (docs/04_gpus.md)

Maps each numbered proposition and each table row to the ledger rows of `research/claims_04.md`. "Derived" means arithmetic by the writer from the cited rows (E5). As of 2026-12-04.

## Propositions

| No. | Proposition (short) | Ledger rows |
|---|---|---|
| 1 | Architecture: SIMT, warps, SM, tensor cores; W3 only above an idealised batch of about 200 to 450 (Table 6; assumptions stated); poor at divergence; FP64 fell in the B300 and, in matrix FP64, the MI355X (section 2) | 04a-01, 04a-02, 04a-04, 04a-06, 04a-12, 04a-34, 04a-35 (corrected: 228 KB for CC 10.0), 04d-27 to 04d-34, 04d-36 to 04d-39 |
| 2 | Balance of the part: FP16 139 to 295 (Volta to Hopper); FP8 591, 412, 625, 911 or 795; FP16 Rubin 208 or 182 and MI455X 215, FP8 MI455X 863 (FP8/FP16 ratios 4.4 and 4.0 against 2.0 on Hopper, Blackwell, MI300X, MI355X; sensitivity 417 at 8 PFLOPS; the 54 per cent holds at 19.2 TB/s only, 34 at 22); memory-limited batch widened at FP8, narrowed at FP16 at Rubin and the MI455X; constraint moving not shown | 04a-03, 04a-07, 04a-08, 04a-13, 04a-15, 04a-20, 04a-21, 04a-26, 04a-27, 04a-40, 04b-02 (ROCm, 04b-39), 04b-07 (ROCm, 04b-40), 04b-48, 04b-49, 04e-01; derived (Table 6, artefact) |
| 3 | Unit is the rack; announced 18 March 2024 (NVIDIA press release, source 452, row 04a-39), online at CoreWeave per NVIDIA blog of 15 April 2025 (04a-38, E4); rack power documented once | 04a-39, 04a-17, 04a-19, 04a-22, 04a-23, 04a-25, 04a-26, 04a-31, 04a-32, 04a-38, 04b-10, 04b-14, 04b-28 |
| 4 | Specification is not result; GEMM 47 to 73 per cent (n=2, one source); training: MFU 38 to 43 (Llama 3), 42 (LUMI, basis unstated), HFU 52 (Megatron-LM, recomputation counted, 04d-40), not pooled; no MLPerf table read | 04a-08, 04a-09, 04a-13, 04a-27, 04a-28, 04b-15, 04c-01, 04c-02, 04c-03, 04c-07, 04c-10, 04c-11, 04c-12, 04c-14, 04c-23, 04c-24, 04c-29, 04c-37 (corrected: per MI250X module), 04d-27, 04d-28, 04d-31 |
| 5 | Software and architecture, one claim: the sources do not decompose NVIDIA's delivered lead over AMD; 2024 study (kernel-level 47/73 per cent, broken public build, no decomposition); InferenceX same-engine FP8 (cost-performance, kernels and collectives not held constant); 72-GPU rack online: NVIDIA 15 April 2025 (04a-38), AMD lead customers' first Helios racks online in Q3 2026 (04b-52), vendor statements, effect not measured; InferenceX Rubin run (276 against 172, 1.6 times against 2.3 to 3.5; pre-release; NVIDIA-verified; E4; 04c-26 grade); oneAPI | 04c-40, 04c-41, 04c-14, 04c-15, 04c-17, 04c-19, 04c-21, 04c-23, 04c-24, 04c-25, 04c-26, 04c-29 to 04c-39, 04b-12, 04b-14, 04b-16, 04b-22, 04a-38, 04b-41 |
| 6 | FP64: NVIDIA B300 (37 to 1.25 per GPU, board figures); AMD matrix FP64 163.4 to 78.6 (52 per cent fall, ROCm), vector 81.7 to 78.6; MI455X FP64 5 TFLOPS matrix and vector (AMD page, 04b-48); MI430X 288 *expected*; Rubin HPC *speculation* | 04a-17, 04a-18, 04a-26, 04a-30, 04b-02, 04b-07, 04b-13, 04b-48, 04b-51, 04b-17, 04b-39, 04b-40, 04a-40 (FP64 DGEMM emulation) |
| 7 | Europe: all 15 GPU systems at European sites in TOP500 top 50 (Nov 2026) use NVIDIA or AMD; selection limit stated; expected items labelled; export-control status not established | 04b-17 to 04b-22, 04b-26, 04d-01 to 04d-26 (04d-12 and 04d-13 corrected: HPC6 Rmax 477.90 and five further systems; top 50 re-read 2026-12-04) |

## Table rows

| Table | Row | Ledger rows |
|---|---|---|
| 1 | V100 | 04a-01, 04a-03, 04a-05 |
| 1 | A100 | 04a-06, 04a-07, 04a-08, 04a-09, 04a-10, 04a-11 |
| 1 | H100 | 04a-12, 04a-13, 04a-14 |
| 1 | H200 | 04a-15, 04a-16 |
| 1 | GB200 NVL72 | 04a-22, 04a-23, 04a-38, 04a-39 |
| 4 | B200 (moved from Table 1 in round 4: the dated statement is of sales, not of the SKU) | 04a-17, 04a-19, 04a-20, 04a-24, 04a-41 |
| 4 | B300, GB300 NVL72 (moved from Table 1: undated page only) | 04a-17, 04a-18, 04a-21, 04a-25 |
| 4 | Vera Rubin NVL72 (moved from Table 1; status vendor-stated) | 04a-26, 04a-27, 04a-28, 04a-29, 04a-31 |
| 2 | MI250X | 04b-01, 04b-38, 04b-45 |
| 2 | MI300X (ROCm re-read; data sheet 750 W) | 04b-02, 04b-03, 04b-39, 04b-47 |
| 2 | MI300A | 04b-04, 04b-03, 04b-44 |
| 4 | MI325X (moved from Table 2: a plan; figures from AMD's data sheet) | 04b-05, 04b-06, 04b-43 |
| 2 | MI350X, MI355X (ROCm re-read: FP8 5.0, FP16 2.5, FP64 78.6, 8 TB/s) | 04b-07, 04b-08, 04b-09, 04b-10, 04b-40, 04b-46, 04b-53 |
| 4 | MI455X, Helios (FP8 20.1, FP16 5, FP64 5 and 23.3 TB/s from AMD's page and white paper; 19.6 an engineering projection; Helios rack figures from the ROCm blog; shipment and racks online from the Q3 remarks) | 04b-13, 04b-14, 04b-15, 04b-16, 04b-41, 04b-48, 04b-49, 04b-50, 04b-52 |
| 3 | Gaudi 2 | 04b-29, 04b-30 |
| 3 | Gaudi 3 | 04b-27, 04b-28, 04b-29, 04b-30, 04b-31, 04b-36 |
| 3 | Max 1550 | 04b-33, 04b-25 |
| 4 | Rubin HPC | 04a-30 |
| 4 | MI430X (288 TFLOPS FP64, vector per footnote) | 04b-17, 04b-51 |
| 4 | Intel GPU D-series | 04b-34, 04b-35 |
| 4 | Falcon Shores | 04b-32 |
| 5 | MI300X and H100/H200 GEMM | 04c-29 (percentages derived) |
| 5 | LUMI MI250X (161.2 TFLOPS read per module, basis inferred; 42 per cent) | 04c-37, 04c-37 (inferred) |
| 5 | Llama 3 405B | 04d-27, 04d-28 |
| 5 | Megatron-LM (HFU: Eq. 3 assumes recomputation) | 04d-31, 04d-40 |
| 6 | Ridge points (FP16 and FP8) and batch-1 decode bound (MI455X added in round 4, MI325X omitted; Rubin at 19.2 and 22 TB/s; MI300X and MI355X from ROCm) | inputs 04a-13, 04a-15, 04a-20, 04a-21, 04a-22, 04a-25, 04a-26, 04a-27, 04b-39, 04b-40, 04b-48; derived 04e-01 |
| 7 | Power by boundary | 04a-03, 04a-06, 04a-13, 04a-19, 04a-20, 04a-21, 04a-23, 04a-31, 04a-32, 04b-01, 04b-02, 04b-05, 04b-07, 04b-29, 04b-43 to 04b-47; 04b-13, 04b-48 and 04a-26 for "not published" |
| 8 | European GPU systems, top 50 (15 rows) | 04d-09, 04d-12, 04d-13, 04b-22; TOP500 top 50 re-read 2026-12-04 |

## Derived numbers in the text

| Number | Derivation | Rows |
|---|---|---|
| H100 to H200 bandwidth +43 per cent | 4.8 / 3.35 | 04a-13, 04a-15 |
| 72 times | 9,000 / 125 (HGX B200 NVFP4 dense 9 PFLOPS per GPU against V100 FP16 125 TFLOPS) | 04a-17, 04a-03 |
| FP64 per GPU 37 and 1.25 TFLOPS | 296 / 8; 10 / 8 | 04a-17 |
| Rubin 35 / B300 15 = 2.3; bandwidth 19.2 / 8 = 2.4; against GB200: 35 / 10 = 3.5 | | 04a-20, 04a-21, 04a-26 |
| Memory in one domain x 9.3 | 13.4 TB / 1.44 TB | 04a-19, 04a-22 |
| Power per GPU: DGX B200 1.79 kW; GB200 NVL72 1.67 kW; Rubin facility 2.5 kW | 14.3 / 8; 120 / 72; 100 MW / 40,000 | 04a-19, 04a-23, 04a-32 |
| HPL per watt: JUPITER 63.3, Aurora 26 GFLOPS per watt | 1,000 PFLOP/s / 15,794 kW; 1,012 PFLOP/s / 38,698 kW | 04d-09, 04b-22, 04b-25 |
| Delivered fractions 47, 73, 42 per cent | 620 / 1,307; 720 / 989.5; 161.2 / 383 | 04c-29, 04c-37 |
| Software gains 1.39 and 1.74 | 11.213 / 8.080; 2.829 / 1.628 | 04c-15 |
| LUMI-G 11,912 modules | 2,978 x 4 | 04b-21 |
| Decode bound and ridge batch (Table 6) | tokens/s = bandwidth / 40 GB; batch = (FP8 TFLOPS / TB/s) / 2; FP16 ridge = FP16 TFLOPS / TB/s | artefact |

## Changes of round 2 (2026-12-04)

- Derived numbers removed: FP16 2,250 and ratio 281 (HGX board mix); 18-fold and 9-fold; MI455X ridge 863, batch 431, bound 582.5. Added: Rubin at 22 TB/s: ridge 795, batch 398, bound 550.0; 550 / 83.8 = 6.6; 480 / 83.8 = 5.7; FP4 balance 35,000 / 19.2 = 1,823 and 15,000 / 8 = 1,875; Rubin FP8 over B300 17.5 / 5 = 3.5.
- Removed from the chapter: S&C memorandum [485] (source stays in the bibliography fragment, uncited; drop at renumbering); the 19 and 13 counts of the Axner deck.
- New sources: [496] NVIDIA blog 15 April 2025 (CoreWeave GB200 NVL72); [497] Intel oneAPI overview page.

## Changes of round 3 (2026-12-04)

- Derived numbers removed: 9.3 times (memory per domain); MI355X scale-up 1,008 GB/s (ROCm gives "over 1 TB/s aggregate"); MI325X ridge 436, batch 218; MI355X ridge 629 and batch 314 (now 625 and 312 from the ROCm 5.0 PFLOPS); FP64 fall of AMD "4 per cent" now stated for vector only beside 52 per cent for matrix.
- Added: FP16 ridge 295, 206, 312, 312, 208, 182, 247, 312 (and 139, 201); Rubin FP8 sensitivity 417 (8,000 / 19.2); MI300X matrix FP64 163.4 to 78.6 = 0.481; Rubin FP4 1,823 and B300 1,875; H200 to B200 FP8 x2.53, bandwidth x1.67, ridge 412 to 625 = +52 per cent; MI300X to MI355X FP8 x1.91, bandwidth x1.51; 12 NVIDIA and 3 AMD systems in Table 8.
- Sources: new 467 (ROCm blog, Helios), 498 (ROCm MI350 page), 499 (ROCm MI300 page); 490 (PaLM) now cited. Dropped as uncited: 470, 479, 481, 482, 483, 487 (and 485, 478 and the MLPerf v6.0 and TPU entries 452, 453, 459, 465 were never cited in the chapter).

## Changes of round 4 (2026-12-04)

- Added: Table 6 MI455X row (ridge FP16 215, FP8 863, batch 431, bound 582.5, spare 392 GB; 04e-01); MI355X to MI455X steps (FP8 4.0, bandwidth 2.9, capacity 288 to 432 GB); FP8/FP16 ratio 4.0 for the MI455X; 34 per cent FP8 rise at 22 TB/s; Rubin InferenceX 276 / 172 = 1.6 against 2.3, 2.4 and 3.5; MI455X FP64 5 TFLOPS; Rubin FP64 DGEMM 200 TFLOPS by emulation; announcement date 18 March 2024 (new source 500).
- Removed: the sentence on an "excess over the hardware ratios" (Rubin InferenceX, section 6); the author's L4 projection in Conclusion 2 (belongs in Chapter 26); "about 2 elsewhere" (the ratio is 2.0 on four parts and 4.0 on the MI455X); the "not re-verified" labels for AMD figures (04b-43 to 04b-51); "the 2.91 times" as the basis of 23.3 (white paper and page now cited).
- Moved: B200 row from Table 1 to Table 4. New Status column in Table 3.
- Rack dates now compare like with like: "racks online" for both vendors (04a-38, 04b-52).
