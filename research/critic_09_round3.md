# Critic, Chapter 9 (Memory), round 3

Date: 2026-12-04. File reviewed: `docs/09_memory.md` after revision round 2 (not edited). Read: QUALITY_RUBRIC, WRITING_PLAN sections 0 and 1, `critic_09_round2.md`, `revision_09_round2.md`, the chapter in full, ledger rows C9A-35, 51, 69 to 72, EXAMPLE_ORGANISATIONS profiles. `bookengine` and `fetch_eu_law` were not run by the critic; the Article 5 text is taken from the ledger's record of the writer's re-read.

## Round 2 objections: truly resolved?

All six substantive round 2 objections are resolved. Item 1 (Rubin row): the HGX NVL8 row at 16.25 TB/s per GPU is added and "lower listed bandwidth" is now true. Item 2 (labels): both statements now carry *speculation* with basis. Item 3 (proposition 2): bandwidth 8 to 41 times lower, capacity 1.3 to 5 times higher, scoped to the coherent CPU tier. Item 4 (Chips Act): 5(a) is operational objective 1, 5(b) objective 2, the negative is scoped to Articles 1, 5, 13 and 14 and has row C9A-70. Item 5 (36 Grace CPUs): row C9A-69 on source 913. Item 6 (Rubin cells): quote column of C9A-35 holds the verbatim cells. Cosmetic items 7 to 10 are fixed; 11 and 12 are conceded and are integrator tasks.

## Recomputation (Python)

- Worked example: free 436 GB; 10, 40, 162 sequences; floors 21.25 ms (128K) and 21.45 ms (8K); 47.1 and 46.6 tokens/s per sequence; 471 and about 7,550 per node. 15 and 20 per cent give 9, 8 (128K) and 37, 34 (32K). All reproduce.
- Table 9.5 all rows: H100 10 / 21.25 / 471 / 162 / 21.45; H200 20 / 26.0 / 769 / 326 / 26.4; Blackwell Ultra 45 / 32.4 / 1,389 / 720 / 32.4; Rubin at 130 TB/s 45 / 15.9 / 2,822 / 720 / 15.9; at 153.6 TB/s 13.5 ms / 3,335. Fixed-batch 8.9 ms (8.898) reproduces. Ratios 4.5 and about 3 hold.
- Nordvik case: 429.5 + 140 = 569.5 GB; 569.5 / 26.8 = 21.25 ms. Reproduces.
- YAML parses in structure and every `derived` value agrees with the worked example; both checks consistent.
- Ledger rows C9A-69 to 72 match the text: 389 GB/s (14 TB/s over 36), Article 5 wording, Micron 2027 relayed via TrendForce (E5), CoreWeave second-hand and unused as a figure. No mismatch.

## Objections

1. **SUBSTANTIVE (low). Rubric 21.** Summary, second paragraph: "T1 is illustrated, not independently tested". The rubric requires each Summary to say supported, weakened or open for each tested part. T0 ("supported at small batch and open at long context") and T5 ("open") comply; T1 uses a fourth word. Resolution: "T1 is supported for one model on one node family and open beyond it, because no independent test of fit across models or nodes was found".
2. **SUBSTANTIVE (low). Rubric 17 and 25.** Summary: "The sizing is an upper bound on per-user rate at peak bandwidth, graded E5." The body labels the sizing "(derived, peak)" and never states E5; the opening says every figure carries a grade. The grade first appears in the Summary. Resolution: state "derived from E3 specifications, graded E5 as the book's own estimate" in the worked-example limits paragraph, or drop the grade from the Summary.
3. **COSMETIC (borderline, rubric 16). Trends section, Observable list.** "with volume into 2027" for the MI455X sits under *Observable*. The press report is observable; the volume plan is a future statement from AMD via press. Resolution: move "volume into 2027" to the *Expected* list with AMD named, or write "reported as planning volume into 2027". The Samsung HBM share target "by year-end" (Packaging section) is flagged as a target but has none of the three labels; add *expected* (E5, a target) or "a target, not a forecast".
4. **COSMETIC. Rubric 5. Scope statement.** "The chapter reports no measured tokens per second" is not literally true: FlexGen's 1 token per second for OPT-175B, and the throughput multiples of Mooncake, LMCache and H2O, are reported. Resolution: "The chapter derives no measured tokens per second of its own and reports no audited result for a 70B-class model at long context; the tokens-per-second figures cited are author-reported (E4)".
5. **COSMETIC. Rubric 23.** "Floor" is used for the minimum a standard sets (Table 9.2 readings) and for the lower bound on step time. The senses are far apart and context disambiguates, but the same word sits beside "ceiling" in both uses. Resolution: "the standard is a minimum of what vendors list" in Table 9.2.
6. **COSMETIC. Rubric 29.** Table 9.3 gives the MI355X and MI455X availability as plans whose dates have passed (second half of 2025; end of Q3 2026); the text says no delivery was found. Add "as of 2026-12-04, no delivery evidence opened" to the MI355X cell, which already says it.
7. **COSMETIC. Rubric 27.** Pointers to Chapter 2, Chapter 7 and Appendix A (`28_appendix_a_code_examples.md` exists) remain for the integrators, as in `open_issues_09.md`. The source 839 single-entry and `renumber_sources --check` task also stays with the integrators.

## Checked and found sound

Scope statements are present where needed (opening, Scope paragraph, the "no 70B-class long-context measurement" caveat, the HBM share and CXL no-figure statements). Terms used in two senses: "tier", "batch" (equal to concurrent sequences in decode), "reserve", "peak" and "specification" are used consistently. Counter-position is stated at its best with operator evidence, and the concession is exact. The Europe paragraph attributes to the instrument and article. Nordvik and Hansa facts agree with the canonical profiles.

## Counts and verdict

7 objections: 2 SUBSTANTIVE (items 1 and 2, both low and each a one-sentence fix in the Summary or worked-example limits), 5 COSMETIC (items 3 to 7). A substantive objection remains, so by the stop rule the chapter does not close in round 3. None touches the argument, the arithmetic or the evidence; once items 1 and 2 are fixed, I expect no substantive objection to remain.
