# Revision, Chapter 9 (Memory), round 1

Date: 2026-12-04. Inputs: `research/critic_09_round1.md`, `research/factcheck_09_round1.md`. Prose (citations stripped, Sources excluded) went from 7,476 to 7,819 words (+343) after cuts of Table 9.3 rows, the CoWoS line, Williams, the HBF sentence and several trims. New ledger rows C9A-59 to C9A-68; bibliography source 950 added; the NVIDIA blog of 2026-07-21 is cited as 839 (Chapter 8 fragment; the engine refused a duplicate 949). Table 9.5 is new, so the old 9.5 and 9.6 are now 9.6 and 9.7.

## Critic objections

1. **Fixed.** Table 9.5 sizes eight-GPU H100, H200, Blackwell Ultra and Rubin nodes (Rubin labelled as vendor specification). The research question now asks about per-user token rate and node throughput.
2. **Fixed.** A 10 per cent reserve runs through the worked example (10, 40 and 162 sequences, 21.2 and 21.5 ms), Nordvik, the YAML and Appendix A. Zero reserve is stated as a ceiling and 15 and 20 per cent are given. Nordvik's 40 sessions fit only at 10 per cent or less (37 and 34 at 15 and 20).
3. **Fixed.** The fill-the-memory policy is stated, the step is called a consequence of it, batch 5 gives 13.2 ms, a compute floor (2.9 ms at batch 162) is shown, and a limits paragraph covers all-reduce, achieved bandwidth, full-length sequences, FP8 caches and nominal parameters.
4. **Fixed.** Proposition 2 restated to one to two orders of magnitude for capacity and bandwidth, and one 2014 source for energy. The energy paragraph says no figure exists for HBM, LPDDR5X, CXL or NVMe.
5. **Fixed.** Proposition 1 and the wall section separate trend (ridge point) from arithmetic intensity (decode). The fivefold discrepancy (about 23 against 4.7 times) is stated, and Gholami's FLOPS series was checked in the arXiv text: normalised to an R10000, no precision stated (C9A-66).
6. **Fixed.** The small-model limit and the lack of 70B-class long-context measurement are in the Answer in brief, the evidence section and the Summary. "Cost" is dropped from the concession; the cost side is stated as not computed.
7. **Fixed.** "Per-user token rate" and "node throughput" are used consistently; capacity is conceded for node throughput and rejected for per-user rate.
8. **Fixed.** Rubin: each dated source is stated exactly (2026-05-31 release, 2026-07-21 NVIDIA blog, 2026-08-04 trade report relaying NVIDIA, undated HGX and NVL72 pages read 2026-12-04), with grades E3 to E5. "Slippage" wording removed; MI455X absence of delivery is called a search result. Micron is "Micron's statement". The status is recorded as shipping by NVIDIA's account, not independently verified. Residual uncertainty is in `open_issues_09.md`.
9. **Fixed.** Proposition 7 and the section reworded to DRAM shares and the one HBM target (source 938, E5); the packaging-dependence sentences were cut, leaving the JEDEC thickness link.
10. **Fixed for (a), (c); partly rejected for (b).** (a) The 85.9 ms read is stated as about 12 tokens per second per sequence, not interactive without prefetch, offload or eviction, with H2O (E4) named. (b) The 41 : 1 versus 31 : 1 difference is explained (389 GB/s per Grace CPU, derived) and the HBM3e variant given as 9.8 : 1; rejected that 9.8 falls outside "8 to 41", because it lies inside it. (c) The fact-check matched the GB200 page (913), which is the only page the chapter cites for the 17 TB at 14 TB/s.
11. **Fixed.** The "tilts the balance" inference moved to "What this means", marked as the book's inference conditional on delivery. The results paragraph of the worked example is now conditional on the policy.
12. **Fixed.** Summary: T1 "illustrated, not independently tested" with the reason; T0 "supported at small batch and open at long context".
13. **Fixed.** Article 1(1), 5, 13 and 14 re-read with `fetch_eu_law` (C9A-67). The description now names the three measures and attributes Articles 5(a)(ii) and 5(b)(i) to the Initiative, as examples of content.
14. **Fixed.** Packaging cut to one pointer to Chapter 20 plus the evidence for T5; the CoWoS line is gone; 63 per cent appears once.
15. **Fixed.** HBM4E production is *expected*, with Samsung's sampling as the basis and no source date. *Speculation* is kept for successors beyond HBM4E and CXL 4.0 devices.
16. **Fixed.** The usage-modes column is headed "Assumed memory pattern" and both columns are stated to be the book's assumptions.
17. **Fixed.** JEDEC rows read "E2, trade-press reproduction"; the DDR5 row is "a qualitative statement".
18. **Fixed in part, conceded in part.** The MI325X row is removed (the 2024 forecast), and MI355X wording follows the fact-check. Several "not stated" availability cells remain, because no opened source states a year; the preface says so.
19. **Fixed.** Table 9.1 and the SRAM paragraph name Intel (18A) and TSMC (N2) per source 935 (C9A-61).
20. **Fixed.** Caption and diagram: no bandwidth shown for CXL and NVMe, the "8 to 22 TB/s" range is gone (HBM node reads 8 TB/s Blackwell Ultra), GDDR7 is labelled an alternative to HBM. PNG re-rendered; readability passes.
21. **Fixed in part, conceded in part.** Serial commas added in the research question and the clear prose lists; not every list in tables and parentheses was swept. 2008 and 2009 are both stated for Williams (later cut with the sentence). 800 KiB is stated. The DDR4 window is fixed (2022 to 2025). The source's note that all memory prices surged in 2026 is not added; the windows are described as differing.
22. **Fixed.** Bibliography author fields changed so that `format_citations` yields "Ma & Patterson", "Patel & Ahmad", "Benavides & Wagh", "NVIDIA, n.d." and "European Parliament and Council"; `format_citations --fix` applied in the throwaway copy and the chapter updated; `--check` finds no problem in Chapter 9.
23. **Conceded in text.** The pointers to Chapter 2 and to Appendix A are not mine to create; recorded in `open_issues_09.md` for the integrators. `research/appendix_a_09.md` is the entry text, updated to a 10 per cent reserve and re-run.

