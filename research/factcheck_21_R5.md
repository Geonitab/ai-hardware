# Fact-check, Chapter 21 (Economics), Round 5 (final delta round)

Date: 2026-12-04. Scope: the changes in commit 0338137 ("Chapter 21 revision round 4") against 0712873 ("Critic round 4 for Chapter 21"), checked against `research/claims_21K.md`, `claims_21G.md`, `claims_21I.md`, `claims_21F.md`, `claims_21H.md`, `research/critic_21_round4.md`, the MLPerf results files re-read from the public repositories, and a recomputation of the model. Wording-only edits ignored. The chapter and the ledgers were not edited.

Method limits: MLPerf v6.1 `summary.csv` and v5.1 `summary_results.json` were fetched from raw.githubusercontent.com and read directly. The CoreWeave 10-Q on sec.gov returned HTTP 403 to automated access and was not re-read; its figures are checked against ledger rows 21I-01, 21I-06, 21I-07, 21I-08 (quotation from the filing) only.

## Counts

Items checked: 41. Confirmed: 32. Confirmed with a qualification: 3. Discrepancies against the ledgers: 3 (F1 to F3, F1 the most important). Low-severity wording or provenance points: 6 (F4 to F9). Unverifiable here: 1 (10-Q read directly).

## 1. DeepSeek-R1 anchor row of Table 21.2 (N3)

