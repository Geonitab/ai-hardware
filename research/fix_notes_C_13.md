# Fix notes, Chapter 13 (key C, consolidation), 2026-12-05

## Changed (docs/13_training_hardware.md)
- Line 3: T3 restated in the lead's wording (vendor cadence about once a year, expected; accounting life five to six years; site and power decided before the chip).
- MFU section after the table (F13): the 38% to 56% set (all table rows incl. vendor-run Megatron-LM and MegaScale) versus Chapter 2's 21.3% to 46.2% set (PaLM table models plus Llama 3); stated as different sets.
- Energy example (F11): 125 kW provisioned and 90 kW capped kept, labelled provisioned not drawn, inference workload, pointer to Chapter 16.
- MLPerf v6.1 paragraph (D1): "NVIDIA states that Vera Rubin NVL72 has shipped; no delivery count is public" (no date; 17 November not verifiable).
- Summary T3 verdict: "no evidence either way", with the one observation (A100 machine in service since 2021) tied to buyer holding time, not to building times.
- Trims for length: appendix pointers, EPRI mention, Hansa export-control sentence, the 700 W sentence, Epoch/IEA unopened sentence and others; no argument, evidence row or counter-position dropped.
- F7: no change needed; chapter has no TKL-NR-1201/HWD-NR-1201 and no citizen assistant; Mode 4 row concerns fine-tuning (HWD-NR-1301), kept.

## Verified (2026-12-05, primary sources)
- Law (fetch_eu_law, consolidated AI Act): Art 51(2) 10^25, 51(3), 52(1) two weeks, 52(2), 52(6) list, 53(1)(a), 53(2) exception not for systemic risk, 53(5): all match. Reg 2026/150: Art 1 gigafactory definition, 17% CAPEX, recital 6 three to four times: match. fetch_eu_law check ok. 2026/1744 not re-read (Omnibus text has no Art 51 to 55 amendments per grep of toc; not conclusive).
- Llama 3 paper (arXiv 2407.21783): 466/47/419, 78%, >90%, three manual interventions, MFU 43/41/38 and 430/400/380, 1 MB to 4 GB, 2 TB/s, 3.8e25, 15.6T, tens of MW; matches. Note: the paper's text says GPU issues 58.7%, as the chapter says.
- PaLM 46.2/57.8, 6144 TPU v4; Megatron 502 PFLOP/s, 52%, 3072; Korthikanti 56.3, 54.2, 57.0, 41.5; MegaScale 55.2 (59.1 at 3,072), >100 restarts; OPT 147 TFLOP/s on 992; BLOOM 156 TFLOP/s, 384; DeepSeek-V3 2.788M/2.664M GPU-hours, USD 5.576M at USD 2, 2048 H800, 160 vs 50 GB/s, 14.8T, 671B/37B: all match.
- Kokolis (arXiv 2410.21680): MTTF 1.8 h at 16,384 and 0.23 h at 131,072; ETTR 0.9 at about 12,000 GPUs needs about 10 s: match. Gemini report: goodput 85% to 97%: match.
- Llama 3.1 model card: 30.84M, 8,930 t, 39.3M total: match. NVIDIA MaxLPS blog: 125 to 90 kW GB200 (Kimi-K2.5, inference), 136 to 101 kW Vera Rubin (DeepSeek-R1): match.

## Not verified
17 November 2026 Rubin statement; MLPerf dashboard rows; Epoch counts; TOP500/EuroHPC pages; Berzelius status (round 1 only).

## Earlier objections (critic, itarch, factcheck round 1)
All 27 critic, 25 IT-architect and 5+7 factcheck items were confirmed addressed in the text (revision_13_round1.md; spot-checked: bubble 19.0%/5.5%, 4.13e5 hours, 989-based percentages, 56%, both MoE readings, checkpoint exact model, 125/90 kW).

## Cross-fixes
- Chapter 16 owner: NVIDIA's MaxLPS blog (24 Aug 2026) gives Vera Rubin NVL72 provisioned 136 kW reduced to 101 kW with MaxLPS, tested on DeepSeek-R1; Chapter 16 uses MaxLPS as the name of the 156 kW profile. Check the mapping of 156/187/227 kW against 136/101 kW.
- Integrator (I3): EXAMPLE_ORGANISATIONS.md now lists the 512 accelerators; Chapter 13's Hansa paragraph still says "the profile gives no size" (line about Hansa Mutual); change to "the profile assumes 512 H100-class accelerators". Not edited here to avoid length growth.
- Chapter 2 owner: F13 note could name its set (PaLM table, Llama 3).

## Glossary: none changed. Final prose2: 6,981 words (ceiling 7,000). Checks: format_citations --check 0 problems; audit_references no chapter 13 findings; diagram unchanged.