## Fact-check findings

1. DeepSeek-V2 context: **fixed** (128K by the authors, E4, C9A-59; configuration file 163,840, C9A-60).
2. DDR4 window: **fixed**.
3. CXL 768 GB/s: **fixed** (bundled port; one x16 link is 256 GB/s raw per direction, derived, C9A-62).
4. MI355X availability: **fixed** (rolling out, broad availability planned, no later delivery evidence).
5. Rubin status and the 130 TB/s figure: **fixed** (see objection 8, C9A-63 to C9A-65).
6. Moore: **fixed** (C9A-61).
7. Chips Act 5(a)(ii) and 5(b)(i): **fixed**, framed as examples of content (see objection 13).
8. Citation labels: **fixed** (objection 22).
9. Source 925 title: **fixed** in the fragment (page headline). Other slug-derived titles (905, 907, 909, 923, 924, 939, 946 to 948) were not re-read from pages; recorded as open.
10. JEDEC primary pages: **conceded in text** (the caveat stays; re-check before print).
11. H100 HBM type: **fixed** (HBM3, named for the NVL variant, C9A-68).

## Checks run in a throwaway copy

`integrate_refs.py` (source 950 added, 0 problems for Chapter 9), `format_citations --check` (clean for Chapter 9; one problem in Chapter 8, not mine), `audit_references` (no malformed citation or missing anchor), `validate_diagram_readability` (all four diagrams readable), YAML blocks parse and recompute, `bookengine test -q` (failures only in Chapter 8, stub chapters and the build filter). `docs/29_references.md` restored with `git checkout`.
