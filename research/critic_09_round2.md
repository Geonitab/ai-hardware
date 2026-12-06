# Critic, Chapter 9 (Memory), round 2

Date: 2026-12-04. File reviewed: `docs/09_memory.md` after revision round 1. Read: QUALITY_RUBRIC (all), WRITING_PLAN section headings, `critic_09_round1.md`, `revision_09_round1.md`, the chapter in full, `claims_09_a.md` rows C9A-34 to C9A-68, `claims_08_b.md` and `bibliography_08_b.md` for source 839, `open_issues_09.md`. The chapter was not edited. `bookengine` is not installed in this shell, so no engine test and no `fetch_eu_law` call was run by the critic; items 4 and 5 are marked accordingly.

## Round 1 objections: were they truly resolved

All 16 substantive round 1 objections are resolved in substance (1 to 3, 5 to 7, 9 to 16 fully; 4 in part, see item 3 below; 8 in part, see item 2). Cosmetic round 1 items 17, 19, 20, 22 are resolved; 18, 21 and 23 are conceded and acceptable.

## Arithmetic and artefact recomputed (all in Python)

- Worked example at 10 per cent reserve: 436 GB free; 10, 40 and 162 sequences; step 21.25 ms (128K) and 21.45 ms (8K); 47.1 and 46.6 tokens per second per sequence; 471 and 7,550 per node; batch 1 6.8 ms and 146 per second; batch 5 13.2 ms, 75.5 and 378; compute floor at batch 162 is 2.87 ms; ridge point 295; 15 and 20 per cent give 9 and 8 (128K), 37 and 34 (32K); zero reserve 11, 46, 186. All reproduce.
- Table 9.5: H200 20 / 26.0 ms / 769 / 326 / 26.4; Blackwell Ultra 45 / 32.4 / 1,389 / 720 / 32.4; Rubin at 19.2 TB/s 13.5 ms, 3,335 per node, 11.8 ms at 22 TB/s. Ratios 4.5 and about 3. All reproduce.
- Tables 9.3, 9.4, 9.7 and the ratios (23.9, 29.4, 36.0, 22.5, 15.0, 13.1 ms; 1.76 per cent, 56.9; 8, 9.8, 31, 41 : 1; 389 GB/s; 10.7 and 85.9 ms; 3.0 and 3.33 TB/s; 23 and 4.7 times) reproduce.
- YAML parses; every `derived` value and both checks agree with the worked example.

## Objections

1. **SUBSTANTIVE. Rubric 25 and 26.** Table 9.5 last row and the sentence below it ("at its lower listed bandwidth"). The row models an eight-GPU Rubin node at 19.2 TB/s, but the chapter's own Table 9.3 gives the eight-GPU HGX NVL8 board at 130 TB/s, 16.25 TB/s per GPU (derived), which is the lower listed figure and the actual eight-GPU configuration. At 16.25 TB/s the 128K floor is 15.9 ms and node throughput about 2,820 tokens per second, not 13.5 ms and 3,335 (about 18 per cent optimistic). The row and the later "13.5 ms" in "What this means" are therefore not at the lower bound, and the claim "lower listed bandwidth" is false. Resolution: use 16.25 TB/s for the eight-GPU row (or show both rows, 16.25 and 19.2), and correct the sentence and "What this means".

