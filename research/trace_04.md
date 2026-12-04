# Trace, Chapter 4 (docs/04_gpus.md)

Maps each numbered proposition and each table row to the ledger rows of `research/claims_04.md`. "Derived" means arithmetic by the writer from the cited rows (E5). As of 2026-12-04.

## Propositions

| No. | Proposition (short) | Ledger rows |
|---|---|---|
| 1 | Architecture: SIMT, warps, SM, tensor cores; W3 only above batch of about 200 to 450 (Table 6); poor at divergence and, in latest AI parts, FP64 | 04a-01, 04a-02, 04a-04, 04a-06, 04a-12, 04a-34, 04a-35 (corrected: 228 KB for CC 10.0), 04d-27 to 04d-34, 04d-36 to 04d-39 |
| 2 | Balance of the part: FP16 139 to 295 (Volta to Hopper); FP8 591 to 911 (Hopper to Rubin page figures), one fall at H200; W3 below ridge batch; not shown for W1 or deployments | 04a-03, 04a-07, 04a-08, 04a-13, 04a-15, 04a-20, 04a-21, 04a-26, 04b-02, 04b-05, 04b-07; derived (Table 6, artefact) |
| 3 | Unit is the rack; announced 2024, online at CoreWeave per NVIDIA blog of 15 April 2025 (new row 04a-38, E4); rack power documented once | 04a-17, 04a-19, 04a-22, 04a-23, 04a-25, 04a-26, 04a-31, 04a-32, 04a-38, 04b-10, 04b-14, 04b-28 |
| 4 | Specification is not result; GEMM 47 to 73 per cent (n=2, one source); training 38 to 52 per cent (n=3); no MLPerf table read | 04a-08, 04a-09, 04a-13, 04a-27, 04a-28, 04b-15, 04c-01, 04c-02, 04c-03, 04c-07, 04c-10, 04c-11, 04c-12, 04c-14, 04c-23, 04c-24, 04c-29, 04c-37 (corrected: per MI250X module), 04d-27, 04d-28, 04d-31 |
| 5 | Software and architecture, falsifiable form: 2024 GEMM study (software) and 72-GPU domain (architecture); strongest co-design counter-position; oneAPI (new row 04c-39) | 04c-14, 04c-15, 04c-17, 04c-19 (corrected quote), 04c-21, 04c-23, 04c-25, 04c-26, 04c-29 to 04c-39, 04b-12, 04b-14, 04b-16, 04b-22 |
| 6 | FP64 fell in B300 and MI455X only; AMD FP64 part expected 2027; NVIDIA part unspecified | 04a-17, 04a-18, 04a-26, 04a-30, 04b-07, 04b-13, 04b-17 |
| 7 | Europe: all 15 GPU systems at European sites in TOP500 top 50 (Nov 2026) use NVIDIA or AMD; selection limit stated; expected items labelled; export-control status not established | 04b-17 to 04b-22, 04b-26, 04d-01 to 04d-26 (04d-12 and 04d-13 corrected: HPC6 Rmax 477.90 and five further systems; top 50 re-read 2026-12-04) |

## Table rows

| Table | Row | Ledger rows |
|---|---|---|
| 1 | V100 | 04a-01, 04a-03, 04a-05 |
| 1 | A100 | 04a-06, 04a-07, 04a-08, 04a-09, 04a-10, 04a-11 |
| 1 | H100 | 04a-12, 04a-13, 04a-14 |
| 1 | H200 | 04a-15, 04a-16 |
| 1 | B200 | 04a-17, 04a-19, 04a-20, 04a-24 |
| 1 | GB200 NVL72 | 04a-22, 04a-23, 04a-38 |
| 1 | B300, GB300 NVL72 | 04a-17, 04a-18, 04a-21, 04a-25 |
| 4 | Vera Rubin NVL72 (moved from Table 1; status vendor-stated) | 04a-26, 04a-27, 04a-28, 04a-29, 04a-31 |
| 2 | MI250X | 04b-01, 04b-38 |
| 2 | MI300X | 04b-02, 04b-03 |
| 2 | MI300A | 04b-04, 04b-03 |
| 2 | MI325X | 04b-05, 04b-06 |
| 2 | MI350X, MI355X | 04b-07, 04b-08, 04b-09, 04b-10 |
| 4 | MI455X, Helios (moved from Table 2; FP8 and FP16 dropped, AMD page unreachable) | 04b-13, 04b-14, 04b-15, 04b-16 |
| 3 | Gaudi 2 | 04b-29, 04b-30 |
| 3 | Gaudi 3 | 04b-27, 04b-28, 04b-29, 04b-30, 04b-31, 04b-36 |
| 3 | Max 1550 | 04b-33, 04b-25 |
| 4 | Rubin HPC | 04a-30 |
| 4 | MI430X | 04b-17 |
| 4 | Intel GPU D-series | 04b-34, 04b-35 |
| 4 | Falcon Shores | 04b-32 |
| 5 | MI300X and H100/H200 GEMM | 04c-29 (percentages derived) |
| 5 | LUMI MI250X (161.2 per MI250X module, 42 per cent) | 04c-37 |
| 5 | Llama 3 405B | 04d-27, 04d-28 |
| 5 | Megatron-LM | 04d-31 |
| 6 | Ridge and decode bound (MI455X row dropped; Rubin at 19.2 and 22 TB/s) | inputs 04a-13, 04a-15, 04a-20, 04a-21, 04a-26, 04a-27, 04b-02, 04b-05, 04b-07; derived |
| 7 | Power by boundary | 04a-03, 04a-06, 04a-13, 04a-19, 04a-20, 04a-21, 04a-23, 04a-31, 04a-32, 04b-01, 04b-02, 04b-05, 04b-07, 04b-29; 04b-13 and 04a-26 for "not published" |
| 8 | European GPU systems, top 50 (15 rows) | 04d-09, 04d-12, 04d-13, 04b-22; TOP500 top 50 re-read 2026-12-04 |

