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

## Round 2 (2026-12-05; critic 13-24, editor rows for file 13)
Applied (docs/13_training_hardware.md):
- Critic 13: research question narrowed; European question moved to a second sentence (heading kept). Critic 14: opening now says the chapter bears on T0 and T1 (T1 is tested in Chapters 4 to 8, 12, 14 per Chapter 1) and reports on T3, whose premises Chapters 16 and 17 test; *expected* given its basis (vendor cadence).
- Critic 15: 38% to 56% split into completed runs (38% to about 47%) and vendor-run benchmarks (up to 56%) in Answer, proposition 2, MFU paragraph, Summary.
- Critic 16: the critic is half right. 380 x 0.9 = 342 explains the low end only; 430 x 0.9 = 387 does not reach 342. Text now says so, notes the hour definition, and marks the residual unverified.
- Critic 17: T0 verdict reworded: the chapter supplies no test of T0; PaLM (46%) to Llama 3 (38% to 43%) pattern stated and refused as a trend (formula, precision, denominator, hardware). Status stays open.
- Critic 18: (a) correct, the DGX H100 10.2 kW maximum covers host CPUs, memory, NICs and fans (NVIDIA DGX guide, as cited; not re-fetched today): text corrected, bias now the NVLink switch trays only and direction unknown. (b) "like-for-like" removed. (c) Partly: 1.72 to 2.25 is at the 90 kW cap, an inference-workload figure, a different input; the Summary now says 1.3 to 1.6, and 1.7 to 2.3 with the cap, a bracket of boundary choices.
- Critic 19: ratios labelled with numerator and denominator rows (arithmetic confirmed: 2.80, 3.68, 4.61).
- Critic 20: shares stated as measured (Google training 40%, Meta 20%), predating LLM serving; non-developer clause marked as the book's reasoning, resting on HWD-NR-1301. Proposition 6, Answer, Summary, practical conclusion item 6 left consistent (item 6 unchanged text: already says plan decides).
- Critic 21: 5-minute restart, M of 3.1 h, exponential failures carried into proposition 3 and recommendation 3; Meta above 90% at undisclosed cost.
- Critic 22, 23: step 2 notes the literal text favours total parameters and the provider keeps its reasoning; step 3 labelled the book's check. Critic 24: HWD-NR-1301 called a training-run plan, HWD-NR-2501 named for demand, allocation claim made a question, Hansa wording "assumes ... added by Chapters 13, 22 and 25".
- Editor: table header "Preferred placement"; Tables 13.1 to 13.11 captions added (13.5 absorbs the "Source for all rows" sentence); Figure 13.1 caption ends "Illustrative. Source: ..."; 13:235 and 13:252 labelled *expected* (start of the Sweden installation not verified on 5 December 2026); "decides" to "determines" (compliance lead).
Rejected / not changed: critic 25 (research/appendix_a_12.md) is outside my files. Editor 8 and 10 (acceptable passive and planning question). Table caption sources are summary-level; rows carry the citations.
Trims for length (no argument dropped): answer sentence on JUPITER, root-cause misprint aside, Kokolis 1.7x remark, non-EuroHPC list, GPT-3 cross-check detail, others.
Final prose2: 6,985. format_citations --check: only 16_power_and_cooling.md (source 3280), not mine; audit_references: nothing for 13; validate_figure_captions passes.
