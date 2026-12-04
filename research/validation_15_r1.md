# Validation of Chapter 15, round 1 (artefacts and arithmetic)

Scope: `docs/15_generations_of_tokens.md`, `research/appendix_a_15.md`, `charts/cost_model_15.py`, `charts/cost_model_15.yaml`, `charts/build_chart_data.py`, and the derived sets `data/llama2_70b_series`, `data/cost_per_mtok`, `data/hosted_model_prices`, `data/rebound_panels` (inputs: `data/mlperf_inference`, `data/gpu_hour_prices`, `data/continuous_benchmarks`, `data/vendor_specs`). The chapter and `docs/29_references.md` were not edited. Method: every derived number was recomputed from the input CSVs and the printed inputs with a separate script, not by the author's script alone. Source texts behind the E1 inputs were not re-opened (no network check); the inputs are taken from the committed CSVs.

## Artefact checks

| Item | Location | Recomputed | Stated | Verdict | Fix |
|---|---|---|---|---|---|
| YAML blocks parse | ch. L181, L420, L437 | all 3 parse (`yaml.safe_load`) | n/a | OK | none |
| Chapter YAML equals committed file | L181-207 vs `charts/cost_model_15.yaml` | byte-identical (also equal to appendix copy) | "assumptions file" | OK | none |
| Chapter Python equals committed script | L216-257 vs `charts/cost_model_15.py` | byte-identical (also equal to appendix copy) | "the files are in charts/" | OK | none |
| Script reproduces Table 15.7 and text | run of `cost_model_15.py` | 20 cells match to 3 dp; owned B200 SE 0.0152; electricity SE 0.00335 | same | OK | none (script prints H100/B200 column order differently from the table; harmless) |
| `build_chart_data.py` regenerates the datasets | scratch copy, re-run | 4 derived CSVs regenerate byte-identical to committed | n/a | OK | none |
| `data/cost_per_mtok/tidy.csv` (80 rows) | recomputed from inputs | all 80 within rounding when the yaml's rounded 3,888.3 and 12,400.5 are used (full-precision 3,888.2875 differs by 1 in the 4th decimal at 5 %) | n/a | OK | none |
| Llama 2 70B series CSV vs `mlperf_inference/tidy.csv` | 46 rows | best-per-cell maxima reproduced for all 46 cells; precision labels agree | Table 15.3 | OK | none |
| Identifiers | L421, L438 | `TKL-NR-1501`, `TKL-HM-1501` unique in `docs/`; format `TKL-xx-NNSS` with NN=15, SS=01 per `EXAMPLE_ORGANISATIONS.md` | same | OK | none |
| Assumptions marked, boundaries stated | YAML, worked example | PUE, utilisation, capex marked ASSUMPTION; FX flagged "digits to be confirmed" | same | PARTIAL | see FX row |
| FX rate not confirmed | L184, L259; `open_issues_15.md` item 1 | rate 1.0801 read through a summarising tool, unconfirmed on the ECB page | printed in a published YAML as "digits to be confirmed" | OPEN | confirm on ECB data portal before release; every euro figure scales linearly with it (1 % rate error = 1 % on all EUR values); remove the note from the printed YAML once confirmed |
| Stale source ids in raw inputs | `data/gpu_hour_prices/*.csv` (1593/1594/1595, 1599, OV01-OV03), `data/mlperf_inference/power.csv` (1503/1504) | provisional numbering, not the chapter's 1552/1555/1560-1563/1533/1534 | derived sets are mapped correctly via `NUM` | MINOR | none in chapter; remap raw inputs or note them as provisional in the SOURCE.md files |

## Arithmetic: worked example and Table 15.7

