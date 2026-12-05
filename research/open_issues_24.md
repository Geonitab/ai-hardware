# Open issues, Chapter 24 (as of 2026-12-05)

## Not verified or not done in this session

1. **Checks not run.** `bookengine` could not be installed (pip failed to clone Geonitab/book-engine), so `bookengine test`, `audit_references`, `format_citations`, `check_mermaid_diagrams`, `validate_diagram_readability`, `check_doc_numbering` and `fetch_eu_law` were not run. Substituted: own checks of citation labels against the bibliography fragments, YAML and Python execution, Mermaid rendering with `mmdc` (diagram renders), a regex check for em-dashes and a prose word count. The integrators must run the standard checks and `format_citations --fix`.
2. **Law partly re-verified.** Reviewer agents opened Data Act Article 25, DORA Article 28(8), Directive 2014/24/EU Articles 42, 67 and 68, CRA Articles 69 and 71 and the Svenska kraftnät notice from primary pages; none contradicts the chapter. Directive (EU) 2023/1791 Article 12 and Regulation (EU) 2024/2847 Article 13 and Annex I are restated from Chapters 22 and 23 and were not re-opened. `fetch_eu_law` was not run. The Swedish procurement act is not verified (Chapter 12 and Chapter 20 say the same).
3. **Session reports.** The brief asks to read every session report (`research/session_report_*.md`). None exists on the integration branch; the chapters, ledgers and open-issues files were used instead.
4. **Method untested.** No source compares outcomes of buyers with and without a decision method, and none measures a buyer's loss from the mistakes of Table 24.3 (claim 24-30). No external search for decision-method outcome studies was made.
5. **Review rounds.** See the session report for the number of critic and fact-check rounds completed.

## Inconsistencies in earlier chapters that Chapter 24 had to work around (not fixed; owners are other sessions)

1. **Nordvik ledger targets.** Nine chapters open a TKL-NR record for the same assistant (0201, 0501, 0601, 0701, 0901, 1001, 1101, 1201, 1501); latency values differ (Chapter 2: TTFT 2,000 ms, TPOT 80 ms; Chapter 12: 1,500 ms and 50 ms); TKL-NR-1201 is cited by Chapter 12 and defined nowhere. Chapter 25 must consolidate.
2. **Nordvik "no data centre" against a candidate site.** Chapters 12, 16, 20 and 23 say Nordvik has no data centre; Chapter 16 (SRD-NR-1601) and Chapter 22 (DCDR-NR-22-01, 1,200 kW installed IT) assume a build option; Chapter 20 says it buys capacity in 2027. Chapter 24 treats the site as an option, not an assumption.
3. **Chip cadence.** Chapter 18 (line 228) says chips are replaced in quarters; Chapter 17 (lines 143, 286) says the ledger holds no source for quarters. Chapter 24 follows Chapter 17.
4. **Cost-model inputs.** Chapters 15 and 21 use different exchange rate, life, server price and electricity bands; their euro figures are not comparable. Chapter 24 reuses neither as a price.
5. **Rack power.** Chapter 12 states no rack power for GB300 and Vera Rubin NVL72; Chapter 16 gives 135 kW and 156, 187 and 227 kW (E3). Chapter 24 uses Chapter 16's classes only.
6. **Chapter 14 ratio range.** The Interactive-to-Offline ratio is 0.32 to 0.71 at line 164 and 0.32 to 0.85 at line 172. Chapter 24 uses the three cells (0.57 to 0.70) only.
7. **Svk national peak** is 25,000 MW in Chapter 17 and 22,500 MW in Chapter 18; the Irish queue rule is summarised differently in the two. Not used here.
8. **"Wall"** means the AC input of the system under test in Chapter 2 and the facility supply input in Chapters 22 and 23. Chapter 24 uses "wall" and "meter" only by pointing to Chapter 2.
9. **AIDR.** No AIDR schema appears in Chapters 2 to 23 (only "the AIDR-1700 range" in Chapter 12). Chapter 24 defines the hardware record; Chapter 25 uses the ranges.
10. **Appendix A** is a stub (`docs/28_appendix_a_code_examples.md`) although Chapters 7, 8, 12, 22 and 23 point to it. Long versions of Chapter 24's artefacts are in `research/appendix_a_24.md`.
11. **Chapter 21 "five utilisation numbers"** names four; the fifth is not separate. Chapter 24 uses billable utilisation u as Chapter 21 defines it.

## Glossary words requested

AI Decision Record (hardware), fit screen, envelope class, late binding, rank robustness, review trigger (see `research/glossary_24.md`).

## Duplicates for the integrators

Sources 1460 and 1536 (MLPerf Inference v6.1 repository), 1461 and 1533 (v5.0) and 2171 and 1275 (Directive 2014/24/EU) are the same documents under two numbers in the fragments. Chapter 24 cites 1460, 1461 and 2171; `renumber_sources` should merge them. Sources above 16 exist only in `research/bibliography_*.md` until `integrate_refs.py` is run, so the `29_references.md#source-N` links resolve only after the merge.

## Chapter 21 items used with their stated limits

The 1.07 low end of the on-demand to committed range and the a* values were flagged by a digest as not derivable from Chapter 21's tables; Chapter 24 uses them as Chapter 21 states them (claims 24-40).
