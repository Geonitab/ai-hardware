# Trace, Chapter 5: propositions, tables and derived numbers to ledger IDs

As of 2026-12-04. Ledger IDs are rows of `research/claims_05.md` (05a to 05d) and, for GPU-side figures, `research/claims_04.md` (04a, 04c). "Derived" numbers are the book's arithmetic (E5) from the rows named.

## Propositions (round 2, 2026-12-04)

| Proposition | Ledger rows |
|---|---|
| 1. Energy case; separation from a GPU tensor core is not measured (verdict: open) | 05d-01, 05d-02, 05d-03, 05d-06, 05d-07, 05d-08; 05a-01, 05a-02; 05e-10 (Hopper 30% operand delivery power, Blackwell TMEM); 04a-34 (SIMT, 423); 05a-20 (MXU sizes, 506) |
| 2. Per-chip arithmetic grew faster than bandwidth in both TPU lines except v4 to v5p; pods stopped growing (verdict: first framing weakened, restated version supported) | 05a-13 to 05a-19, 05a-33; 05e-12 (multiples per line); derived GB/s per TFLOPS from 05a-14, 05a-16 to 05a-19; derived 8i against 8t from 05a-33 |
| 3. Chip-hour list price tracks bandwidth within a vendor and purchase model; purchase model dominates; not a token price (verdict: supported for list prices; T2 untested) | 05a-29, 05b-18, 05b-19, 05b-20, 05d-33, 05d-34; 05e-07 (AWS on-demand), 05e-13 (Table 5.7 inputs); bandwidths 05a-16 to 05a-19, 05b-08, 05b-12, 04a-13 (407), 04a-19 (412); InferenceX 05d-39 with its price basis |
| 4. Financing and volume decision; customer pays NRE by milestone, supplier carries volume risk in the design-services model; no primary NRE figure (verdict: supported as to who pays, open as to size) | 05b-33 to 05b-39, 05b-41, 05b-42, 05b-43, 05b-45; 05e-04 (Broadcom 10-Q read in full); 05d-31; 05d-13 |
| 5. Audited inference evidence is thin (verdict: supported, narrower: one TPU SDXL entry in v5.0, none in v5.1 to v6.1; rounds before v5.0 not searched) | 05e-01, 05e-02, 05e-03; 05d-35, 05d-36, 05d-37, 05d-38, 05d-39, 05d-40, 04c-28 (465); 05a-38, 05a-39 |
| 6. Segmentation fits, displacement not shown, neither tested (verdict: open) | 05d-10 to 05d-13, 05d-16, 05d-18, 05d-21, 05d-23, 05d-24, 05d-26, 05d-27, 05d-29, 05d-41, 05d-42, 05d-44; 05e-05, 05e-06 (level against trajectory); 05a-35, 05a-36; 05b-43 |
| 7. Europe: rented service, regional premium mostly a regional price level, no European inference result, common US design dependency (verdict: supported, qualified) | 05b-04, 05b-05, 05b-24, 05a-29, 05c-23 to 05c-29, 05c-31 to 05c-35; 05e-07 (GPU baseline); 05e-11 (DORA Articles 2, 6(9), 28, 29) |

## Table rows (round 2 numbering)

| Table and row | Ledger rows |
|---|---|
| 5.1 TPU v1 to Ironwood | 05a-01, 05a-03, 05a-07, 05a-09, 05a-13 to 05a-19, 05a-22 to 05a-28 (v5p: no FP8 figure, open issue 9) |
| 5.2 Growth within TPU lines | 05e-12 |
| 5.3 Inf1, Trn1, Inf2 | 05b-01, 05b-02, 05b-03, 05b-09, 05e-07, 05e-08 |
| 5.3 Trn2 | 05b-06, 05b-07, 05b-08 (dense wording corrected, 05e-14) |
| 5.3 Trn3 | 05b-11, 05b-12, 05e-09 (MXFP8) |
| 5.4 Maia 100, Maia 200 | 05b-21, 05b-23, 05b-24 |
| 5.4 MTIA v1, 2i, 300 | 05b-26, 05b-27, 05b-28, 05b-30 |
| 5.5 TPU 8t, 8i | 05a-31, 05a-32, 05a-33, 05a-34, 05d-21 (Broadcom shipments, transcript) |
| 5.5 Trainium4 | 05b-14 |
| 5.5 Maia 300 | 05d-27 |
| 5.5 MTIA 400, 450, 500 | 05b-30 |
| 5.5 OpenAI and Broadcom | 05b-33 |
| 5.5 Qualcomm AI200, AI250 | 05c-36, 05c-37 |
| 5.5 Ascend 950PR, 950DT, 960, 970 | 05c-01 to 05c-05, 05c-07, 05c-09 |
| 5.6 Design choices | 04a-34, 04a-02, 05a-20, 05b-08, 05b-12, 05b-21 to 05b-24, 05b-27, 04a-20, 04a-26, 05a-19, 05a-33, 05b-11, 04a-22, 05a-21, 05b-09, 05b-22, 05b-31, 05e-01, 05e-02, 05a-39, 05d-12, 05d-39 (TorchTPU), 05a-31 and 05d-15 (PyTorch preview and delivery) |
| 5.7 What a chip-hour buys | 05a-16 to 05a-19, 05a-29, 05b-08, 05b-12, 05b-18, 05b-19, 05e-07, 05e-13, 04a-13, 04a-19; arithmetic in `research/appendix_a_05.md` A.5.1 |
| 5.8 What is not public | 05b-45, 05b-37, 05d-12, 05e-02, 05b-13, 05d-27, 05a-gaps 13, 05b-30, 05b-10, 05b-16, 05a-19, 05b-11, 05b-12, 05e-09, 05d-39, 05d-40, 05b-28 |
| 5.9 Propositions, verdicts and falsifiers | the book's conclusions; no new evidence |
| Usage modes table | 05b-28, 05b-43 (Mode 0); 05d-41 (Mode 1); 05d-27 (Mode 2); 05a-31 (Mode 3); 05a-29, 05b-19 (Mode 4); 05a-29 (Mode 5) |

