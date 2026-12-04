# Fact-check R4, Chapter 21 (docs/21_economics.md at HEAD fea5b47; diff c6a97ae..HEAD, against R3)

Checked 2026-12-04. Chapter, ledgers and fragments were not edited.

Tools. `python3 -I research/model_21/cost_per_token.py` and `full_model.py` were run (Tables 21.3 and 21.7 reproduce). Ratios were recomputed in a separate script from the ledger prices (21G-02 to 21G-23). Live: Silicon Data note (WebFetch), web search for the Nscale coverage. Ledger quotes re-read for 21F-36, 21G-05, 06, 12, 13, 15, 16, 18, 26. AWS, Azure, Google, CoreWeave list prices were not re-fetched (R2 and R3 re-opened them the same day).

## Counts

- R3 findings: 21 checked, 16 corrected exactly, 3 corrected in part (Nscale, sources not in bibliography; 1.07 changed to 1.08; Table 21.2 H200 wording), 2 not applied (bibliography entries; code-block comment).
- New or changed items checked: about 60 sentences, cells and values. OK about 47. New findings: 9 (0 substantive MISMATCH of a number, 3 wording or support, 6 minor).
- Bibliography: 68 entries in the Sources list, all cited, no gaps. Titles, authors and years agree with the fragments. None of the R3 entry corrections has been applied to the fragments (git shows no change in research/bibliography_21*.md).

## Worst problems

1. The Nscale sentence names three outlets (Computing, Data Center Knowledge, The Next Web) that are not in the bibliography and carry no citation. The search this round found Computing (computing.co.uk, "Microsoft pulls out of Nscale deal, putting $35bn IPO at risk"), Data Center Dynamics, City AM, Mobile World Live and others; it did not return Data Center Knowledge or The Next Web. The fact (Microsoft ended its Loughton agreement; UK Power Networks grid problem) is confirmed. The wording must either cite entries added to the bibliography or name only outlets that were read.
2. "1.08" (1/0.93) rests on the vendor's rounded percentages. The prices given by Silicon Data (36-month USD 2.88 against spot 3.08) give 1.069, which the page itself prints as "7% below". 1/0.93 = 1.075 and 3.08/2.88 = 1.069. Both round to a 7% discount; 1.08 and 1.07 differ by the rounding path. The sentence states the derivation, so it is arithmetically honest, but R3's 1.07 was from the prices. Suggest "about 1.07 to 1.08" or "1/0.93 = 1.08 (1.07 from the quoted prices)".
3. The ranges in L126 and the a* values in L177 use prices that are not in Table 21.5: Azure H200 Sweden Central 13.784, AWS p5en us-east-1 7.91 and Stockholm 8.466, AWS p6-b200 Stockholm 17.905. They are in ledger 21G-03, 05 and 13 and the text cites 2121 and 2123, but a reader cannot reproduce 10.3, 6.3, 8.5 or 17% from the table. Table 21.5 lists p5en only as Capacity Blocks (7.90), which a reader can mistake for the on-demand 7.91.

## Recomputed numbers

Own cost from the model: H200 USD 1.3429 and B200 USD 2.1093 per GPU-hour (EUR 9.342 and 14.674 per server-hour, FX 1.15).

Committed offers (rent / own):

| Offer | USD per GPU-h | Ratio | Chapter |
|---|---|---|---|
| AWS p5 three-year all upfront (543,866 / 26,280 / 8; H100 offer against H200 own) | 2.587 | 1.926 | 1.9 OK |
| Google a3-ultragpu three-year (H200) | 4.651 | 3.464 | "3.4" see below |
| Google a4-highgpu three-year (B200) | 7.088 | 3.361 | 3.4 OK |
| Google a3-highgpu three-year (H100 against H200 own) | 4.858 | 3.618 | 3.6 OK |
| Azure H100 East US three-year (1,134,310 / 26,280 / 8) | 5.395 | 4.018 | 4.0 OK |
| Azure H200 Sweden Central three-year | 6.863 | 5.111 | 5.1 OK |
| AWS Capacity Blocks p5e (H200) | 6.866 | 5.113 | 5.1 OK |
| AWS Capacity Blocks p6-b200 | 14.208 | 6.736 | 6.7 OK |