| Item | Location | Recomputed | Stated | Verdict | Fix |
|---|---|---|---|---|---|
| H100 tokens/s per accelerator | L196 | 31,106.3 / 8 = 3,888.29 | 3,888.3 | OK | none |
| B200 tokens/s per accelerator | L202, L178 | 99,203.9 / 8 = 12,400.49 | 12,400.5 | OK | none |
| B200 wall W per accelerator | L203 | 10,434.7 / 8 = 1,304.34 | 1,304.3 | OK | none |
| AWS per-accelerator prices | L198, L205 | 58.8928/8 = 7.3616; 143.24201/8 = 17.9053 | same | OK | none |
| Step 1: USD to EUR | L211 | 17.90525 / 1.0801 = 16.577 | 16.577 | OK | none |
| Step 2: tokens per accelerator-hour | L212 | 12,400.5 x 3,600 x 0.5 = 22,320,900 | 22,320,900 | OK | none |
| Step 3: cost | L213 | 16.577 / 22,320,900 x 10^6 = 0.7427 | 0.743 | OK | none |
| Table 15.7 (20 cells) | L263-269 | H100 AWS 0.487/0.649/0.974/1.623/4.869; B200 AWS 0.371/0.495/0.743/1.238/3.713; H100 Nebius 0.298/0.397/0.595/0.992/2.976; B200 Nebius 0.176/0.235/0.353/0.588/1.763 | identical | OK | none |
| Throughput ratio B200/H100 per accelerator-hour | L281 | 12,400.5 / 3,888.3 = 3.189 | 3.19 | OK | none |
| Hourly price ratio | L281 | AWS 2.432; Nebius 1.889 | 2.43; 1.89 | OK | none |
| Cost fall at 50 % | L281, L289, summary | AWS 0.7427/0.9738 -> -23.7 %; Nebius 0.3526/0.5953 -> -40.8 % | 24 %; 41 % | OK | none |
| Cost inversely proportional; tenfold 100 to 10 % | L279, Table 15.11 | exactly 10x; B200 AWS 0.371 and 3.713 | same | OK | none |
| Cross-round pairing in the ratio | L178 | H100 is v5.0, B200 is Lenovo v5.1 (12,400.5; v5.0 best 12,305.4, +0.77 %; v5.1 best 12,701, +2.4 %) | "differs by under one per cent" | OK, with a note | state that the B200 row is not the best v5.1 result (12,701) and that the 3.19 is a cross-round figure, against the same-round 3.16 used in Proposition 1 |
| Electricity per accelerator-hour | L285 | 1.3043 kW x 1.3 x 0.0881 = 0.1494 (SE); 0.2148 (DE) | 0.149; 0.215 | OK | none |
| Electricity share of price | L285 | 0.1494 / 16.577 = 0.90 %; 0.1494 / 7.869 (Nebius 8.5 USD) = 1.90 % | 0.9 %; 1.9 % | OK | none |
| Electricity per Mtok at audited load | L285 | 0.1052 J x 1.3 x 0.0881 / 3.6 = 0.003347 (SE); 0.004813 (DE) | 0.0033; 0.0048 | OK | none |
| Swedish price rise | L285 | 0.0881 / 0.0567 - 1 = +55.4 % | 55 % | OK | none |
| "Below one per cent for a renter" | L285 | extra 0.0314 EUR/kWh x 1.3 x 1.304 = 0.0532 EUR/h = 0.68 % of Nebius B200 price | "below one per cent" | OK | none |
| Stockholm vs N. Virginia | L285, L392 | B200 143.242 / 113.933 = +25.7 %; H100 58.8928 / 55.04 = +7.0 % | 26 %; 7 % | OK | none |
| Sweden below Germany | L392 | 1 - 0.0881 / 0.1267 = 30.5 % | 30 % | OK | none |
| Capex step | L287 | 10,000 / (6 x 8,760) = 0.1903 EUR/h | 0.190 | OK | none |
| Owned B200 SE at 50 % | appendix | (0.1903 + 0.1494) / 22,320,877 x 10^6 = 0.01522 | 0.0152 | OK | none |
| Capex sweep (appendix) | appendix | 20,000: 0.0237 / 0.0396, share 28 %; 40,000: 0.0408 / 0.0680, share 16 % | same | OK | none |
| Nordvik ceiling note | L431 | B200 AWS at 30 % = 1.238 | "1.24" | OK | none |
| H100 price channels | L283 | 7.3616; 55.04/8 = 6.88; 47.757/8 = 5.970; 25.44169/8 = 3.180 (3-year standard RI, no upfront) | 7.36; 6.88; 5.97; 3.18 | OK | none |
| "Spans a factor of about three" | L283 | highest 7.36 / lowest 3.18 = 2.31 (2.64 against SemiAnalysis 2.79; 2.31 against Silicon Data 3.19) | "about three" | ERROR (overstated) | write "about 2.3" (or "more than two") and the same in the clause "and so does the cost of a token" |
| Electricity "below two per cent of the hourly price" | L289 (Prop. 5), summary | SE: 0.9 % AWS, 1.9 % Nebius; DE: 1.3 % AWS, 2.7 % Nebius | "below two per cent" | PARTIAL | add "at the Swedish price"; at the German price the Nebius share is 2.7 % |
| Owner's electricity vs capex | L287 | 0.190 capex vs 0.149 electricity per hour; electricity is 44 % of owned cost at the unit step, 16 % at EUR 40,000 | "against EUR 0.149" | OK arithmetic; see weakness 2 | add one clause that the unit step is far below a delivered system price per accelerator and give the 40,000 row of the appendix sweep |

