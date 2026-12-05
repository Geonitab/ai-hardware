# Fix report, key E (Chapters 22 to 25), 2026-12-05

Branch `fix/E`, from `claude/affectionate-cannon-2lx2zq`. Per-chapter detail: `fix_report_E_22.md` to `fix_report_E_25.md`, `open_issues_22.md` to `open_issues_25.md`, the review files `review_E2N_{critic,factcheck,editor}.md`, and the cross-fixes in `cross_fix_E_*.md`.

## What changed
- **Chapter 22 (law):** instruments re-read against the consolidated text (AI Act, EED, Delegated Regulation 2024/1364, CRA, NIS 2, CSRD, WEEE, Swedish statutes). Corrections: AI Act Art 51(3), CRA Art 13(8), EED Art 12(4), the EnEfG 300 kW threshold (it is the § 12(3) validation threshold, not in § 13), miljöprövningsförordningen qualifiers, ellagen 4:5, the Ellag repeal of 2027-01-01, CSRD wave 2 (Directive 2025/794, new source 3404). Prop. 2026/27:20 and :21 re-checked 2026-12-05 (undecided; motions to 9 December). D4: the 2027 reporting year is a design case. T3 and T4 read "open". The Swedish bill's narrowing is labelled the book's reading. Keys `wall` and `meter` renamed. New sources 3401 to 3404.
- **Chapter 23 (operating, securing, retiring):** depreciation table removed and Chapter 21 (Table 21.6) cited (F12). CRA Art 13(8), 13(9), 69, DORA Art 2(3)(b) and the critical-provider list (19 named by the ESAs, neither CoreWeave nor NVIDIA), WEEE wording, NIS 2 mapping, EU export Annex I (replaced by Delegated Regulation (EU) 2026/2288) corrected. Confidential-computing verdict and the decision rule made consistent; T3 is one datum and stays open; the TDX 2023 count removed; the "wall" boundary names resolved; old pre-merge source numbers in the metrics block repaired. No new sources.
- **Chapter 24 (choosing hardware):** the legal sentences (Data Act Art 25, DORA Art 28(8), CRA, Directive 2014/24 Arts 42, 67, 68) match the text. One ledger target (TKL-NR-2501, Mode 1), Chapter 1's verdict words for T1 to T5, screens re-ordered honestly, accounting lives "two to six", 14 providers, xAI "start to finish", Table 24.1 TPU evidence graded E4. Sources 3450 (Meta) and 3451 (Amazon) added, because 141 (Alphabet) had been cited for both.
- **Chapter 25 (practice):** every euro figure recomputed from named inputs and again independently by the fact-checker (scripts in the session scratchpad, not in the repo). F7 to F10, I3, I4, D1, D4, T3 and V7 applied. New findings: at ECB 1.0801 Nordvik's one-year hosted cost is above the SEK 700,000 direct-award limit; one owned Hansa server beats rent only above about 126,000 to 133,000 output tokens a claim; rent is shown on both Chapter 21's basis and a like-for-like headroom basis. Inverted "ceiling on the rate" sentence fixed. Diagram 25 redrawn and passes readability. No new sources.

## Fix/D check (Chapter 25 cost arithmetic)
`origin/fix/D` appeared late. Its `docs/21_economics.md` keeps the inputs and results Chapter 25 uses (USD 1.15 per EUR, USD 400,000 per 8x B200 server, five years, SE 0.0728 EUR/kWh, 56,121.3 tokens/s, EUR 0.0679 / 0.0717 own and 0.0585 rent per claim); it adds a column to the cost table, the 1.15-vs-ECB explanation, and new filing sources. By grep, no Chapter 25 input changed, so the scripts were not re-run. Re-run `model25.py` once D is final.

## Could not be verified (dated 2026-12-05)
EnEfG § 11 and the 2026 amendment draft; Ellagen/Elmarknadslagen in-force dates; Cloud Sovereignty Framework "no price" claim; AMD confidential-computing position (press only); Uptime 47 per cent; Li et al. totals; MI355X 0.70, the 0.32 to 0.85 range and the 2.66 and 1.07 price ratios; the AI Continent Action Plan 48-month figure; the rows of Chapter 23 listed in `fix_report_E_23.md`.

## What remains
- **Length (plain count, no code, tables, links or Sources):** Chapter 22 about 7,050, Chapter 23 about 7,060, Chapter 24 about 6,900 to 7,000, Chapter 25 6,996. Chapters 22 and 23 are 50 to 60 words over the ceiling; the counting method differs by about 5 per cent between sessions.
- **Tests (`bookengine test -q`): 6 fail, none new from the prose.** Three reference-consistency tests fail only because sources 3401 to 3404 and 3450 and 3451 are not yet in `docs/29_references.md`. `test_figures` (2) and `test_book_filter` (1) point to Chapters 3 to 5 and the LaTeX build, not to Chapters 22 to 25. `fetch_eu_law check`, `check_mermaid_diagrams`, `audit_references` and `validate_diagram_readability` show nothing for these chapters.
- Compliance-cost estimates for Proposition 7 of Chapter 22: no source found.
- The sub-agent review rounds were one round each (critic, fact-check, editor), not a second round.

## Cross-fixes needed from others (details in `cross_fix_E_*.md`)
- **Integrator, bibliography:** merge `bibliography_fix_E_22.md` (3401 to 3404) and `bibliography_fix_E_24.md` (3450, 3451). **3450 (Meta) and 3451 (Amazon) duplicate fix/D's 3381 (Meta) and 3380 (Amazon): keep one pair and repoint Chapter 24.** Source 141 is wrongly cited for Meta and Amazon in Chapters 15, 21 (fix/D has repaired it in 21) and 23. Source 716 label and author; Directive source 972 vs 886; labels of 1248, 1249, 1260 to 1262, 1272, 1274, 1270, 881, 1168, 725; duplicate DORA entries 687 and 1287; `CoreWeave & Inc` label.
- **Chapter 17:** line 286 (4.4 vs 4.5 years), line 30 (xAI 122 days is start to finish), D7 pointer to Article 26(7)(d).
- **Chapter 19:** D8 one term for the Article 26 threshold; L1 wording of "wall".
- **Chapters 10 and 14:** D6 future-date labels. **Chapter 15:** ECB digits.
- **Chapter 16/17:** Vera Rubin is "in production" there; the brief's phrase is used here with the 17 November 2026 statement dated.
- **Chapter 1:** T3 wording differs from the brief's. **Profile (`EXAMPLE_ORGANISATIONS.md`):** DCDR-NR-22-01 and RDR-HM-2301 record types, Hansa workload placement, Hansa 2027 tranche.
- **Appendix A:** no Chapter 23 schemas exist; Chapter 23's pointers were removed.
