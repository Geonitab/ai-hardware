# Fix report D, Chapter 21 (2026-12-05)

## What changed in `docs/21_economics.md`
- Citations: Meta and Amazon lives were cited to Alphabet's 10-K (141) and Nebius to the TSMC 20-F (1101); now 3381, 3380 (Amazon FY2025) and 3382 (`research/bibliography_fix_D_21.md`). ECB rate 1289 added. Sources list updated and renumbered.
- F12: Table 21.6 uses the filings' wording (Oracle "computer, network, machinery and equipment 1 to 6 years, comprised primarily of servers and networking equipment with estimated useful life of six years"; CoreWeave change covers "computing equipment in data centres"). Re-opened: Alphabet FY2025 and FY2023, Microsoft FY2023, Meta FY2025, Amazon FY2025, Nebius 20-F Note 1.
- F7: TKL-NR-2101 marked superseded by TKL-NR-2501 (Chapter 25), usage mode Mode 1. I1: TKL-HM-2101 dropped for a pointer to TKL-HM-2501.
- F8: added paragraph in the Hansa case (7,500 against 200,000 output tokens a claim, about 27 times; workload, boundary and kind differ).
- F9: added "Why these inputs differ" (1.15 against ECB 1.0801; five against six years; Chapter 15's EUR 10,000 is a unit step; EUR 43,500 per accelerator here). No recomputation.
- L4: "five" corrected to four named quantities, with the two excluded uses stated.
- V3, V4, V6: verdicts reworded (T2 supported for list price, not tested for peak operations, open as stated; T3 consistent as an accounting fact that is not the replacement cycle; T5 supported for term, open as stated). D1: Vera Rubin phrase, checked against the NVIDIA call of 26 August 2026 ("We commenced production shipments of Vera Rubin earlier this month").
- Law: Directive 2014/24/EU Articles 4, 5, 42, 67, 68 re-read (Article 67(2) and 68(2) wording corrected to "such as" and "where used"), thresholds 140,000 and 216,000 confirmed in Delegated Regulation 2025/2152, Regulation 2024/1732 Article 12a (transfer "may", residual value reimbursed) and 2026/150 (17%) re-read, Lag (2016:1145) 5 kap. 1 and 13 §, 19 a kap. 2 § (Annex 2 exception added). Nordvik threshold passage now points to Chapter 25 (EUR 59,478 a year, Table 25.5).
- Fact error found: "1.07 to 2.66" on-demand over committed ratio; the lowest listed ratio is 1.11. Corrected in Proposition 6 and the Summary.
- Stale source numbers in the Python block and in Table 21.2 replaced by merged numbers; "Table 21.4 note" reference in the modes table fixed.

## Tests run
- Model: `research/model_21/cost_per_token.py` and `full_model.py` run; the chapter's code block extracted and run, output equals Table 21.3; independent script reproduces the worked cell, Nordvik, Hansa, ratios (claims_21L.md row 21L-15).
- `format_citations --check`: only the three new sources are reported missing (in my fix file). `check_mermaid_diagrams`: all match; `validate_diagram_readability`: diagram 21 passes (1742 x 1178, 1.48:1). YAML record parses. `bookengine test -q` was started in the background; result below if available.
- Eurostat and ECB values re-queried (21L-08, 21L-09).

## Could not verify
Sub-agent rounds (no Agent tool available); Oracle, CoreWeave, Microsoft FY2026 filings in this round (relied on round 1 fact-check); Nebius USD 167.6 million (dropped); Nscale filing text; TFEU Article 107; US GAAP and impairment standards. See `research/open_issues_21.md`.

## Cross-fixes needed
See `research/cross_fix_D_21.md` (Chapter 15 line 287, Appendix A comments, Chapter 25 line 58, Chapters 1, 26, 23, references 1292, 1293).