## Arithmetic: throughput, ratios, percentages

| Item | Location | Recomputed | Stated | Verdict | Fix |
|---|---|---|---|---|---|
| Table 15.3, all 46 cells | L82-91 | match the CSV and an independent best-of-cell rebuild from `mlperf_inference/tidy.csv` (e.g. 2,962.5 printed as 2,963; 2,628.5 as 2,629) | same | OK | none |
| B200 vs H100, v5.0 | L96, L104 | Server 12,305.4/3,888.3 = 3.165; Offline 12,357.2/3,913.3 = 3.158 | 3.16; 3.16 | OK | none |
| B200 vs H200, v5.0 Offline | L96 | 12,357.2 / 4,431.6 = 2.788 | 2.79 | OK | none |
| B200 drift v5.0 to v6.1 | L96 | +3.89 % Offline; +4.02 % Server | +3.9; +4.0 | OK | none |
| B300 vs B200, v6.1 | L96 | +12.49 %; +12.14 % | 12.5; 12.1 | OK | none |
| MI355X vs B200 and B300, v6.1 | L96 | +3.71 %, +2.09 %; -7.80 %, -8.96 % | 3.7, 2.1; 7.8, 9.0 | OK | none |
| GB200 NVL72 vs best 8x B200 | L96 | v6.0 Server 0.869, Offline 0.944; v6.1 0.988, 0.967 | 0.87, 0.94; 0.99, 0.97 | OK | none |
| Interactive vs Offline, v5.0 B200 / H200; v6.1 MI355X | L96 | 7,783.2/12,357.2 = 0.630; 2,529.3/4,431.6 = 0.571; 9,298.2/13,314.6 = 0.698 | 0.63; 0.57; 0.70 | OK | none |
| "Interactive is 0.57 to 0.70 of Offline" generalised | Table 15.10, Table 15.11, L96 | the v5.0 H100 SXM Interactive result is 1,751.8 = 0.448 of its Offline 3,913.3 (and 0.45 of Server); H200-NVL 2,016.8 | 0.57 to 0.70 | WEAK | say "0.57 to 0.70 for the three products compared" or add the H100 (0.45); the range as written is a selection |
| RDI result | L96 | 21,821 / 12,837.9 = 1.70 | 1.7 | OK | none |
| H100 software gain v4.0 to v5.0 | L108 | Offline +40.5 %; Server +44.7 % | +40; +45 | OK | none |
| H200 v4.1 to v5.1 | L108 | Offline +1.3 %; Server +3.8 % | same | OK | none |
| MI300X | L108 | v4.1 to v5.1 Offline +18.5 %; v5.1 to v6.0 -0.9 % | +18; -0.9 | OK | none |
| H200 vs H100, v5.0 | Table 15.4 | +13.2 % Offline; +6.3 % Server; 4.8/3.35 = 1.433; 141/80 = 1.76 | +13; +6; 1.43; 1.76 | OK | none |
| Peak ratios | L62, Table 15.4, L142 | 4,500/1,979 = 2.27; 8/3.35 = 2.39; 9,000/1,979 = 4.55 | 2.3; 2.4; 4.55 | OK | none |
| Vendor-spec inputs | Table 15.2 | consistent with `vendor_specs/tidy.csv` (dense = sparse halved; B300 FP4 13,500; GB300 15,000; MI300X 2,614.9) | same | OK | none |
| Llama 3.1 405B ratios | L98 | B200/H200 = 192.3/71.7 = 2.68; B200/H100 = 3.53; GB300/B300 = 271.0/246.4 = 1.10; Server 258.7/185.6 = 1.39; Interactive 255.1/95.6 = 2.67; GB200 vs B200 192.9/192.3 | 2.7; 3.5; 1.10; 1.39; 2.67; same | OK | none |
| Vera Rubin Preview | L98 | 16,435.1 / 7,528.8 = 2.18; / 9,055.6 (8x B300) = 1.81 | 2.2; 1.8 | OK | none |
| Growth rate 4.8x over 2.47 years | L142, Table 15.8, Prop. 6, L355 | 12,799.8 / 2,688.0 = 4.76; (4.76)^(1/2.472) = 1.88 per year | 4.8; "about 1.9" | ARITHMETIC OK, METHOD WEAK | the endpoint v6.1 is a round the chapter itself says is outside the compatible range (v4.0 to v6.0). On the last compatible round, v6.0 (12,953.4 over 2.01 years) the rate is 2.18 per year; on v5.0 it is 4.5 per year. Give the endpoint sensitivity (1.9 to 2.2 per year) or state "about 2" and say v6.1 is outside the compatibility table |
| Table 15.3 note: "11,264 Offline" Preview, "thirteen" and "six" submissions | L86-L90 | thirteen B300 8-accelerator and six MI355X submissions in v6.1 confirmed by the CSV notes | same | OK | none |

