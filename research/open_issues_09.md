# Open issues, Chapter 9 (Memory), draft of 2026-12-04

## 1. Facts the ledger lacked or could not verify (not stated as fact in the chapter)

- JEDEC standards (HBM3, HBM4, GDDR7, LPDDR6) are read from trade-press reproductions of JEDEC press releases (jedec.org returned 403). Re-check against jedec.org before print. No JEDEC row for HBM3E exists, so Table 9.2 gives HBM3E from vendor pages only. DDR5 and LPDDR5X standard figures were not verified and are omitted; LPDDR6 data rates and densities are not given.
- AMD primary pages (503): MI325X, MI355X and MI455X figures rest on press (E5); MI300X is not in the chapter. MI455X bandwidth (23.3 TB/s) is not confirmed against an AMD document and the ledger mentions a different figure in unopened press.
- Rubin status (revision round 1, as of 2026-12-04). Sources and what each says: NVIDIA release of 2026-05-31, shipments "set to begin starting this fall" (E4, C9A-37); NVIDIA blog of 2026-07-21 (source 839, in the Chapter 8 fragment), "Vera Rubin NVL72 production is ramping up with racks running at partners CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure and Nebius" (E4, C9A-63); GCN of 2026-08-04, which relays that NVIDIA told reporters on 2026-07-21 that systems are shipping to named customers (E5, C9A-64); NVIDIA HGX page read on 2026-12-04, undated, "shipping Vera Rubin-based systems", and NVL72 page "Available Now" (E3, C9A-65). Residual uncertainty: no delivery count, no customer-confirmed production deployment opened, and the one cloud-operator release found in search results (CoreWeave, 2026-09-30, via HPCwire) returned HTTP 403 and was not read or used. All the dated sources trace to NVIDIA's own statements. Three bandwidths remain for one GPU generation (19.2 TB/s NVL72 page, 22 TB/s HGX page, 130 TB/s for eight GPUs = 16.25 each, derived); NVIDIA's own pages do not reconcile them. Possible check for a later pass: with 288 GB as eight 36 GB stacks (an assumption), 19.2 TB/s is 2.4 TB/s per stack and 22 TB/s is 2.75 TB/s, pin speeds near 9.4 and 10.8 Gb/s on a 2048-bit interface, below the vendors' 11 Gb/s. Not used in the chapter. The chapter draws no inference from the absence of delivery evidence for the MI455X.
- Samsung HBM4 "3.3 TB/s": the chapter notes that 11.7 Gb/s on 2048 bits gives 3.0 TB/s and 3.3 TB/s corresponds to 13 Gb/s (derived by the writer; assumes the JEDEC 2048-bit interface applies to Samsung's part).
- HBM energy per bit: no peer-reviewed figure found. Horowitz (2014) is the only energy source; the chapter states no joules per token for memory. The >20 pJ per bit conventional-I/O remark in row C9A-11 is not in the quoted passage and was left out.
- HBM market share by maker: none found (only total-DRAM shares, TrendForce Q3 2026, and forecasts). Counterpoint (937) and the TrendForce HBM4 share target (938) are in the bibliography but not cited.
- The origin of the term "memory wall" (Wulf and McKee, 1995) was not opened and is not cited; the chapter uses the term as Gholami and colleagues' title does and does not attribute its introduction.
- The bandwidth evidence (Recasens, Yuan) covers models up to Llama-2-13B on one GPU, and Pope is analytical; no measurement of a 70B-class model at long context was found, and the chapter says so in the Answer in brief and the Summary. MLPerf Inference results on decode: not searched to the primary tables. The bandwidth argument rests on one E1 measurement (small models, one H100, peer review not verified) and E5 analytical work. A long-context E1 measurement at 70B scale is the most valuable missing evidence.
- DeepSeek-V2: the stated 128K context is now in the ledger (C9A-59; the configuration file allows 163,840, C9A-60). The parameter count is not, so the Appendix A script returns no node fit for it.
- Llama 3.1 70B and 405B exact parameter counts: sizing uses nominal 70 and 405 billion. The 405B configuration file was not opened.
- NVLink-C2C direction split of 900 GB/s: not stated; the chapter uses only the stated total and does not use a one-direction rate.
- European HBM or DRAM producer: none found in the ledger; this is an unverified negative and the chapter says so. ESMC, Infineon, ST, GlobalFoundries, Intel European sites and Fraunhofer capacity beyond the ISIT release were not opened. The Chips Act 2.0 full proposal text was not opened; whether it repeals Regulation (EU) 2023/1781 is unconfirmed.
- Revision round 1 dropped sources 920 (Grace CPU row), 930 (MI325X forecast), 939 (CoWoS gap, a Chapter 20 subject) and 966 (Williams et al.) from the chapter; they remain in the fragments and `renumber_sources` removes them. Sources 938 (Samsung HBM share target) and 960 (H2O) are now cited. imec 2,000 m2 cleanroom report (946) was dropped from the text to save length; it remains in the bibliography fragment but is uncited.
- Gholami figures (3.0x, 1.6x, 1.4x, 60,000x, 100x, 30x, 410x) were read from the arXiv extended version, not the IEEE Micro text; re-read against the abstract before print (ledger C9A-13 and C9B-01 to 03).
- Peer-review venues of KIVI, FlexGen, LMCache, DeepSeek-V2, Mind the Memory Gap and the roofline survey are not verified; the chapter grades them E4 or E1/E5 as the ledger does.

## 2. Sources in the bibliography fragments that the chapter does not cite

903 and 904 duplicate 952 and 953 (same papers; the chapter cites 952 and 953); 937, 938, 946 and 960 are uncited. `renumber_sources` will remove uncited entries at integration.

## 3. Decisions for the integrators

- Chapter 2 is assumed to define the KV cache and the roofline; Chapter 9 gives one reminder sentence and a pointer. As of 2026-12-04 `docs/02_*.md` has no such definition and `docs/28_appendix_a_code_examples.md` has no Chapter 9 entry: the integrators confirm both, and `research/appendix_a_09.md` is the entry text.
- Reserve: the worked example, the YAML and Appendix A carry a 10 per cent reserve (assumption); 0.0 gives the ceiling of 11, 46 and 186 sequences. Table 9.5 (H200, Blackwell Ultra and Rubin nodes) assumes eight-GPU nodes; the Rubin row is a vendor specification.
- The Chips Act paragraph was re-read with `fetch_eu_law get 32023R1781 --article N` for N = 1, 5, 13 and 14 (C9A-67). Chips Act 2.0 text still not opened.
- Chapters 10, 11, 14, 20, 21 and 24 are referred to by number for precision, interconnect, supply, cost and the decision method. Check the references when those chapters are written.
- `### Across the usage modes` and `### Nordvik Region and Hansa Mutual` sit under the H2 "From sizing to practice" with the practical guide and the artefact, before `## Summary`.
- Illustrative identifiers used: HWD-NR-0901, HWD-HM-0901, TKL-NR-0901. No fact was added to `docs/EXAMPLE_ORGANISATIONS.md`; Nordvik's 40 concurrent sessions at 32K tokens and Hansa's byte-per-element change are marked assumptions.
- Part III introduction (`docs/part_iii_memory_numbers_networks.md`) belongs to the owner of Chapter 9 and was not written in this task.
- The draft was checked in a throwaway copy with the bibliography fragments merged: no citation-label, anchor or numbering problem in 09_memory.md; remaining test failures are in chapter 08 and in stub chapters. `docs/images/diagram_09_memory.png` was rendered and passes the readability check. `docs/08_beyond_digital_silicon.md` and an unrendered `diagram_08` appear modified or untracked in the working tree from another writer and were not touched.

## 4. Traceability map: proposition to ledger rows

1. Wall: C9B-01 to C9B-04, C9A-13, C9B-34, C9B-39, C9B-40, C9B-37.
2. Tiers and energy: C9A-10 to C9A-12, C9A-17 to C9A-19, C9A-07 to C9A-09, C9A-38, C9A-39, C9A-30, C9A-33, C9A-35, C9A-36.
3. Generations and products: C9A-63 to C9A-65, C9A-68, C9A-01 to C9A-06, C9A-20 to C9A-26, C9A-29 to C9A-44, C9B-59; derived full-read times and ratios are the writer's arithmetic.
4. Cache sizing: C9B-09 to C9B-25, C9B-26, C9B-05, C9B-06, C9B-08, Worked sizing inputs.
5. Capacity or bandwidth: C9A-59, C9A-60, C9A-66, C9B-03, C9B-05, C9B-28, C9B-30, C9B-33, C9B-35, C9B-36, C9B-37, C9B-38, C9B-42, C9A-49, Worked sizing inputs.
6. Tiering: C9B-29 to C9B-32, C9B-41 to C9B-58, C9A-39, C9A-50.
7. Concentration and Europe: C9A-47, C9A-61, C9A-62, C9A-67, C9A-27, C9A-28, C9A-45, C9A-48, C9A-49, C9A-51 to C9A-58, C9B-55, C9B-56.

## 5. Derived numbers to re-check by the it-architect

Per-token and per-sequence cache sizes, the 10, 40 and 162 sequences per node at a 10 per cent reserve (11, 46 and 186 at zero), step floors of 21.2 ms and 21.5 ms, 471 and about 7,550 tokens per second per node, 47.1 tokens per second per sequence, batch 5 at 128K (13.2 ms, 378 per node), the compute floor of 2.9 ms at batch 162, Table 9.5 (H200, Blackwell Ultra, Rubin nodes), the ratio 16, 3.1 times the weight bytes, the 23 and 4.7 times FLOPS-to-bandwidth gaps, 389 GB/s per Grace CPU, 12 tokens per second at 85.9 ms, the 295 FLOP per byte ridge point (assumes dense BF16 is half of 1,979 TFLOPS), full-read times (23.9, 29.4, 36.0, 22.5, 15.0, 13.1 ms), the HBM4 3.0 TB/s at 11.7 Gb/s, ratios 8:1, 31:1 and 41:1, 10.7 ms and 85.9 ms reads, the Nordvik 569.5 GB and 21.2 ms (40 sessions fit at a reserve of 10 per cent or less; 37 and 34 at 15 and 20 per cent). All were recomputed in Python on 2026-12-04, and `research/appendix_a_09.md` reproduces the sizing table.