Range 1.9 to 6.7 holds. The H200 Google ratio is 3.46, which rounds to 3.5; the chapter's "3.4 for Google's three-year H200 and B200" is exact for B200 only (write "3.4 to 3.5").

Pay-per-use (rent / own; a* = own / rent):

| List | Ratio | a* |
|---|---|---|
| H200 Nebius 5.40 | 4.02 | 24.9% |
| H200 OVHcloud EUR 5.25 | 4.50 | 22.2% |
| H200 AWS p5en us-east-1 7.912 | 5.89 | 17.0% |
| H200 AWS p5en Stockholm 8.4658 | 6.30 | 15.9% |
| H200 CoreWeave 8.14 | 6.06 | 16.5% (16.497) |
| H200 Azure Sweden Central 13.784 | 10.27 | 9.7% |
| B200 Nebius 8.50 | 4.03 | 24.8% |
| B200 Lambda 7.69 | 3.65 | 27.4% |
| B200 CoreWeave 14.38 | 6.82 | 14.7% |
| B200 AWS us-east-1 14.2416 | 6.75 | 14.8% |
| B200 AWS Stockholm 17.9053 | 8.49 | 11.8% |

H200 range 4.0 to 10.3 holds; B200 range 3.6 to 8.5 holds (3.646 rounds to 3.6; the earlier 3.7 is gone). a* range 10% to 27% holds (9.7% to 27.4%). u* = b x a*: 25% at b = 1.0 and 20% at b = 0.8 (24.8 and 19.9) holds. Index ratios 3.622 (B200) and 2.800 (H200) hold. 1/0.93 = 1.075; 1/0.78 = 1.282.

Table 21.3 (four rows, all 24 cells) is identical to the script output. Table 21.7 (12 cells) is identical to `full_model.py` section 20. Table 21.5 rows used for ratios were checked against ledger values (21G-02, 05, 06, 11 to 13, 15, 16, 18, 20 to 23).

## Table