## Arithmetic: energy, Wh, TWh, tokens

| Item | Location | Recomputed | Stated | Verdict | Fix |
|---|---|---|---|---|---|
| Fujitsu H100 NVL J/token | L150 | 4,952.0 / 18,084.9 = 0.2738; 4,994.3 / 16,848.6 = 0.2964 | 0.274; 0.296 | OK | none |
| Lenovo B200 J/token | L150 | 10,401.0 / 102,909 = 0.1011; 10,434.7 / 99,203.9 = 0.1052 | 0.101; 0.105 | OK | none |
| Generation ratio of J/token | L150, Prop. 4 | 0.2738/0.1011 = 2.71; 0.2964/0.1052 = 2.82 | 2.7; 2.8 | OK | none |
| Model spread on Lenovo | L150, Prop. 4 | 6.0422 / 0.0642 = 94.1 | "about ninety" / "about 90" | OK (rounded down) | say "about 94 times" or "about ninety" consistently; 94 is the figure |
| Interactive limit on Fujitsu | L150 | 0.4490 / 0.2964 = 1.51 | 1.5 | OK | none |
| kW per accelerator | L150 | 10.4347 / 8 = 1.304 | about 1.30 | OK | none |
| Google fleet split | L154 | 0.14 + 0.06 + 0.02 + 0.02 = 0.24; 0.14 / 0.24 = 58.3 %; 0.24 / 0.10 = 2.4 | 58 %; 2.4 | OK | none |
| InferenceMAX inverted | L154, Table 15.6 | 1 MJ per MWh-second: 10^6 / 900,000 = 1.11 J; 10^6 / 2.8 x 10^6 = 0.357 J | 1.1; 0.36 | OK | none |
| ML.ENERGY per response ratio | L152 | 2,192 / 95 = 23.07; 0.312 / 0.209 = 1.49 | 23; 1.5 | OK as quoted | see next row |
| ML.ENERGY internal consistency | L152, Table 15.6 | 0.209 J/token x 627 tokens = 131 J, not 95 J (95 / 627 = 0.152 J/token); problem-solving row is consistent (0.312 x 7,035 = 2,195 J vs 2,192) | "0.209 J per token ... mean 627 ... 95 J per response" | INCONSISTENT | the per-token figure is at batch 128 steady state, the per-response figure evidently at another operating point or token mean; either read Table 1 of [1548] again and state each basis, or drop one of the two figures. As written a reader multiplying gets 131 J and the "23 times versus 1.5 times" contrast is not reproducible (it would be 16.7 times on the per-token basis) |
| Samsi vs ML.ENERGY "order of magnitude" | L152 | 3 to 4 J vs 0.209 to 0.312 J = 10x to 19x | "an order of magnitude apart" | OK | none |
| Proposition 4 "more than ten" between independent studies | Prop. 4 | 3-4 J / 0.209 = 14 to 19x | "more than ten" | OK | none |
| Google tokens growth | L337, L347 | 3.2 x 10^15 / 9.7 x 10^12 = 330; 3.2 x 10^15 / 4.8 x 10^14 = 6.7 | about 330; about seven | OK | none |
| IEA doubling | L345 | 945 / 415 = 2.28 | "more than doubling" | OK | none |
| Chart data, Figure 15.5 | `rebound_panels/tidy.csv` | 9.7e12, 4.8e14, 9.8e14, 1.3e15, 3.2e15; 76, 176, 192, 649; 415, 945 | same as text | OK | none |
| Hosted prices, Figure 15.4 | `hosted_model_prices/tidy.csv`, L299 | all list prices and dates in the text match the CSV; Opus 5.5 5 to 4 = -20 % | same | OK | none |
| Fig. 15.4 caption "the unlabelled point at the date of Claude 3 Opus is Claude 3 Sonnet" | L297 | the CSV also holds Claude 3 Haiku on 2024-03-04 (unlabelled) | one point | MINOR | "points" and name both, or check that the chart plots only Sonnet |
| o1 vs GPT-4o | L301 | 44 M / 5.5 M = 8.0; 2,767 / 109 = 25.4 | 8x; 25x | OK | none |
| Energy per Fujitsu run "no H100 SXM power" | L150 | consistent with `power.csv` | same | OK | none |

