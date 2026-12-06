# Trace, Chapter 4 (docs/04_gpus.md)

Maps each numbered proposition and each table row to the ledger rows of `research/claims_04.md`. "Derived" means arithmetic by the writer from the cited rows (E5). As of 2026-12-04.

## Propositions

| No. | Proposition (short) | Ledger rows |
|---|---|---|
| 1 | Architecture: SIMT, warps, SM, tensor cores; fits W1, W2, W3 only at large batch; poor at divergence, small-batch decode, FP64 | 04a-01, 04a-02, 04a-04, 04a-06, 04a-12, 04a-34, 04a-35, 04d-27, 04d-28, 04d-29, 04d-30, 04d-31, 04d-32, 04d-33, 04d-34, 04d-36, 04d-37, 04d-38, 04d-39 |
| 2 | Binding constraint moved; memory-led and precision-led steps; ridge point not falling | 04a-03, 04a-07, 04a-08, 04a-13, 04a-15, 04a-17, 04a-20, 04a-21, 04a-26, 04a-36, 04b-02, 04b-05, 04b-07, 04b-13, 04b-37, 04b-38; derived (Table 6, artefact) |
| 3 | Unit is the rack; rack power documented once | 04a-17, 04a-19, 04a-22, 04a-23, 04a-25, 04a-26, 04a-31, 04a-32, 04b-10, 04b-14, 04b-28 |
| 4 | Peak is a specification; delivered fractions; audited rules | 04a-08, 04a-09, 04a-13, 04a-27, 04a-28, 04b-15, 04c-01, 04c-02, 04c-03, 04c-07, 04c-10, 04c-11, 04c-12, 04c-14, 04c-23, 04c-24, 04c-29, 04c-37, 04d-27, 04d-28, 04d-31 |
| 5 | Software or architecture, open | 04c-14, 04c-15, 04c-17, 04c-19, 04c-21, 04c-23, 04c-25, 04c-26, 04c-29, 04c-30, 04c-32, 04c-33, 04c-34, 04c-35, 04c-36, 04c-37, 04c-38, 04b-12, 04b-14, 04b-16, 04b-22 |
| 6 | FP64 narrowing, separate parts | 04a-17, 04a-18, 04a-26, 04a-30, 04b-07, 04b-13, 04b-17 |
| 7 | Europe: installed, expected, export-control status | 04b-17, 04b-18, 04b-19, 04b-20, 04b-21, 04b-22, 04b-26, 04d-01 to 04d-08, 04d-09 to 04d-26 |

## Table rows

| Table | Row | Ledger rows |
|---|---|---|
| 1 | V100 | 04a-01, 04a-03, 04a-05 |
| 1 | A100 | 04a-06, 04a-07, 04a-08, 04a-09, 04a-10, 04a-11 |
| 1 | H100 | 04a-12, 04a-13, 04a-14 |
| 1 | H200 | 04a-15, 04a-16 |
| 1 | B200 | 04a-17, 04a-19, 04a-20, 04a-24 |
| 1 | GB200 NVL72 | 04a-22, 04a-23 |
| 1 | B300, GB300 NVL72 | 04a-17, 04a-18, 04a-21, 04a-25 |
| 1 | Vera Rubin NVL72 | 04a-26, 04a-27, 04a-28, 04a-29, 04a-31 |
| 2 | MI250X | 04b-01, 04b-38 |
| 2 | MI300X | 04b-02, 04b-03 |
| 2 | MI300A | 04b-04, 04b-03 |
| 2 | MI325X | 04b-05, 04b-06 |
| 2 | MI350X, MI355X | 04b-07, 04b-08, 04b-09, 04b-10 |
| 2 | MI455X, Helios | 04b-13, 04b-14, 04b-15, 04b-16 |
| 3 | Gaudi 2 | 04b-29, 04b-30 |
| 3 | Gaudi 3 | 04b-27, 04b-28, 04b-29, 04b-30, 04b-31, 04b-36 |
| 3 | Max 1550 | 04b-33, 04b-25 |
| 4 | Rubin HPC | 04a-30 |
| 4 | MI430X | 04b-17 |
| 4 | Intel GPU D-series | 04b-34, 04b-35 |
| 4 | Falcon Shores | 04b-32 |
| 5 | MI300X and H100/H200 GEMM | 04c-29 (percentages derived) |
| 5 | LUMI MI250X | 04c-37 |
| 5 | Llama 3 405B | 04d-27, 04d-28 |
| 5 | Megatron-LM | 04d-31 |
| 6 | Ridge and decode bound | inputs 04a-13, 04a-15, 04a-20, 04a-21, 04a-26, 04b-02, 04b-05, 04b-07, 04b-13; derived |
| 7 | Power by boundary | 04a-03, 04a-06, 04a-13, 04a-19, 04a-20, 04a-21, 04a-23, 04a-31, 04a-32, 04b-01, 04b-02, 04b-05, 04b-07, 04b-29; 04b-13 and 04a-26 for "not published" |
| 8 | European GPU systems | 04d-09, 04d-12, 04d-13, 04b-22 |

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
