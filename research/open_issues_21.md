# Open issues, Chapter 21 (Round 1 revision, 2026-12-04)

Prose word count of `docs/21_economics.md`: about 5,910 (headings, captions and the Answer in brief included; tables, code, citations and Sources excluded).

## Objections not fully resolved

1. **Critic 1 (direction of the break-even).** Followed RESULTS.md, not the critic: the 41% and 31% are not used. The chapter gives a* of about 25% as an upper bound in u terms, 17 to 20% with headroom b = 0.7 to 0.8, and says the basis is the most favourable to rent. The critic and the model disagree on direction; the critic should confirm.
2. **Critic 4 (rounding of Table 21.3).** Kept at the script's three figures so that the table equals the printed output; the table title says the third figure is arithmetic, not precision.
3. **Critic 16 (T5).** Priced only for term and region; second source, portable software, second site and hyperscaler egress were not retrieved. T5 is stated as open for lock-in and sourcing.
4. **Critic 17 (T2).** No comparison of a peak-operations ranking with a cost-per-token ranking is in the record; stated as untested. Verdict "supported with limits".
5. **Critic 20 (DORA).** No verified ledger row for DORA Articles 28 to 30 (claims_21I line 160 is a role note, not a verified row). The DORA duty was deleted from Proposition 5 and the Hansa example. Needs a `fetch_eu_law` check and a bibliography entry if wanted back.
6. **Critic 12 (accounting regimes).** US GAAP treatment (ASC 360, ASC 250) and impairment testing (IAS 36, ASC 360-10) were not opened. The chapter says so. Nebius's US GAAP label comes from the first draft and is not re-verified.
7. **Critic 9 (Nordvik threshold).** That the Directive's award rules do not apply below the Article 4 threshold is inferred from the threshold function (ledger 21I-39); the "equal to or greater than" wording of Article 4 and the valuation rule (Article 5) were not read. The kronor equivalent of EUR 216,000 and the below-threshold regime between SEK 700,000 and the threshold are not in the record.
8. **Critic 8 (Hansa).** The DeepSeek-R1 anchor is kept (the model tables use it) with the statement that it is a benchmark workload; the series' treatment of model origin was not checked and is not cited.
9. **Critic 29 (Figure 21.1).** Alt text and caption are the exact text instructed; `images/diagram_21_economics.mmd` and `.png` are outside my files and may still show the round 1 layout (on-demand rent path, L5 Energy visible). Lead to check.
10. **Critic 34.** Which EuroHPC access page applies to a regional authority remains unsettled; the chapter says so. The access-modes page is undated.

## Fact-check items labelled or removed

- Nebius USD 167.6 million: deleted; the table says the effect is expected and the amount was not verified (Item 5 of the 20-F not opened).
- Microsoft's 24% of OpenAI (primary page truncated): deleted. Lease commitments of Oracle, Microsoft, Meta, Alphabet and Amazon: deleted with their sources.
- Nscale (primary filing not read): labelled "reported from secondary coverage"; the USD 44.6 billion statement was dropped.
- Driver "GPU utilisation" definition: attributed to the author's reading.
- Meta: only the maximum residual-value guarantees of USD 41.5 billion are stated. The total maximum exposure is USD 68,404 million in one reading of the 10-Q and the exposure table sums to 59,969 million in another; unresolved, not used.
- Bases in Table 21.6 (Alphabet 11.9 billion, Microsoft 11.0 billion, Oracle 3.9 billion, Meta 13.36 billion, CoreWeave 101 million) are taken from the fact-check recomputation, not re-read.
- GB200 NVL72 USD 2.26 follows fact-check HK; RESULTS.md still prints 2.25.

## Bibliography and numbering fixes needed

- Dropped from the text (remove at renumbering): 2154, 2155, 2157, 2159, 2161, 2164, 2165, 2166, 2178, 2179, 2193, 2196, 9003, 9022, 9024, 9025, 9026, and 16 (AI Solver, no longer cited). 2116 and 9018 were never cited.
- Added: 2184 and 2185 (SemiAnalysis InferenceMAX, InferenceX v2); bibliography text exists in bibliography_21K.md.
- 9020: author is Gillis, R. (petition 4-910, posted by the SEC); label becomes "Gillis, 2026". 9019: author Roytburg, E.; label "Roytburg, 2025". 2115: authors Nishball et al. (label "Nishball et al., 2026"). 2171: align label ("European Union") and author ("European Parliament and Council").
- 2121: title names eu-north-1 but URL is only us-east-1; add the eu-north-1 URL. 2123: give the reproducible filter URL per SKU. 2145: add the query string. 2180 and 2181: add file and IDs (5.1-0069, 5.1-0075, 5.1-0061) for reproducibility. 2182: master head, accessed 2026-12-04. 2108 and 2162 are one document (kept 2108); 2133, 2135, 2137 are duplicates of 2119, 2115, 2111. 9017: add publisher FactSet CallStreet. 9022 (if kept elsewhere): COM(2026) 590 appears on the Commission page, not in IP/26/1817.
- `bookengine test` fails the citation-format tests for this chapter because of the grade placed inside the citation brackets (`; E5`), as in the first draft, and because 9xxx numbers are not yet in the bibliography.