## Cost model: double counting and boundaries

No item is counted twice. In the rented model price/hour is divided by tokens/hour; capex, PUE, power and depreciation do not enter. In the owned model capex enters only through straight-line depreciation (capex / (6 x 8,760)), electricity enters once (wall W x PUE x price), PUE is applied once and only to electricity, and tokens/hour at utilisation u is the common denominator. At u = 1 the owned electricity per Mtok equals `energy_eur_per_mtok`. The three functions are therefore consistent with each other; the weaknesses below are of boundary and parameter choice, not of double counting.

## Weaknesses a hostile expert would raise

1. **Boundary mismatch in the owned case.** Power is the whole 8-GPU system at the wall divided by eight (host CPUs, memory, fans, NICs included) but capex is the accelerator only (EUR 10,000 unit step). Host, network, rack, building and financing are excluded from capex while their power is included. The step is also well below a delivered B200 price per accelerator, so "electricity 44 % of owned cost" and the 0.190 vs 0.149 comparison in the chapter will read as a finding when it is a parameter. The appendix sweep (28 % and 16 % shares at EUR 20,000 and 40,000) belongs in the chapter text.
2. **Utilisation is one undefined knob.** "Share of the Server rate actually served" mixes demand, burstiness, batching loss and SLA headroom; the Server rate is a vendor-tuned maximum at the 2,000 ms / 200 ms limits for 1,024-token inputs and outputs. A real service at the same limits with 50 % average load may sit at a different point on the throughput-latency curve, so cost need not scale as 1/u. The same u is applied to both generations although the B200 is harder to fill.
3. **Rented prices are 2026 list prices applied to 2025 submissions.** The H100 row is a v5.0 result (April 2025) priced at December 2026 on-demand; its price has since moved by the chapter's own account (SemiAnalysis index 6.62 to 2.8). The hourly price ratio therefore measures a market state, not a generation.
4. **Precision is inside the ratio.** FP4 against FP8 sits in 3.19; the cost fall of 24 to 41 % is cost per output token at different weight precision, with the accuracy target held only by the benchmark's ROUGE criterion, not by any task quality.
5. **Output tokens only.** MLPerf throughput counts output tokens at at most 1,024 in and out; hosted pricing and agentic workloads (27,000-token inputs) are dominated by prefill and cache. The chapter says so in Table 15.1 but the euro table is read as "cost per token".
6. **Power at the wall is one run and probably high.** The Lenovo Power_Result (10,401 W Offline) differs from the raw spl.txt average (9,650 W) by 7 % (`open_issues_15.md` item 6); the chapter does not mention it. Joules per token and the owned electricity figure move by that amount. The H100 comparator is the NVL variant with different hosts, and there is no H100 SXM power run.
7. **FX and PUE.** Single unconfirmed FX point; PUE 1.3 is unsupported by a cited source other than the contrast with Google's 1.09; electricity is a large-consumer, ex-VAT, provisional Eurostat price for one half-year, applied at constant draw.
8. **No uncertainty bands.** Best-of-cell maxima (stated), one submission per rack cell, and no run-to-run spread; the 3.16 and 3.19 are presented to three significant figures.
9. **Depreciation.** Accounting life of six years, no residual value, no cost of capital, no failure or spares allowance; a six-year life spans two product generations.
10. **Rate of improvement.** 1.9 per year depends on endpoint (1.9 to 2.2 per year, 4.5 per year from v5.0) and on a one-off precision step; see the table.

