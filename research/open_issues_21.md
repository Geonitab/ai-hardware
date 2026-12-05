# Open issues, Chapter 21 (fix round D, 2026-12-05)

Prose word count of `docs/21_economics.md`: about 6,950 by the counting rule of the fix round (headings, captions' neighbours and the Answer in brief included; tables, code, captions, citations and Sources excluded), under the 7,000 ceiling. The second fix round (critic 21) cut about 800 words of earlier prose to make room.

## What the fix round did not close

1. **Sub-agent rounds.** The `critic`, `researcher` and `editor` sub-agent types were not available to this agent (no Agent or Task tool in the session). The three rounds were replaced by one self-review against the rubric and by the direct re-opening of primary sources listed in `research/claims_21L.md`. A critic, fact-check and editor round on the revised chapter is still to be run by the coordinator.
2. **Filings not re-opened in this round.** Oracle (FY2025, FY2026), Microsoft FY2026, CoreWeave FY2025 and Q3 2026 10-Q, NVIDIA 10-Q, Meta Q3 2026 10-Q and the whole of Table 21.5 and Proposition 5 rest on the round 1 fact-check (`research/factcheck_21_R1_F.md`, `_G.md`, `_I.md`, 2026-12-04). Re-opened and agreeing: Alphabet FY2025 and FY2023, Microsoft FY2023, Meta FY2025, Amazon FY2025, Nebius 20-F Note 1 (21L-01 to 21L-06). The sec.gov main documents are truncated in the fetch tool; R pages were used.
3. **Nebius USD 167.6 million** (ledger 21F-36): not found in Note 1 or in the readable part of the 20-F; not used. The row says the amount was not verified.
4. **Nscale** (USD 3.22 billion work order terminated, Loughton): the filing text was again not reached (21L-17). The chapter labels it as reported from secondary coverage.
5. **TFEU Article 107**: not re-read (the Treaty is not in the tool; eur-lex serves a script loader). The wording is hedged. The Article number of the AI-gigafactory 17% rule inside Regulation (EU) 2021/1173 was not recorded.
6. **US GAAP and impairment** (ASC 360, ASC 250, IAS 36, ASC 360-10) not opened; the chapter says so.
7. **Direction of the break-even: resolved by re-derivation, verdict open.** The model and the critic disagreed because the pay-per-use column of Table 21.3 divides rent by saturation (b = 1) while u* = b x a* uses b = 0.75. Both bases are now in Table 21.3 and the Hansa case (claims 21L-19): at b = 1 rent is cheaper by EUR 37,000 to 53,000 a year (u 22.6% below a* 26.2% to 27.7%); at b = 0.75 owning is cheaper by EUR 40,600 or 25,300 (u* 19.7% to 20.8% below 22.6%); the bases meet at b = 0.86 or 0.82. No source measures b, so the Hansa verdict is open. Chapter 25 states its result on b = 1 (cross_fix_D_21.md item 8).
8. **EuroHPC access** terms for a regional authority remain unsettled (the access-modes page is undated).
9. **Meta's total exposure** (USD 68.4 billion in one reading of the 10-Q, 59,969 million in another) is not used; only the USD 41.5 billion residual-value guarantees are stated.
10. **Thesis verdicts** now use the binding T3 wording verbatim and read: T2 consistent for the narrow claim that an entry needs u, not tested against a peak-operations ranking, open as stated; T3 consistent for the outlasting clause only, cadence and late binding not tested, open as stated; T5 consistent for term and region, open as stated; T0 not tested. The 1.8 token-work factor is traced (21L-20) and sits in the limits.

## Second round (critic 21, 2026-12-05)

11. **Rival units and counter-positions are stated, with three open GAPs:** a cost model that prices delay (power binds), systems ranked both ways on one workload (peak operations), and one service priced under sovereign and ordinary terms by the same provider.
12. **Single-issuer limit of Proposition 5.** Debt and concentration rest on CoreWeave's 10-Q; no second issuer's filing was read for them. Nscale is E5 and not relied on. The SEC petition and the Fortune estimate were removed from the text for length (sources 1292, 1293 no longer cited here).
13. **Measured utilisation.** Only two of the four utilisation readings are measured as differing (driver utilisation and SM activity, 2.4 times, in two training clusters); no fleet has all four measured. The u range of Table 21.4 (1% to 90%) is assumed.
14. **Not re-verified this round:** AWS p5en on-demand USD 7.912 (ledger 21G-03, price list not re-opened), the filings listed in item 2, Nscale, TFEU Article 107. Azure ND H200 v5 was re-read from the Azure Retail Prices API.
15. **Sub-agent critic round on the revised text** was not run (no sub-agent tool in this session); the coordinator should run it.

## Changed in this round (summary)

Citations of Amazon, Meta and Nebius filings corrected (3380 to 3382); Oracle's wording made exact; "five" quantities of utilisation counted as four; ratio "1.07" corrected to 1.11; TKL-NR-2101 marked superseded by TKL-NR-2501 (Mode 1); TKL-HM-2101 replaced by a pointer to TKL-HM-2501; F8, F9, D1, V3, V4, V6 text added; procurement text re-read against Articles 4, 5, 42, 67, 68 and the Swedish Act; funding text re-read against Regulations 2024/1732 and 2026/150; the code comments and Table 21.2 source numbers updated to the merged numbering.
