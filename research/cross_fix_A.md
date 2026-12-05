
## From the Chapter 1 and 26 owner (pass 1)
- docs/21_economics.md:198, "Meta writes off buildings over 25 to 30 years against 5 to 5.5 for servers ([141, Alphabet, 2026]...)": source 141 is Alphabet's 10-K; the Meta figure should cite a Meta filing (source 143 is Meta's 10-Q of September 2026 and may carry it) or the sentence should name Alphabet. Evidence: docs/29_references.md source-141 and source-143. Chapter 26 depends on this for T3 (accounting fact).
- docs/17_establishing_a_data_centre.md:286, "the transmission path (4.4 to 7.5 years)": every other place says 4.5 to 7.5. Correct to 4.5.
- docs/27_glossary.md: add the four verdict words (supported, consistent, open, not tested) with the definitions of Chapter 1, section "The verdicts"; remove "supported in part", "weakened", "not supported" if present.
- docs/04_gpus.md summary (T0): "the unit moved to the rack, where the facility binds" states a finding that Chapters 16, 17 and 18 do not establish (V1); Chapter 26 judges the L4/L5 limit at leading deployments open.
- docs/17_establishing_a_data_centre.md:7 and 342, docs/24_choosing_hardware.md, docs/18_energy_supply.md:228: T3 now has the wording in FIX_BRIEF D3; "weakened for the building and against buyer replacement" no longer matches the thesis wording and may be rephrased as "the accounting life of about five to six years is a comparator inside the claim".
- Captions without 'Source:'/'Illustrative' (test_figures): 07_cpus_npus_and_the_edge.md:11, 09_memory.md:9, 19_heat_reuse_and_efficiency.md:9; 30_about_the_author.md:14 has no figure caption.

## For the owner of Chapter 16 (from Chapter 4 verification, 2026-12-05)
- File: docs/16_power_and_cooling.md, passages saying the Vera Rubin power profiles (MaxLPS, MaxQ, MaxP) are "undefined".
- Evidence: the NVIDIA power-shelf datasheet cited as source 840 (227/187/156 kW) describes MaxLPS briefly. Check whether "profiles undefined" still holds and reword to what the datasheet says.

## Failing tests in files not owned by session A (2026-12-05)
- docs/07_cpus_npus_and_the_edge.md:11, 09_memory.md:9, 19_heat_reuse_and_efficiency.md:9: Figure captions lack "Source:" or "Illustrative" (test_figures.py::test_captions_name_a_source). Add one.
- docs/30_about_the_author.md:14: the author photo has no "*Figure N.N: ...*" caption within three lines.
- test_book_filter.py::test_latex_has_captions_lists_and_index also failed on the base branch before any change; not investigated (likely the LaTeX toolchain in this container).
- Chapter 21:198 cites source 141 (Alphabet 10-K) for Meta's 25 to 30 year building life and 5 to 5.5 year server life; the Meta 10-Q (source 143) did not state them in the part read. Chapter 26's T3 accounting-life row drops to "consistent" if this cannot be sourced.
- Chapter 17:286 says "4.4 to 7.5"; everything else says 4.5 (integration note F5).
- Glossary (docs/27_glossary.md) needs the four verdict words supported, consistent, open, not tested.
- Chapters 7, 11 and 17: align evidence grades with Chapter 2's new rule (filings E2, preprints E4 until peer review).
