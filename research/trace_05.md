# Trace, Chapter 5: propositions, tables and derived numbers to ledger IDs

As of 2026-12-04. Ledger IDs are rows of `research/claims_05.md` (05a to 05d) and, for GPU-side figures, `research/claims_04.md` (04a, 04c). "Derived" numbers are the book's arithmetic (E5) from the rows named.

## Propositions

| Proposition | Ledger rows |
|---|---|
| 1. Efficiency case is an energy argument; matrix unit no longer separates custom from GPU | 05d-01, 05d-02, 05d-03, 05d-06, 05d-07, 05d-08; 05a-01, 05a-02; 04a-02 (Volta 4x4, source 401); 04a-34 (SIMT, 423); 04a-20 (Blackwell memory, 415); 05a-20 (MXU sizes, 506) |
| 2. In the TPU line memory and fabric changed more than the matrix peak | 05a-04, 05a-10, 05a-11, 05a-13 to 05a-20, 05a-33; derived GB/s per TFLOPS from 05a-13/14 (v4: 1,200 / 275), 05a-16 (v5e), 05a-17 (v5p), 05a-18 (Trillium), 05a-19 (Ironwood); derived 8i against 8t from 05a-33 |
| 3. Price per chip-hour is not a price per token | 05a-29, 05b-18, 05b-19, 05b-20, 05d-33, 05d-34; bandwidths 05a-16 to 05a-19, 05b-08 (Trn2 2.9 TB/s), 05b-12 (Trn3 4.9 TB/s), 04a-13 (H100 3.35 TB/s, source 407), 04a-19 (B200 8 TB/s, source 412); worked example derived |
| 4. Financing and volume decision; no primary NRE figure | 05b-33 to 05b-39, 05b-41, 05b-42, 05b-43, 05b-45; 05d-31; 05d-13 (inventory against contracts) |
| 5. Independent evidence thin | 05d-35, 05d-36, 05d-37, 05d-38, 05d-39, 05d-40, 04c-28 (source 465); 05a-38, 05a-39; 05b-28; 05c-11, 05c-12 |
| 6. Segmentation, not displacement | 05d-10 to 05d-13, 05d-16, 05d-18, 05d-21, 05d-23, 05d-24, 05d-26, 05d-27, 05d-29, 05d-41, 05d-42, 05d-44; 05a-35, 05a-36; 05b-43 |
| 7. Europe: rented service, no European inference results | 05b-04, 05b-05, 05b-24, 05a-29, 05c-21, 05c-23 to 05c-29, 05c-31 to 05c-35 |

## Table rows

| Table and row | Ledger rows |
|---|---|
| 5.1 TPU v1 | 05a-01, 05a-03 |
| 5.1 TPU v2 | 05a-07, 05a-15 |
| 5.1 TPU v3 | 05a-07, 05a-13, 05a-15 |
| 5.1 TPU v4 | 05a-09, 05a-13, 05a-14 |
| 5.1 TPU v5e | 05a-16, 05a-28 |
| 5.1 TPU v5p | 05a-17, 05a-26, 05a-27 (no FP8 figure stated: open issue 9) |
| 5.1 Trillium | 05a-18, 05a-24, 05a-25 |
| 5.1 Ironwood | 05a-19, 05a-22, 05a-23 |
| 5.2 Inf1, Trn1, Inf2 | 05b-01, 05b-02, 05b-03, 05b-09 |
| 5.2 Trn2 | 05b-06, 05b-07, 05b-08 |
| 5.2 Trn3 | 05b-11, 05b-12 |
| 5.3 Maia 100, Maia 200 | 05b-21, 05b-23, 05b-24 |
| 5.3 MTIA v1, 2i, 300 | 05b-26, 05b-27, 05b-28, 05b-30 |
| 5.4 TPU 8t, 8i | 05a-31, 05a-32, 05a-33, 05a-34, 05d-21 (Broadcom shipments, transcript) |
| 5.4 Trainium4 | 05b-14 |
| 5.4 Maia 300 | 05d-27 |
| 5.4 MTIA 400, 450, 500 | 05b-30 |
| 5.4 OpenAI and Broadcom | 05b-33 |
| 5.4 Qualcomm AI200, AI250 | 05c-36, 05c-37 |
| 5.5 CloudMatrix 384 | 05c-06, 05c-10, 05c-11, 05c-13 |
| 5.5 Ascend 950 | 05c-01, 05c-02, 05c-03, 05c-05, 05c-07 |
| 5.5 Ascend 960, 970 | 05c-04, 05c-09 |
| 5.5 Alibaba, Baidu | 05c-21, 05c-22 |
| 5.6 Design choices | 04a-34, 04a-02, 05a-20, 05b-08, 05b-12, 05b-21 to 05b-24, 05b-27, 04a-20, 04a-26, 05a-19, 05a-33, 05b-11, 04a-22, 05a-19, 05a-21, 05b-09, 05b-22, 05b-31, 05d-35 to 05d-37, 04c-23, 05a-39, 05d-12 |
| 5.7 Bandwidth ceiling | 05a-16 to 05a-19, 05a-29, 05b-08, 05b-12, 05b-18, 05b-19, 04a-13, 04a-19; arithmetic in `research/appendix_a_05.md` A.5.1 |
| 5.8 What is not public | 05b-45, 05b-37, 05d-12, 05d-35, 05d-36, 05b-13, 05d-27, 05a-gaps 13, 05b-30, 05b-10, 05b-16, 05a-19, 05b-11, 05b-12, 05d-39, 05d-40, 05b-28, 05c-07, 05c-13, 05c-14 |
| Usage modes table | 05b-28, 05b-43 (Mode 0); 05d-42 (Mode 1); 05d-27 (Mode 2); 05a-31 (Mode 3); 05a-29, 05b-19 (Mode 4); 05a-29 (Mode 5) |