| Claim in the chapter | Source check | Result |
|---|---|---|
| 56,121.3 tokens/s, v6.1, CoreWeave, 8x B200, Server | v6.1 summary.csv: CoreWeave, closed, available, datacenter, "B200-SXM-180GBx8_TRT", deepseek-r1, Server, 56121.3, 8 accelerators, weight type fp4 | Confirmed |
| 18,592.2, v5.1, NVIDIA, 8x B200 | v5.1 summary_results.json: ID 5.1-0069, NVIDIA, DGX B200 (8x B200-SXM-180GB, TensorRT), deepseek-r1, Server, fp4, 18592.2, available, closed | Confirmed |
| Ratio 3.0 | 56,121.3 / 18,592.2 = 3.019 | Confirmed |
| Submitters differ (NVIDIA v5.1, CoreWeave v6.1) | Yes. v6.1 has no NVIDIA 8x B200 DeepSeek-R1 Server row (NVIDIA's v6.1 rows are GB200 NVL72). Other v6.1 8x B200 Server rows: Nebius 55,869.0 (closed), ScitiX 59,668.3 (open division, not comparable) | Confirmed |
| First-token limit 2,000 ms, per-token limit 80 ms, so at least 12.5 tokens/s per user | 21K-12 (MLPerf inference rules, DeepSeek-R1 Server 2000 ms / 80 ms); 1/0.080 = 12.5 | Confirmed |
| "Reasoning tokens count as output" | Reference length is output tokens per sample (21K-13, TOKENS_PER_SAMPLE about 3,700 to 3,800 in the results); consistent | Confirmed |
| "attributed to software in the evidence record" | The only attribution is the research agent's own sentence in claims_21K.md (the "software effect" note); no MLCommons or submitter statement. v5.1 NVIDIA ran TensorRT 10.11; v6.1 CoreWeave ran TensorRT-LLM with Dynamo (21K-09) | Qualified, see F5 |
| "computed outside the printed code" | True: the printed code has four anchors and DeepSeek-R1 is not among them; `research/model_21/full_model.py` section 16 holds it | Confirmed |
| USD 0.084 at u = 100% on this anchor; 0.56/0.084 = 6.7; "throughput factor of 0.15" | Recomputed: own EUR 14.6735 per hour / (56,121.3 x 3.6e-3 = 202.04 M tokens per hour) = EUR 0.07263 = USD 0.08352; 0.56/0.0835 = 6.70; 0.0835/0.56 = 0.149 | Confirmed |
| InferenceX USD 0.56 at 50 tokens/s per user, DeepSeek-R1 FP4 on B200 | 21K-22 (quotation) | Confirmed |

## 2. Proposition 5, lessor counter-evidence (N7)

| Claim | Check | Result |
|---|---|---|
| USD 132.3 billion unsatisfied performance obligations | 21I-08: "$132.3 billion of unsatisfied RPO" at 30 September 2026 | Confirmed (ledger) |
| 36% within 24 months, 38% months 25 to 48, the rest by month 86 | 21I-08 quotation: 36% over the initial 24 months, 38% between months 25 and 48, the remainder between months 49 and 86 (the remainder is 26%) | Confirmed (ledger) |
| "contracted revenue not yet delivered, net of estimated variable consideration, not cash" | 21I-08 note and synthesis item 2 | Confirmed |
| "depends on capacity being built and energised" | The ledger support is the (now deleted) Nscale rows plus CoreWeave's own definition ("amounts that may not be recognized ... due to delivery delays"); the chapter sentence no longer has the Nscale basis | Qualified, see F4 |
| "committed contracts average about five years (Proposition 4)" | 21F-28 (source 2111, the 10-K): weighted-average duration of about five years at 31 December 2025, when RPO was USD 60.7 billion. Not from the 10-Q | Qualified, see F4 |
| USD 41,600 million recourse, 5,273 non-recourse, interest 846 on revenue 3,661, 9% to 15%, DDTL 5.0 "depreciable cost of GPU servers", no loan-to-value stated | 21I-01, 21I-06, 21I-07, synthesis item 6 | Confirmed (ledger) |
| "two unnamed customers were 24% and 30%" | Not re-read here (carried from Round 4, where it was confirmed) | Unchanged from R4 |
| Source number 2138 for the 10-Q | The ledger lists the same filing as 2160. Both are the 10-Q of 30 September 2026 (bibliography_21G.md has 2138, bibliography_21I.md has 2160, same title and URL). 2138 has a bibliography entry | Confirmed; duplicate ID for integration only |
| Nscale gone | `grep -i nscale|loughton|2170` on the chapter: no hits | Confirmed |

## 3. Own-cost boundary sentence and the 10% uplift

Recomputed the model (FX 1.15, 8%, 5 years, PUE 1.3, uplift 10%): own cost B200 EUR 14.6735 an hour (13.3396 before uplift). Uplift per server-year on that base: 13.3396 x 0.10 x 8,760 = EUR 11,685, so "about EUR 11,700 per server-year" is correct for the Table 21.2 base (Swedish price, Epoch facility charge).

Boundary sentence (scope paragraph and Table 21.2 server-price row): "USD 250,000 ... of which the server itself is about USD 190,000" matches 21H-18 ("total upfront capital cost per server ... $250k", "server price about $190k"). See F6 for "all-in". The remark that 1.6 comes from the per-GPU ratio (3.9M/72 over 250k/8 = 1.73, 1.6 to 1.7 stated) matches 21H-18. The opening's "L3 Interconnect only as the node-level share of the server price" now appears.

## 4. Hansa and Nordvik

Recomputed from the model:

| Figure | Chapter | Recomputed | Result |
|---|---|---|---|
| Hansa capacity, demand, u | 3,539.7 bn, 800 bn, 22.6% | 2 x 202.037 M x 8,760 = 3,539.7 bn; 22.60% | Confirmed |
| Own cost, colocation EUR 145 per kW-month, German price | 279,942 excl. taxes; 295,265 incl. | 279,942.5; 295,265.5 | Confirmed |
| Per claim | 0.0700; 0.0738 | 0.06999; 0.07382 | Confirmed |
| Pay-per-use rent b = 1 | 234,137 a year; 0.0585 a claim | 0.29268 x 800,000 = 234,144 (model 234,137); 0.05853 | Confirmed (rounding) |
| u* at b = 0.8 | 21.6% to 22.8% | 0.8 x 15.978/59.130 = 21.6%; 0.8 x 16.853/59.130 = 22.8% | Confirmed |
| "within EUR 13,000 of zero" at b = 0.8 | Table 21.7: -12,729 and +2,594 | Matches RESULTS.md table 20 | Confirmed |
| Committed index rent | 931,150 (two servers); 465,575 (one server at b = 0.75) | 2 x 8 x 7.64/1.15 x 8,760 = 931,150; half 465,575; one server capacity 1,327 bn at b = 0.75 against 800 bn | Confirmed |
| Hansa uplift "about EUR 11,700 per server-year" | 11,700 | On the Hansa colocation basis the uplift is EUR 12,725 (German excl. taxes) or 13,421 (incl.) per server, EUR 25,450 or 26,840 for two servers | Qualified, see F2 |
| Nordvik own cost | 14.674 x 730 = 10,712 a month; EUR 5.36 per M; u = 0.84% | 10,711.7; 5.356; 2/237.1 = 0.84% | Confirmed |
| Nordvik hosted, break-even | USD 0.60 = EUR 0.52; 1,043 a month; 8.7% | 0.5217; 1,043; 8.66% | Confirmed |
| EUR 12,500 a year hosted; owned about 129,000 | 12,516; 128,540 | Confirmed (rounding up of 128.5) |
| Owned option passes EUR 216,000 "within two years" | 1.7 years | Confirmed |
| "if ... at or below EUR 0.75 ... the trigger is a tenfold rise in demand" | Break-even u = 0.0452/p: 8.7% at 0.52 (10.3 times 0.84%), 6.0% at 0.75 (7.2 times) | Discrepancy, see F3 |
| EUR 0.75 target; YAML expected_u 0.0084, break_even 0.087 | 1,500/2,000 = 0.75 | Confirmed |

Hansa profile and the "inside the Union cloud, estate for regulated workloads" wording not re-read against EXAMPLE_ORGANISATIONS.md (unchanged since R4 apart from the clauses above).

## 5. Financing-adjusted AWS ratio statement (N4)

The chapter states that the ratio is an upper bound, that it includes prepayment and a volume commitment, that "the financing-adjusted figure was not computed", and gives Azure one-year 1.56 as "the lower bound on the hyperscaler lists". Arithmetic: 6.88/2.59 = 2.656; 12.29/5.40 = 2.276; 12.29/7.87 = 1.562; 3.08/2.88 = 1.069; 1/0.93 = 1.075. All reproduce. The statement "not computed" is honest. But see F1: 1.56 is not the lower bound on the lists in the ledger, and a financing-neutral AWS figure is already in the ledger.

## 6. Verdict words (N2): every place

T0, T2, T3 and T5 appear with a verdict in these places, all with the same sentence:

| Claim | Opening (line 3) | Answer in brief (line 7) | Proposition | What this means (line 242) | Summary (line 343) |
|---|---|---|---|---|---|
| T0 | not mentioned | "T0 is open: not tested in this chapter, because the model prices a server as one block." | none | identical | identical |
| T2 | "bears on", verdicts in Summary | "T2 is open on its disconfirmer, which was not run." | none | identical | identical |
| T3 | "bears on", verdicts in Summary | "T3 is open: the accounting fact is not a test, and delivery time is untested." | Prop 4 (line 200): "an accounting fact, not a test of T3" (no verdict word) | identical | identical |
| T5 | "bears on", verdicts in Summary | "T5 is open on its disconfirmer, priced for term and region on price lists and an index; sovereignty and lock-in are not priced." | Prop 6 (line 224): identical | identical | identical |

Result: identical in all four verdict places (lines 7, 242, 343, and 224 for T5); only the rubric words "open" are used; "tested here" in Proposition 6 is gone. Line 240 ("Proposition 6 ... open for sovereignty and lock-in") restates, with different words, the T5 content but names a proposition, not a thesis claim, and does not conflict. No verdict contradicts another. See F7 for the one gap.

## 7. Sources list

Programmatic check of docs/21_economics.md: 68 distinct source numbers cited in the text, 68 entries in Sources numbered 1 to 68 without gaps, each entry's bracket number is cited, none cited and unlisted, none listed and uncited. Every cited number except 2 and 10 (series volumes, entries exist in the series bibliography) has an entry in `research/bibliography_21F/G/H/I/K.md` (checked all 66 against `Source [N]`). Nscale (2170) and the three news outlets are gone from text and Sources. No em-dash or en-dash in the body. `bookengine` is not on this machine's PATH, so `audit_references` and `verify_sources` were not run.

## 8. Table 21.5 rows added

New row "Hyperscaler on-demand, Azure ND H200 v5 and AWS Stockholm" (E3): Azure Sweden Central H200 13.78 (21G-13: 110.272/8 = 13.784), AWS Stockholm p5en H200 8.47 (21G-05: 8.4658), us-east-1 7.91 (21G-03: 7.912), p6-b200 B200 17.91 (21G-05: 17.9053), us-east-1 14.24 (21G-04: 14.2416). All confirmed. The text values now traceable: Azure Sweden Central 10.3 times (13.784/1.343) and a* 10%; AWS Stockholm 6.3 (8.466/1.343) and 8.5 (17.905/2.111), a* 16% and 12%. The renamed contract-offers row is a label change only; its values (Google 4.65, 7.09, Azure 6.86, AWS 6.87) unchanged from R4.

## Discrepancies and points

**F1 (substantive). Proposition 6: "Azure's one-year 1.56 ... is the lower bound on the hyperscaler lists" and "1.56 to 2.66 on hyperscaler lists".** The ledger holds lower on-demand-to-committed ratios that carry no prepayment: Google a3-highgpu-8g 1-year CUD is 30.6% below on-demand (21G-16), a ratio of 1.44; a3-ultragpu 31.1% below, 1.45; AWS p5 1-year Convertible No Upfront 43.344 against 55.04 (21G-07), 1.27, and All Upfront 40.45, 1.36. So 1.56 is the lower end of the rows in Table 21.5, not of the lists. The same rows give the financing-neutral AWS 3-year figure that the chapter says was not computed: 3-year Standard No Upfront 23.77728 (21G-06), 55.04/23.777 = 2.31 (and Partial Upfront 22.02, 2.50), against 2.66 all upfront. Either word the bound as "the lowest ratio among the rows of Table 21.5" or add the Google and AWS one-year rows to the table and restate the range as about 1.3 to 2.7; the 2.31 can replace "not computed".

**F2 (number on the wrong basis). Hansa: "The 10% uplift ... is about EUR 11,700 per server-year."** 11,700 is the uplift on the Table 21.2 base (Swedish price, Epoch facility). On Hansa's colocation basis at the German price it is about EUR 12,700 (excl. taxes) to 13,400 (incl. taxes) per server, about EUR 25,000 to 27,000 for the two servers, which is twice the b = 0.8 gap of EUR 12,729. The conclusion (sign inside model uncertainty) is stronger than stated, not weaker. Say "about EUR 12,700 to 13,400 per server-year at Hansa's inputs, about EUR 25,000 to 27,000 for two".

**F3 (internal inconsistency). Nordvik: "If an eligible EU-hosted per-token service is available at or below EUR 0.75 per million tokens, the form is hosted and the trigger is a tenfold rise in demand."** The tenfold (u* of 8.7%) holds only at the reference price of EUR 0.52. At EUR 0.75, u* = 0.0452/0.75 = 6.0%, 7.2 times the assumed demand; at DeepInfra's USD 0.17 it is 31 times. Say "a rise in demand of about 7 times at EUR 0.75 and 10 times at the reference price".

**F4 (provenance, low).** In Proposition 5 "its committed contracts average about five years" follows "The same filing records", but the five years is from the 10-K at 31 December 2025 (source 2111; RPO then USD 60.7 billion), not the 10-Q; it is nine months older and RPO has since doubled. Name the date or source. "depends on capacity being built and energised" no longer has its ledger support (the Nscale rows); the CoreWeave definition (delivery delays) supports part of it.

**F5 (provenance, low).** Table 21.2 "attributed to software in the evidence record": the attribution is the research agent's inference (claims_21K.md note), not a statement of MLCommons or either submitter. Better: "which the author reads as software (TensorRT-LLM with Dynamo in v6.1 against TensorRT 10.11 in v5.1)". It can be added that the 3.0 times holds across submitters in v6.1 (Nebius 55,869.0 also closed 8x B200), while other v5.1 8x B200 results (Dell 13,913 and 13,963, GigaComputing 15,978, Google 14,631) lie below NVIDIA's 18,592.

**F6 (low).** "Own cost is the all-in server price (USD 250,000 per H100-class server ...)": the source says "total upfront capital cost per server" for the H100; "all-in including networking, storage and other items" is stated only for the GB200 NVL72 rack (USD 3.9 million). The critic's N5 and the chapter treat the USD 250,000 as all-in; it is a reasonable reading, but it is the reading.

**F7 (low).** "T2 is open on its disconfirmer, which was not run" does not say what the disconfirmer is; the blueprint's wording (evidence that peak figures or list prices predict token cost as well as the ledger does) and open issue 10 hold it, the chapter does not.

**F8 (low).** Proposition 3 "17% against the AWS p5en list" uses the us-east-1 price (7.91); the new Table 21.5 row lists Stockholm (8.47, a* 16%) first. Name the region.

**F9 (housekeeping).** The ledger lists the 10-Q as 2160, the chapter and bibliography use 2138 (same filing); `bibliography_21I.md` still holds 2170 uncited; chapter citations do not depend on either.

## Unverified

- The CoreWeave 10-Q figures were not re-read from the filing (sec.gov refused automated access); they rest on ledger rows 21I-01, 06, 07, 08 with the filing quotations.
- `bookengine run audit_references`, `verify_sources`, `fetch_eu_law` were not run (command not on PATH); the delta contains no new EU-law claim.
- Customers 24% and 30% of revenue not re-checked this round (unchanged text).