## Summary of required fixes (none made; the chapter was not edited)

1. L283: "factor of about three" should be about 2.3.
2. L152 and Table 15.6: reconcile 0.209 J/token with 95 J per response at 627 tokens (131 J).
3. L142, Table 15.8, Prop. 6: give the endpoint sensitivity of the 1.9-per-year rate, or move the endpoint to v6.0, because v6.1 is outside the compatible range.
4. Table 15.10 and 15.11, L96: the Interactive-to-Offline range of 0.57 to 0.70 omits the H100 SXM at 0.45.
5. L289 and summary: qualify "below two per cent" with "at the Swedish price"; Nebius at the German price is 2.7 %.
6. L178 and L281: say that the 3.19 is a cross-round figure (v5.0 H100, v5.1 Lenovo B200) and that the B200 row is not the best v5.1 result.
7. Confirm the ECB rate (open item 1) and remove the unconfirmed note from the printed YAML.
8. Mention the 7 % gap between the raw power log and the published Power_Result, and state the host-power versus accelerator-capex mismatch in the owner's model.
9. L297: two unlabelled points (Sonnet and Haiku) at the Claude 3 date in the CSV.

## Round 1 resolution (2026-12-04, writer)

| Item | Resolution |
|---|---|
| L283 "about three" | Replaced: the H100 price channels span 2.31 (7.36 / 3.18); the chapter gives the channel list and a channel-pair matrix (Table 15.8) instead of a single spread. |
| ML.ENERGY 0.209 J x 627 = 131 J | The per-response figures (95 and 2,192 J, 23 times) are dropped from the chapter; only the per-token figures at batch 128 are kept, with the inconsistency stated (ledger W12). |
| 1.9 per year with v6.1 | Computed on the compatible range: v4.0 to v6.0, 4.8 times in 2.01 years, 2.18 a year ("about 2.2"); the v6.1 endpoint (1.9) is given and marked outside the compatibility table; the figure is called an upper bound and sits in Table 15.10 as "not a price". |
| Interactive range 0.57 to 0.70 | Now 0.45 (H100 SXM) to 0.70, stated for four products only (text, Tables 15.12 and 15.13). |
| "Below two per cent" | Now 0.9 to 2.7 per cent, with the German-price shares (1.3 and 2.7) and the statement that these are shares of a renter's price. |
| Capex and power boundary | The EUR 10,000 capex step is removed; the model's power boundary (whole 8-GPU system at the wall) is stated and the break-even system capex per accelerator is given (EUR 7,851 Sweden, 11,292 Germany); the YAML holds `capex_eur_per_accelerator: null`. |
| Cross-round 3.19 and non-best B200 row | Stated in the worked example (cross-round; Lenovo run is not the best v5.1 result; same-round 3.16). |
| ECB rate | Confirmed on the ECB Data Portal (1.0801 on 2026-12-04); unconfirmed notes removed; every euro figure unchanged and consistent. |
| 7 per cent power-log gap and host power | Stated in the joules section. |
| Unlabelled Claude 3 points | Sonnet and Haiku (and GPT-5.5 Pro, GPT-5 mini) are dropped from Figure 15.4; every plotted point is labelled. |
| Identity checks after the changes | The chapter's YAML and Python blocks are byte-identical to `charts/cost_model_15.yaml` and `charts/cost_model_15.py` and to the Appendix A copies; `build_chart_data.py` regenerated the four derived datasets; the chapter's euro tables are unchanged (Table 15.7 values are those of the script). |