2. **SUBSTANTIVE. Rubric 16 and 17.** (a) Products section: "the Rubin specification would reverse the rise (*expected*, basis NVIDIA's specification)". A vendor specification of an unverified product is neither a stated trend nor a decided instrument, so *expected* is not earned; the same point was raised in round 1 item 11 and only the "What this means" sentence was fixed. (b) "What this means", last sentence: "would shift the balance back towards capacity (the book's inference, conditional on delivery)" carries none of the three labels. Resolution: label both as *speculation* (basis NVIDIA's specification, delivery unverified) or as *expected* with an instrument or trend named; apply one label to each.

3. **SUBSTANTIVE. Rubric 2 and 8.** Proposition 2: "The tiers differ in capacity and bandwidth by one to two orders of magnitude (8 to 41 ...)". Table 9.7 supports only bandwidth. Capacity ratios in the same table are 5 (480 against 96 GB) and 1.3 (17 against 13.4 TB), the same order. CXL and NVMe have no bandwidth in the evidence. Energy rests on one 2014 DRAM source. The round 1 fix over-corrected in the other direction. Resolution: state "bandwidth falls by a factor of 8 to 41 between HBM and the CPU tier while capacity rises by a factor of 1.3 to 5", scope the Answer in brief to the coherent LPDDR5X tier ("Tiering adds capacity at a bandwidth lower by 8 to 41" currently reads as covering CXL and NVMe, which have no figure).

4. **SUBSTANTIVE. Rubric 18.** Europe, first paragraph. (a) Ledger C9A-51 describes Article 5(a)(ii) as the Initiative's "design objective"; the chapter calls it "operational objective 1" and 5(b)(i) "operational objective 2". One of them mislabels the objective. (b) "commits no DRAM or HBM capacity" is a negative statement with no ledger row; C9A-67 supports only the structure of Article 1(1) and Articles 13 and 14. (c) The Chips Act 2.0 sentence rests on a Commission page and a Parliament summary, the proposal text unopened (stated). I could not re-run `fetch_eu_law get 32023R1781 --article 5` in this shell. Resolution: re-run it, make C9A-51 and the text agree on the objective wording, add a ledger row (or soften to "the articles read name no DRAM or HBM capacity") for the negative.

5. **SUBSTANTIVE (low). Rubric 8 and 12.** Table 9.7 and the paragraph below it: "14 TB/s over 36 CPUs, derived" and 389 GB/s. The figure 36 Grace CPUs appears in the ledger only as a note on C9A-39 for the GB300 page (source 915), while the chapter cites the GB200 page (913) for the rack row. No row ties 36 CPUs to 913. Resolution: add a row for 36 Grace CPUs and 14 TB/s on 913, or cite 915 for the count.

6. **SUBSTANTIVE (low). Rubric 10 and 12.** Table 9.3 Rubin row and Table 9.5. C9A-35's own limitation says the 19.2 TB/s and 1,400 TB/s figures were "read from the spec table through a summarising fetch", and its quote column ("ramping into full production") does not contain them. Table 9.5 now rests on this one number. Resolution: re-read the NVL72 page verbatim and put the exact quoted cell in the quote column, or mark the figure in the text as read through a summary.

7. **COSMETIC. Rubric 3 (limits).** Table 9.5 commentary. "Per-user speed at a full batch falls" is a consequence of the fill-the-memory policy: at a fixed 10 sequences the Blackwell Ultra floor is (140 + 429.5) / 64 = 8.9 ms, faster than the H100's 21.2 ms. The words "at a full batch" carry this, but a reader skimming the table can take it as a regression of the generation. Resolution: add the fixed-batch figure in one sentence. The table also sizes BF16 on Blackwell where lower precision is usual (the limits paragraph covers FP8 in general).

8. **COSMETIC. Rubric 29.** Rounding. 569.5 / 26.8 is exactly 21.25 ms; the chapter, table and YAML print 21.2 while 47.1 tokens per second follows from 21.25. Round half up (21.3, 47.1 stays) or print 21.25 once.

9. **COSMETIC. Rubric 9 and 23.** Practical guide step 6: "never for the per-token attention read" is stronger than the chapter's own caveat that prefetch, offload and sparse reads (H2O, E4) change the picture. Resolution: "not for the per-token attention read unless a measured result at the same context and batch shows it serves the latency target".

10. **COSMETIC. Rubric 29.** Line on OPT-13B: "800 KB" is 800 KiB (819,200 B), as the later sentence implies; the revision note says this was stated but the text still reads KB at first mention. "Hot Chips on a Sunday, 2026-08-23 by inference" is a writer inference placed in the Observable list; say "reported on 2026-08-24, so the talk was on or before that date".

11. **COSMETIC. Rubric 12 (source 839 cross-use).** Source 839 exists only in the Chapter 8 bibliography fragment. Title, URL and date match Chapter 9's Sources entry; Chapter 8's ledger rows (C8B-17-r1, C8B-48) concern co-packaged optics, and the Rubin ramp claim is covered only by C9A-63. No contradiction found. The integrators must keep one entry (the engine refused a duplicate 949) and run `renumber_sources --check` once both chapters are in; if Chapter 8 later drops 839, Chapter 9 still cites it and the entry stays.

12. **COSMETIC. Rubric 27.** Pointers from Chapter 9 to Chapter 2 (KV cache, roofline) and to Appendix A remain unresolved (round 1 item 23, recorded in open_issues_09.md). Integrators to confirm before release.

## Counts

12 objections: 6 SUBSTANTIVE (items 1 to 6, of which 5 and 6 are low), 6 COSMETIC (items 7 to 12). Substantive objections remain, so the chapter cannot close in round 2. None of them concerns the core argument; all concern the Rubin row, labels, one proposition, one legal attribution and two traceability gaps.