## Derived numbers in the text

| Number | Derivation | Rows |
|---|---|---|
| About 11.7x peak, 9.0x bandwidth, 12x capacity, 36x pod (v5e to Ironwood) | 2307/197; 7380/819; 192/16; 9216/256 | 05a-16, 05a-19 |
| 4.4, 4.2, 6.0, 1.8, 3.2 GB/s per TFLOPS | HBM GB/s / bf16 TFLOPS: 1200/275; 819/197; 2765/459; 1638/918; 7380/2307 | 05a-14, 05a-16 to 05a-19 |
| 33% more HBM, 32% more bandwidth, 3x SRAM, 20% lower FP4 peak (8i against 8t) | 288/216; 8601/6528; 384/128; 10.1/12.6 | 05a-33 |
| Trn3 ratio 3.75; Trn2 ratio 1.95 | 2517/671; 1299/667 | 05b-08, 05b-12 |
| Maia 200 over Trn3 FP4 about 4 | over 10,000 / 2,517 = 3.97 or more | 05b-23, 05b-25 |
| Broadcom segment gross margin about 66.9% | (20,839 - 6,892) / 20,839 | 05b-34 |
| About USD 730 billion capex | 200 + 220 + 170 + 140 (midpoints) | 05d-31 |
| At most USD 35 billion per gigawatt | 35 / (more than 1 GW) | 05b-37 |
| About 6.4x NVIDIA Data Center over Broadcom AI revenue | 107.6 / 16.7 | 05d-23 |
| Worked example Table 5.7 | formula in the YAML block; recomputed by the script in Appendix A.5.1 | see above |
| Spread of 12.5%; 607 to 683 GB/s per dollar-hour | (32.05 - 28.49) / 28.49; 819/1.20 to 1638/2.70 | Table 5.7 |
| Ratios 0.42 and 0.45; factor 2.2 to 2.4 | 4.47/10.7455; 5.40/12.00; 1/0.45 and 1/0.416 | 05a-29, 05b-18, 05b-19 |
| At least five v5e chips for 70 GB | 70 GB / 17.18 GB (16 GiB) = 4.07, rounded up | 05a-16 |
| Compute ceiling about 32,960 tokens/s; batch about 313 | 4614e12 / 140e9; 32,957 / 105.4 | 05a-19 |
| European premium on Inf2 10%, 25%, 50%; on TPU 10%, 10%, 30% | 14.28/12.98; 16.23/12.98; 19.47/12.98; 13.20/12.00; 2.97/2.70; 1.56/1.20 | 05b-04, 05a-29 |
| Meta, Alphabet etc. as named | direct from rows | see tables |

## Ledger rows deliberately not used, and why

- 05a-30 (peak bf16 per list dollar): replaced by the bandwidth-based arithmetic of Table 5.7, because peak bf16 per dollar ignores memory and is the wrong ceiling for decode.
- 05a-21, 05a-22 (ICI resiliency, Ironwood "10x over v5p"), 05a-26 (v5p training claim), 05a-37 (customer testimonials): not needed; baselines unstated.
- 05b-17 (Anthropic and Amazon, up to 5 GW and more than USD 100 billion over ten years): only the investment link (USD 5 billion plus up to USD 20 billion) is used; the commitment figures are announcements, not capacity.
- 05b-32 (Meta "every six months or less") and 05b-40 (MediaTek, OV-6): rest on overflow sources without a bibliography number.
- 05c-08 ("large-scale commercial use", no count), 05c-16 (Epoch's 950PR figures, conflict with Huawei's own), 05c-30 (Axelera funding, "largest" is the company's word), 05c-38 (Intel Crescent Island, a GPU, belongs to Chapter 4).
- 05d-14, 05d-15 (Alphabet strategy statements), 05d-17 (NVIDIA 10-Q, no bibliography number), 05d-19 (XPU share 73%, automated transcript), 05d-22 (Marvell data-centre revenue, no custom split), 05d-04, 05d-05, 05d-09 (duplicates of 05a rows).
- Meta and Google TPU deal reported by press: omitted as instructed (gap 3 of 05a).
