# Open issues, Chapter 21 (fix round D, 2026-12-05)

Prose word count of `docs/21_economics.md`: about 6,870 (headings, captions and the Answer in brief included; tables, code, citations and Sources excluded), under the 7,000 ceiling.

## What the fix round did not close

1. **Sub-agent rounds.** The `critic`, `researcher` and `editor` sub-agent types were not available to this agent (no Agent or Task tool in the session). The three rounds were replaced by one self-review against the rubric and by the direct re-opening of primary sources listed in `research/claims_21L.md`. A critic, fact-check and editor round on the revised chapter is still to be run by the coordinator.
2. **Filings not re-opened in this round.** Oracle (FY2025, FY2026), Microsoft FY2026, CoreWeave FY2025 and Q3 2026 10-Q, NVIDIA 10-Q, Meta Q3 2026 10-Q and the whole of Table 21.5 and Proposition 5 rest on the round 1 fact-check (`research/factcheck_21_R1_F.md`, `_G.md`, `_I.md`, 2026-12-04). Re-opened and agreeing: Alphabet FY2025 and FY2023, Microsoft FY2023, Meta FY2025, Amazon FY2025, Nebius 20-F Note 1 (21L-01 to 21L-06). The sec.gov main documents are truncated in the fetch tool; R pages were used.
3. **Nebius USD 167.6 million** (ledger 21F-36): not found in Note 1 or in the readable part of the 20-F; not used. The row says the amount was not verified.
4. **Nscale** (USD 3.22 billion work order terminated, Loughton): the filing text was again not reached (21L-17). The chapter labels it as reported from secondary coverage.
5. **TFEU Article 107**: not re-read (the Treaty is not in the tool; eur-lex serves a script loader). The wording is hedged. The Article number of the AI-gigafactory 17% rule inside Regulation (EU) 2021/1173 was not recorded.
6. **US GAAP and impairment** (ASC 360, ASC 250, IAS 36, ASC 360-10) not opened; the chapter says so.
7. **Direction of the break-even** (critic 1 of round 1): the chapter follows the model (a* of 25% is an upper bound in u terms, 17 to 20% with headroom 0.7 to 0.8, on the basis most favourable to rent). The model and the round 1 critic disagree on direction; unresolved without an independent re-derivation.
8. **EuroHPC access** terms for a regional authority remain unsettled (the access-modes page is undated).
9. **Meta's total exposure** (USD 68.4 billion in one reading of the 10-Q, 59,969 million in another) is not used; only the USD 41.5 billion residual-value guarantees are stated.
10. **Thesis verdicts**: T2, T3 and T5 are now worded "supported for X, open as stated" or "consistent"; the integrators' choice of wording for T3 (D3) is applied by paraphrase and must be checked against Chapters 1 and 26.

## Changed in this round (summary)

Citations of Amazon, Meta and Nebius filings corrected (3380 to 3382); Oracle's wording made exact; "five" quantities of utilisation counted as four; ratio "1.07" corrected to 1.11; TKL-NR-2101 marked superseded by TKL-NR-2501 (Mode 1); TKL-HM-2101 replaced by a pointer to TKL-HM-2501; F8, F9, D1, V3, V4, V6 text added; procurement text re-read against Articles 4, 5, 42, 67, 68 and the Swedish Act; funding text re-read against Regulations 2024/1732 and 2026/150; the code comments and Table 21.2 source numbers updated to the merged numbering.