| Location | Sentence (short) | Ledger ID | Source N | Verdict | What the source or model says | Correction |
|---|---|---|---|---|---|---|
| L61 Table 21.2 row 1 | "v6.1 has no single-node 8x H200 row for these models" | 21K-03 | 2180 | OK (R3 item corrected) | R3 live read of v6.1 summary.csv: H200 rows are Krai (other model), Cisco mixed H200/MI350X, one 1x H200 row | none |
| L7, L126, L339 | committed offers "1.9 to 6.7 times" | model s.21, 21G-06, 15, 16 | 2121, 2126, 2123, 2122 | OK | 1.926 to 6.736 (table above) | none |
| L126 | "1.9 times ... AWS p5 three-year all upfront" | 21G-06 | 2121 | OK (note) | 20.695 per instance-hour / 8 = 2.587 per H100-hour; against the H200 own cost, by assumption equal | none; the H100-on-H200 pairing is stated for the Azure case only: say it for all three H100 offers |
| L126 | "3.4 for Google's three-year H200 and B200" | 21G-16 | 2126 | MISMATCH (rounding, minor) | 3.464 and 3.361 | "3.5 (H200) and 3.4 (B200)" |
| L126 | "3.6 for Google a3-highgpu three-year" | 21G-16 | 2126 | OK | 38.864 / 8 = 4.858; / 1.3429 = 3.62 | none |
| L126 | "4.0 for Azure's three-year H100" | 21G-12 | 2123 | OK | 1,134,310 / 26,280 / 8 = 5.395; / 1.3429 = 4.02 | none |
| L126 | "5.1 for Azure's three-year H200 and AWS Capacity Blocks (H200)" | 21G-08, 13 | 2123, 2122 | OK | 5.111; 5.113 | none |
| L126 | "6.7 for AWS Capacity Blocks (B200)" | 21G-08 | 2122 | OK | 14.208 / 2.1093 = 6.736 | none |
| Table 21.5 row 162 | "Contract offers used for the ratios of Proposition 2" lists four offers | 21G-08, 13, 16 | 2126, 2123, 2122 | MISMATCH (minor, internal) | the text now uses seven; AWS p5 2.59, Google a3-highgpu 4.86, Azure H100 5.40 sit in the "Hyperscaler committed" row | "Contract offers; the H100 offers of the row above are also used" |
| L126 | "Pay-per-use lists give 4.0 to 10.3 (H200) and 3.6 to 8.5 (B200)" | model | 2121, 2123, 2128, 2129, 2130, 2131 | OK (R3 corrected) | 4.02 to 10.27; 3.65 to 8.49 | none; see next row |
| L126 | "Azure Sweden Central at 10.3 (a* of 10%), AWS Stockholm at 6.3 (H200) and 8.5 (B200) (a* of 16% and 12%), CoreWeave at 6.1 (H200, a* of 16%)" | 21G-05, 13, 18 | 2121, 2123, 2128 | OK (values); NOT IN TABLE | 10.27 and 9.7%; 6.30 and 15.9%; 8.49 and 11.8%; 6.06 and 16.5% (16.497) | add Azure H200, AWS p5en and p6 Stockholm lines to Table 21.5 or cite the ledger rows |
| L124, L339 | "a* ... 10% to 27%" and "reciprocal of rent over own cost of 3.6 to 10.3" | model s.4, 21 | 2123, 2129 | OK | 9.7% (Azure H200) to 27.4% (Lambda B200); 1/10.27 and 1/3.65 | none |
| L124 | "28% to 30% occur only in the variants and against committed offers" | model s.13, 14, 4 | n/a | OK | Google B200 0.30, Google H200 0.29, Silicon index 0.28 and 0.36; variants 29.4%, 30.0% | none |
| L122 | u* 25% at b = 1.0, 20% at b = 0.8 | model s.12 | n/a | OK | 24.8% and 19.9% (Table 21.3 prints 25% and 20%) | none |
| L177 | a* 25%, 22%, 17%, 10% | 21G-03, 13, 22, 23 | 2121, 2123 | OK (not in table) | 24.9, 22.2, 17.0 (p5en us-east-1 7.912), 9.7 | Table 21.5 has no p5en on-demand row; the 17% is the us-east-1 price, while L126 uses Stockholm (16%): say which region |
| L218, L220, L341 | "1.08 within Silicon Data's index ... 1/0.93 = 1.08 against 1.28" | 21G-26 | 2134 | OK (arithmetic), note | Live page: 36-month H100 term rate USD 2.88, spot 3.08, "7% below spot"; "A year ago a 36-month H100 commitment was priced 22% below spot". 1/0.93 = 1.075; 1/0.78 = 1.282; 3.08 / 2.88 = 1.069 | add "(1.07 from the quoted prices)" or say "about 1.07 to 1.08" |
| L218, L220 | "1.11 and 1.44 ... cross-source comparisons, with the term of the index unstated, not term prices" | 21G-22, 25 | 2130, 2119 | OK | 8.50 / 7.64 = 1.113; 5.40 / 3.76 = 1.436 | none |
| L218 | "1.56 to 2.66 on hyperscaler lists" | 21G-02, 06, 12 | 2121, 2123 | OK | 55.04 / 20.695 = 2.66; 98.32 / 62.92 = 1.56 | none |
| L218 | "none of the price lists retrieved prices location or sovereignty beyond region differences" | n/a | n/a | OK (negative claim stated as record) | R3 | none |
| L7, L124, L339 | index rent 2.8 to 3.6 times own cost | model s.19 | 2119 | OK | 3.622, 2.800 | none |
| L124, L339 | 21.3% and 29.4% (capex 1.3, 2.0); 27.7% and 30.0%; "21 to 29%" | model s.13, 14 | n/a | OK | as R3 | none |
| L124 | "1.28 times at u = 30%"; capex multiples 2.9, 3.5, 4.5 | model s.13, 14, 17 | n/a | OK | as R3 | none |
| L126 | 15% cost of capital gives 3.0 and 2.3; stress 1.28; SemiAnalysis 1.42; 2.6 to 5.4 | model s.14, 18, 19 | 2151 | OK | 3.000, 2.317; 1.28; 3.76/1.42 = 2.65, 7.64/1.42 = 5.38 | none |
| L143 | 11.6% and 5.6% German price | model s.7, 19 | 2145 | OK | 11.61%, 5.65% | none |
| Table 21.3 (4 rows) | all cells including u* | model | n/a | OK | script output identical (0.307 (25%), 0.383 (20%), 0.166/0.207, 13.2/16.6, 0.182/0.228, index columns) | none |
| Table 21.7 (12 cells) | all cells | model s.20 | n/a | OK | identical to `full_model.py` | none |
| Hansa L321 | "two 8x B200 servers, 4 million claims a year, 200,000 output tokens a claim", u = 22.6% | model s.16, 20 | 2180, 2181 | OK | 4,000,000 x 200,000 = 800 bn; capacity 56,121.3 x 3,600 x 8,760 x 2 = 3,539.7 bn; 22.6% | none |
| Hansa L321 | EUR 279,942 / 295,265; 0.0700 / 0.0738; 271,593 / 286,916; 0.0679 / 0.0717 | model s.20 | n/a | OK | 279,942 / 4 m = 0.0700; 295,265 / 4 m = 0.0738; 271,593 / 4 m = 0.0679; 286,916 / 4 m = 0.0717 | none |
| Hansa L323 | rent EUR 234,137; 0.0585; u* 21.6% to 22.8% (colocation base); "within EUR 13,000 of zero"; EUR 931,150 / 465,575 | model s.20 | 2119 | OK | 0.8 x 27.02% = 21.6; 0.8 x 28.50% = 22.8; gaps -12,729 and +2,594 | none |
| Hansa L321 | "a regulated workload ... DeepSeek-R1 anchor (56,121.3 tokens/s), a benchmark workload and not a model recommendation" | 21K-09 | 2180 | OK | v6.1 deepseek-r1 Server 56,121.3 (R3 live read) | none |
| Hansa L321 | "Compute for entities outside the Union is a separate arrangement subject to export-control review (the dependency register is in Chapter 20)" | n/a | n/a | UNVERIFIED (book cross-reference) | docs/EXAMPLE_ORGANISATIONS.md line 59 says the same of Hansa; docs/20 contains "dependency register" once and a Hansa section (line 229); that chapter's text on outside-Union compute not read | lead to confirm; EXAMPLE_ORGANISATIONS.md line 37 still says "(Chapter 21)" (open issue of the writer) |
| Hansa L321 | "commercial cloud inside the Union, which the cloud lines of Table 21.5 price" | 21G | 2121 to 2132 | OK | Table 21.5 lists hyperscaler lines; no EU-sovereign cloud premium | none |
| Nordvik L317 to L319 | unchanged numbers; "Article 4 ... Article 67 among them" ; Art. 5(3) sentence removed | 21I-39 | 2171 | OK | R3 | none |
| L214 | "Secondary coverage in October 2026 (Computing, Data Center Knowledge and The Next Web) reports that Microsoft ended its agreement with Nscale for the Loughton site over a grid-connection problem (E5 ...)" | 21I-36 | none | UNVERIFIABLE (two outlets); fact OK | Search: Computing (computing.co.uk/news/2026/ai/microsoft-exits-nscale-deal-ipo-at-risk), Data Center Dynamics, City AM, Mobile World Live, IBTimes, W.Media report Microsoft's withdrawal, UK Power Networks saying the connection would not be available for the 2026 target; grid "may not receive power until the 2030s". Data Center Knowledge and The Next Web were not returned | cite sources in the bibliography (see below), or name outlets actually read; no contract value is stated (correct) |
| L214 | "the one reported cancellation for want of power in the record" | 21I-36 | n/a | OK | consistent with R3 | none |
| L212 | NVIDIA "capped at USD 105 billion for leases for an OpenAI affiliate" | 21I-32 | 2167 | OK | R3 | none |
| L210 | DDTL 5.0 "depreciable cost of graphics processing unit servers"; "pledges over equity" removed | 21G-35 | 2138 | OK | shorter claim is within the ledger quote | none |
| Table 21.6 Nebius row | management "is considering the application" from 1 January 2026; Expected about USD 167.6 million lower 2026 depreciation; "A forecast in the filing, not an outcome; no base filed; US GAAP"; Table cell "extension to 5 years under consideration"; "assessment concluded 4 to 5" | 21F-35, 36 | 2113 | OK (R3 corrected) | ledger quote: "concluded that the estimated useful lives ... should be extended from four to five years. Management is considering the application of this change in accounting estimate prospectively beginning January 1, 2026 ... will reduce the depreciation expenses for fiscal year 2026 by approximately $167.6 million." Quotation "is considering the application" is verbatim | none |
| L197 to L198 | "Seven of the eight filers ... US GAAP"; "the filings state policy, not economic life" | 21F-35 | 2113 | OK | as R3 | none |
| Summary L339 | "Six filers extended a server life, Nebius is considering it, and Amazon shortened a subset" | 21F | 2101 to 2113 | OK | as R3 | none |
| L175, Summary | "the composite and Azure's H100 list were flat"; "no time series of the AWS or Google lists was retrieved" | 21G-11, 28, 32 | 2123, 2136 | OK (R3 corrected) | Azure effectiveStartDate 2023-12-01; composite 2.79 (Jul 2025) to 2.80 (Mar 2026) | none |
| L175 | "Two index series rose ... Silicon Data 57% ... USD 3.08 on 29 November 2026, from USD 1.96, against a forward curve of USD 1.58" | 21G-26 | 2134 | OK | live page confirms 3.08 and 7% and 22% | none |
| L41, L45, L47 | "differ by 2.4 to 2.5 in two measured clusters, and no source measures billable utilisation beside them" | 21H-07 | 2156 | OK | 97/40 = 2.43; 99/40 = 2.48 | none |
| L43 | "so a ceiling for fleets that have not tuned theirs" | 21H-01, 02 | 2140 | OK (R3 corrected) | R3 | none |
| L47 | "so, by definition, a driver reading of 97% is compatible with a u of 30%" | model | 2156 | OK (book's definition) | definitional | none |
| L15 | "It does not price moving beyond a change of region, stopping (stranded capital, exit cost, hyperscaler egress) or lock-in." | n/a | n/a | OK (book's scope statement) | consistent with L220 "hyperscaler egress was not retrieved" | none |
| L3, L5, L7, L240 | "bears on T2 ... part of T5 ... that has a price in rent: term and region"; "T3 consistent as an accounting fact, delivery time untested" | n/a | n/a | OK (book's conclusion) | consistent across L3, L7, L240, L339, L341 | none |
| L200 | "at one interactivity level" added | 21K-21 | 2184 | OK (R3 corrected) | R3 | none |
| L202 | CoreWeave "on 10 November 2026" Ampere and Hopper | 21F-30 | 2112 | OK, date not in source | transcript carries no date line | add "(call of 10 November 2026)" to entry 53 and the fragment |
| L230 | "for managed cloud services" | 21I-49 | 2174 | OK (R3 corrected) | ledger: managed services | none |
| L232 | "([2139]) ([9001])" access pages differ | 21G-36, 38 | 2139, 9001 | OK (R3 corrected) | R3 | none |
| L228 | thresholds EUR 140,000 / 216,000; Art. 67(2), 68(2); Lag 19 a kap. 2 § SEK 700,000 | 21I-39 to 45 | 2171, 9028, 2172 | OK | R3 fetch_eu_law results unchanged; no legal text changed since R3 | none |
| L319 | "Lag ... 19 a kap. 2 § allows direct award where the estimated value, calculated under the Act's valuation rules, is below SEK 700,000" | 21I-45 | 2172 | OK | R3: 5 kap. 3 § and 13 § | none |
| Code block L75 to 109 | comments cite `research/claims_21.md` | n/a | n/a | NOT APPLIED (R3 note) | no such file (claims_21F to K) | "research/claims_21F.md to 21K.md" or drop the path |
| Figure 21.1 caption and alt text | pay-per-use crosses own cost; committed rent does not | model | n/a | OK (text); image not opened | open issues note the PNG was redrawn in f6c74cf | lead to compare the PNG with the caption |
| Sources list | 68 entries, 68 cited, no gaps, no duplicate | n/a | n/a | OK | script comparison | see bibliography section |

## Bibliography section

Sources list: 68 entries (the Nscale entry was removed and the list renumbered 1 to 68); every entry is cited and each source appears once. Author, year and title agree with the fragments (research/bibliography_21F to 21K). The list carries no URL or access date (same as R3); the fragments carry them and none of the R3 corrections has been applied to the fragments or the list. Entries and labels still wrong, with exact corrected entries (fragment format):

1. 2115 (list no. 34 and five in-text labels "Nishball, 2026"). `Nishball, D., Nanos, J., Wen, C. K. et al. (2026). *The Great GPU Shortage – Rental Capacity – Launching our H100 1 Year Rental Price Index* (2 April 2026). SemiAnalysis. Available at: https://newsletter.semianalysis.com/p/the-great-gpu-shortage-rental-capacity (accessed 2026-12-04).` Label `[2115, Nishball et al., 2026]`.
2. 2171 (list no. 58). `European Parliament and Council of the European Union (2014). *Directive 2014/24/EU of 26 February 2014 on public procurement and repealing Directive 2004/18/EC* (consolidated version of 1 January 2026). Publications Office of the European Union. Available at: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02014L0024-20260101 (accessed 2026-12-04).` The author line and the label disagree ("European Union, 2014" in the text): use label `[2171, European Parliament and Council, 2014]`.
3. 2123 (list no. 27). Title lists MI300X and GB200, which the chapter does not use: `Microsoft (2026). *Azure Retail Prices REST API, filters armSkuName eq 'Standard_ND96isr_H100_v5' and armSkuName eq 'Standard_ND96isr_H200_v5' (currency USD).* Microsoft Azure. Available at: https://prices.azure.com/api/retail/prices?$filter=armSkuName eq 'Standard_ND96isr_H100_v5' and https://prices.azure.com/api/retail/prices?$filter=armSkuName eq 'Standard_ND96isr_H200_v5' (accessed 2026-12-04).`
4. 2121 (no. 26). The title names two regions, the fragment URL one: add `https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/eu-north-1/index.json` to the Available-at line (the Stockholm prices 8.466 and 17.905 used in L126 come from it).
5. 2145 (no. 6). Fragment URL lacks the query that gives the band: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?geo=SE&geo=DE&nrg_cons=MWH70000-149999&time=2025-S2`.
6. 2112 (no. 53). Add to the title "(call of 10 November 2026)"; the transcript PDF itself carries no date (date from 21F-30).
7. 9017 (no. 54). Add publisher: `CoreWeave, Inc. (2026). *CoreWeave Q2 2026 Earnings Call (corrected transcript, 11 August 2026).* FactSet CallStreet. Available at: https://s205.q4cdn.com/133937190/files/doc_financials/2026/q2/CRWV-US-CORRECTED-TRANSCRIPT-CoreWeave-Q2-2026-Earnings-Call-11August2026.pdf (accessed 2026-12-04).`
8. 2180 (no. 14). The fragment URL is the repository root; the chapter quotes the summary.csv rows: `https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/main/summary.csv`. 2181 likewise (summary_results.json under inference_results_v5.1; the v5.1 power run is the Lenovo SR680a V3 B200 x8 row, ID to be looked up).
9. 2136 (no. 37). Title and page snapshot end April 2026: add "(page as read 4 December 2026; the snapshot ends April 2026)".
10. New entries needed if the Nscale sentence keeps naming outlets (verified this round by search; each to be opened and dated before use): Computing, "Microsoft pulls out of Nscale deal, putting $35bn IPO at risk", https://computing.co.uk/news/2026/ai/microsoft-exits-nscale-deal-ipo-at-risk (October 2026); Data Center Dynamics, "Microsoft pulls out of delayed Nscale data center in Loughton, Essex", https://datacenterdynamics.com/en/news/microsoft-pulls-out-of-delayed-nscale-data-center-in-loughton-essex. Data Center Knowledge and The Next Web were not found: remove them or supply their URLs. The dollar figure (USD 3.22 billion, from the S-1 in ledger 21I-36) is no longer in the chapter and the S-1 was never read.
11. 9028: URL is plain text in the fragment (no link wrapper); fragment 2170 is uncited (drop, or keep for Chapter 20). Duplicate-URL pairs and uncited fragments as R3 (to drop at renumbering).

Ledger items still open (no chapter text affected): 21H-29 "12% annual increase in London" and ">= 10%"; 21G-17 "+10%" against the v5e europe-west4 row; 21K-10 GB200 899,005 against live 901,058; claims_21K "0.029 Wh" and "2.1 Wh"; model section 21 closing line still reads "4.0 to 5.9 (H200) and 3.7 to 6.8 (B200)" (the chapter is now right, the model output text is stale).