## Derived numbers in the text (round 2)

| Number | Derivation | Rows |
|---|---|---|
| Table 5.2 multiples | 459/275; 2765/1200; 95/32; 8960/4096; 2307/459; 7380/2765; 192/95; 9216/8960; 2307/275; 7380/1200; 192/32; 9216/4096; 918/197; 1638/819; 32/16; 256/256 | 05e-12 |
| 4.4, 4.2, 6.0, 1.8, 3.2 GB/s per TFLOPS | 1200/275; 819/197; 2765/459; 1638/918; 7380/2307 | 05a-14, 05a-16 to 05a-19 |
| 33% more HBM, 32% more bandwidth, 3x SRAM, 20% lower FP4 peak (8i against 8t) | 288/216; 8601/6528; 384/128; 10.1/12.6 | 05a-33 |
| Trn3 ratio 3.75; Trn2 ratio 1.95; 362 = 144 x 2.517 | 2517/671; 1299/667 | 05b-08, 05b-12, 05e-09 |
| Broadcom segment gross margin about 66.9% | (20,839 - 6,892) / 20,839 | 05e-04 |
| About USD 730 billion capex | 200 + 220 + 170 + 140 (midpoints) | 05d-31 |
| At most USD 35 billion per gigawatt | 35 / (more than 1 GW) | 05e-04 |
| About 6.4x NVIDIA Data Center over Broadcom AI revenue; increases USD 11.5 and 56.4 billion, ratio 4.9 | 107.6 / 16.7; 16.7 - 16.7/3.21; 107.6 - 107.6/2.10 | 05d-23, 05e-05, 05e-06 |
| Table 5.7: GB/s per list dollar-hour; sequences that fit | hbm_gb_s / usd; floor((hbm_gb - 8) / 0.537); recomputed by the script in Appendix A.5.1 | 05e-13 |
| Spread of 12.5% across Google on-demand rows; 607 to 683 | (683 - 607) / 607; 819/1.20, 1638/2.70 | Table 5.7 |
| Factors 2.2 (Ironwood 3-year) and 2.4 (Trainium3 Capacity Block) | 1366.7/615.0; 1096.2/456.0 | 05e-13 |
| GPU Capacity Block rows 0% to 15% above on demand | 561.1/486.9; 563.1/561.7 | 05e-13 |
| European premiums: inf2 10%, 25%, 50%; p5 7%, 25%; p4d 8%, 8%, 25%; g5 6%, 12%, 25%; Google 10%, 10%, 30% | see 05e-07 and 05a-29 | 05e-07, 05a-29 |
| Meta, Alphabet etc. as named | direct from rows | see tables |

## Ledger rows deliberately not used, and why

- 05a-30 (peak bf16 per list dollar): ignores memory; replaced by the bandwidth-based arithmetic of Table 5.7.
- 05a-21, 05a-22, 05a-26, 05a-37: not needed; baselines unstated or testimonials.
- 05b-17: only the investment link is used.
- 05b-32 and 05b-40: rest on overflow sources without a bibliography number.
- 05c-08, 05c-16, 05c-30, 05c-38: see round 1; the Chinese section was cut to one paragraph in round 2 and uses only 05c-10, 05c-11 and the BIS GP10 row; not used any more: 05c-06 (SuperPod counts), 05c-12 to 05c-14 (efficiency per TFLOPS, analyst estimate, Epoch output estimate), the Cambricon, Alibaba and Baidu rows, and the sources [553], [554], [555], [557], [558], [559], [560], [561], which Chapter 5 no longer cites.
- 05d-14, 05d-15 (except PyTorch preview), 05d-17, 05d-19, 05d-22, 05d-04, 05d-05, 05d-09.
- Meta and Google TPU deal reported by press: omitted (gap 3 of 05a).
