# Fix notes C, Chapter 12 (2026-12-05)

## Changed (docs/12_systems_and_software.md)
- Line 3 and line 50, 294: T3 restated as "buildings are slower than the vendor cadence of chips: the site and the power are decided before the chip" (short form of the lead's wording); verdict unchanged (input recorded, not tested).
- Table 12.1 rows GB300 and Vera Rubin: "no rack power" replaced by "Chapter 16"; Vera Rubin status phrase now "NVIDIA states that it has shipped (statement of 2026-11-17, quarter ended 25 October 2026) ...; no delivery count is public" (D1).
- Line 48 (F1, F2): 330 kW per rack and 2.64 MW per eight racks removed as the headline. Now: four 110 kW shelves, three required, NVIDIA calls it N+N; 440 kW installed conversion capacity against the 227 kW MaxP of Chapter 16; 330 kW named as the capacity of the three needed. The 150 kW and 250 kW per rack SU divisions are labelled "the book's division, not a figure stated in either document".
- Manifest and Nordvik case (F7, I1): TKL-NR-1201 and HWD-NR-1201 dropped; manifest uses HWD-NR-2501 and TKL-NR-2501 (Chapter 25, Mode 1 Conversational assistants).

## Verified
- NVIDIA DGX SuperPOD Vera Rubin PDF (source 626), downloaded 2026-12-05: "~2 Megawatts (MW)" TDP per SU; Tier 3, TIA-942-B Rated 3, EN 50600 Class 3; shelf text as quoted above. Match.
- Chapter 16 figures (440 kW against 227 kW, 135 kW) read in docs/16; not re-opened at source by me.
- Chapter 25 record identifiers and Mode 1 read in docs/25.
## Not verified
- 17 November 2026 statement (source 125) not re-fetched; relies on factcheck rounds 1 and 2. No law in this chapter beyond DORA Art 28(8) and Directive 2014/24 (earlier rounds); fetch_eu_law not re-run.
## Cross-fixes
- Chapter 16 line 156: guide says N+N for "three required of four" (arithmetically N+1 at shelf level); suggest "NVIDIA describes it as N+N". Source 626 text above.
- Chapter 25 should list Chapter 12 manifest among its inputs if wanted; no change needed.
## Glossary
- None changed (HWD/TKL-NR-1201 removed from use; check research/glossary_12.md if it lists them).
## Prose count (prose2): 6,999 (ceiling 7,000).