## Derived numbers in the text

| Number | Derivation | Rows |
|---|---|---|
| H100 to H200 bandwidth +43 per cent | 4.8 / 3.35 | 04a-13, 04a-15 |
| FP16 dense per GPU, B200 board 2,250 TFLOPS | HGX B200 FP16/BF16 36 PFLOPS sparse, halved, divided by 8 | 04a-17 |
| FP16 FLOP per byte 139, 201, 295, 281 | 125 / 0.9; 312 / 1.555; 989.5 / 3.35; 2,250 / 8 | 04a-03, 04a-07, 04a-08, 04a-13, 04a-17, 04a-20 |
| 18-fold arithmetic, about 9-fold bandwidth | 2,250 / 125; 8 / 0.9 | as above |
| 72 times | 9,000 / 125 (HGX B200 NVFP4 dense 9 PFLOPS per GPU against V100 FP16 125 TFLOPS) | 04a-17, 04a-03 |
| FP64 per GPU 37 and 1.25 TFLOPS | 296 / 8; 10 / 8 | 04a-17 |
| Rubin 35 / B300 15 = 2.3; bandwidth 19.2 / 8 = 2.4; against GB200: 35 / 10 = 3.5 | | 04a-20, 04a-21, 04a-26 |
| Memory in one domain x 9.3 | 13.4 TB / 1.44 TB | 04a-19, 04a-22 |
| MI355X scale-up 1,008 GB/s | 7 x 144 | 04b-10 |
| Power per GPU: DGX B200 1.79 kW; GB200 NVL72 1.67 kW; Rubin facility 2.5 kW | 14.3 / 8; 120 / 72; 100 MW / 40,000 | 04a-19, 04a-23, 04a-32 |
| HPL per watt: JUPITER 63.3, Aurora 26 GFLOPS per watt | 1,000 PFLOP/s / 15,794 kW; 1,012 PFLOP/s / 38,698 kW | 04d-09, 04b-22, 04b-25 |
| Delivered fractions 47, 73, 42 per cent | 620 / 1,307; 720 / 989.5; 161.2 / 383 | 04c-29, 04c-37 |
| Software gains 1.39 and 1.74 | 11.213 / 8.080; 2.829 / 1.628 | 04c-15 |
| LUMI-G 11,912 modules | 2,978 x 4 | 04b-21 |
| Decode bound and ridge batch (Table 6) | tokens/s = bandwidth / 40 GB; batch = (FP8 TFLOPS / TB/s) / 2 | artefact |

## Changes of round 2 (2026-12-04)

- Derived numbers removed: FP16 2,250 and ratio 281 (HGX board mix); 18-fold and 9-fold; MI455X ridge 863, batch 431, bound 582.5. Added: Rubin at 22 TB/s: ridge 795, batch 398, bound 550.0; 550 / 83.8 = 6.6; 480 / 83.8 = 5.7; FP4 balance 35,000 / 19.2 = 1,823 and 15,000 / 8 = 1,875; Rubin FP8 over B300 17.5 / 5 = 3.5.
- Removed from the chapter: S&C memorandum [485] (source stays in the bibliography fragment, uncited; drop at renumbering); the 19 and 13 counts of the Axner deck.
- New sources: [496] NVIDIA blog 15 April 2025 (CoreWeave GB200 NVL72); [497] Intel oneAPI overview page.
