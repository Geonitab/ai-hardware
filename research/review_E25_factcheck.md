# Fact-check of docs/25_practice_nordvik_and_hansa.md (branch fix/E)

Checked 5 December 2026. Chapter not edited. Line numbers are those of the file as read. Legal texts were read with `bookengine run fetch_eu_law get ...` and `fetch_eu_law sfs get ...`; external figures were re-fetched from the primary pages on 5 December 2026; costs were recomputed independently from the stated inputs (script in the session scratchpad, not the earlier agent's).

Result: 2 MISMATCH of substance (wording), 3 minor MISMATCH, 5 UNVERIFIABLE, all other lines MATCH.

## A. Mismatches and open points (act on these)

| Line | Claim | Source | Verdict | Correct text |
|---|---|---|---|---|
| 232 | "The anchor is a ceiling on the rate, not a floor on cost" | Chapter 21, "The benchmark anchor is a floor" (cost) | MISMATCH (logic inverted) | A ceiling on the rate is a floor on cost. Write: "The anchor is a ceiling on the rate and so a floor on cost" |
| 343 | "Interruption is the normal state of a fleet (Chapter 23)" | Chapter 23 lines 7 and 15: normal state of *synchronous training at scale* (1,000 to 16,000 GPUs); "it covers no inference fleet and no estate of 100 to 1,000 GPUs" | MISMATCH (overextended) | "Chapter 23 finds interruption the normal state of synchronous training at scale and covers no inference estate; for a regulated estate failover is therefore a requirement to be stated, not a finding." |
| 110, 114 | Grid company's "time plan under Ellagen 4 kap. 8 and 8 a §§ ... Elmarknadslagen 6 kap. 12 and 13 §§" | Ellagen 4:8 and Elmarknadslagen 6:12 (time plan for handling and connection); 4:8 a and 6:13 (clear information on how the request is handled, within three months and then quarterly, distribution system operators only) | MISMATCH (minor) | "the time plan under Ellagen 4 kap. 8 § (Elmarknadslagen 6 kap. 12 §) and the handling information under 4 kap. 8 a § (6 kap. 13 §)" |
| 114 | SE3: 6,000 MW is "about 73%" of the transmission queue for data centres | Svenska kraftnät page: Datacenter 500 (SE1) + 1,650 (SE2) + 6,000 (SE3) + 0 (SE4) = 8,150 MW; 6,000/8,150 = 73.6% | MISMATCH (rounding, minor) | "about 74%" (or "almost three quarters") |
| 3 | T3 "reads: Buildings are slower than the vendor cadence of chips: ..." | Chapter 1 line 71: "T3, buildings are slower than chips" | MISMATCH (minor: not the thesis wording) | Drop "reads:" or quote Chapter 1: "buildings are slower than chips: grid connections, long-lead plant and permits take longer than a vendor's generation..." |
| 118, 297, Table 25.4 | Prop. 2026/27:20 "would add ... a cost-benefit analysis above 1 MW"; "submitted on 24 November 2026" | Prop. dated Stockholm 19 November 2026 (government decision); Riksdag record date 2026-11-24; proposed 4 a § Lag (2014:268): a data centre with installed effect above 1 MW must use waste heat if the cost-benefit analysis shows it feasible; entry into force 1 April 2027 | MATCH with nuance | Say "submitted to the Riksdag on 24 November 2026 (decided by the Government on 19 November)". The proposed 4 a § is a duty to use waste heat conditional on the analysis, and it speaks of "installerad effekt", not "total rated energy input" as EED Art 26(7)(d) does. |
| 246 | Vera Rubin NVL72 "NVIDIA states that it has shipped" | Chapter 16: "in production; first customer 30 Sept 2026; no delivery count" | UNVERIFIABLE as worded (differs from Chapter 16) | "in production, with a first customer on 30 September 2026 (Chapter 16); no delivery count is public" |
| 250, 299 | EnEfG § 11 (PUE and reuse data) | German text not retrievable here (gesetze-im-internet.de refused the connection); chapter itself says "not opened" | UNVERIFIABLE | Keep the caveat; check against bibliography entry 946/1031 text in Chapter 19 |
| 114, 155 | Ellagen 4 kap. 8 and 8 a §§ apply "until 2026-12-31", Elmarknadslagen 6 kap. 12 and 13 §§ "after"; Riksdag decision on Prop. 2026/27:20 pending on 5 December 2026 | Section texts read (see below); in-force dates and Riksdag status not checked | UNVERIFIABLE | Confirm ikraftträdande of SFS 2026:1281 and Riksdag status before release |
| 301 | Whether a model used only internally is "placed on the market" is "unsettled" | Author's reading of Chapter 22 | UNVERIFIABLE | Keep as Chapter 22's reading |
| 253-254 | Cloud Sovereignty Framework "publishes no price for a sovereignty level" | Not re-opened | UNVERIFIABLE | Keep, or re-read the framework before release |
| 368-393 | Script comments cite "[2150]", "[2181]", "[2190]", "[2180]", "[2192]", "[2130]", "[2145]" | Not bibliography numbers (bibliography uses 1..N, e.g. 353, 786, 45, 1177, 798, 1166) | MISMATCH (presentation) | Replace with the real numbers: 1166 (Eurostat), 786 (power), 45 (14.3 kW), 353 (anchors), 1177 (hosted), 798 (rent) |
| 800 / Silicon Data | USD 7.64 per GPU-hour (index) | Cited URL is the H100 index page; the B200 figure 7.64 appears on it only as a related-index tile (7-day change +14.0%); it is a live daily index | MATCH with note | Add "daily index, read 5 December 2026" |

## B. Legal sentences against the instrument text

| Line | Claim | Source read | Verdict | Note |
|---|---|---|---|---|
| 110, 87 | OSL 10 kap. 2 a § lets secrecy give way to disclosure to a party that only technically processes or stores the data if that is not inappropriate in the circumstances | `sfs get osl --chapter 10 --section "2 a"` | MATCH | "om det med hänsyn till omständigheterna inte är olämpligt"; text amended by Lag (2023:335) |
| 114, 297 | Lag (2025:570) 3 §: reporting from installed IT power demand of 500 kW | `sfs get 2025:570 --section 3` | MATCH | Reports to the Article 12 database |
| 118, 297 | EED Art 26(7)(d): cost-benefit analysis for a data centre with total rated energy input exceeding 1 MW when newly planned (or substantially refurbished) | `get 32023L1791 --article 26` | MATCH | Text also covers "substantially refurbished" |
| 118, 297 | EED Art 26(6): data centres above 1 MW to use waste heat unless not technically or economically feasible per para 7 | same | MATCH | Duty is on Member States to ensure it |
| 246 | EED Art 12: data centres report | `get 32023L1791 --article 12` | MATCH | 500 kW installed IT, annual |
| 118, 297 | Fjärrvärmelag 37 § negotiation; 37 a § regulated access only for prime heat on the supply line; 37 c § agreement ten years, requester pays connection investment | `sfs get 2008:263` | MATCH | |
| 295, Table 25.4 | Lag (2016:1145) 19 a kap. 2 §: direct award below SEK 700,000; Annex 2 services use the threshold of 5 kap. 1 § | `sfs get 2016:1145 --chapter "19 a" --section 2` | MATCH | |
| 296 | Cybersäkerhetslag (2025:1506) 2 kap. 3 §: supply-chain security as one of the minimum measures | `sfs get cybersakerhetslag --chapter 2 --section 3` | MATCH | Item 4 "säkerhet i leveranskedjan" |
| 295, Table 25.5 | Directive 2014/24/EU Art 4(c): EUR 216,000 for supply and service contracts of sub-central authorities, net of VAT | `get procurement --article 4` (consolidated 2026-01-01) | MATCH | Delegated Regulation 2025/2152 carried into the consolidated text |
| 311 | Art 5(14): no total price, fixed term up to 48 months: total value; longer or open term: monthly value times 48 | `get procurement --article 5` | MATCH | |
| 309 | Arts 42, 67, 68 (technical specifications, award criteria, life-cycle costing) | `get procurement --article 42, 67, 68` | MATCH | |
| 230, 250, 298 | DORA Art 28(8): exit strategies for critical or important functions; alternative solutions and transition plans; exit plans documented, sufficiently tested, reviewed periodically; Art 28(3): register of information distinguishing critical or important arrangements | `get dora --article 28` | MATCH | The chapter correctly says the Article does not prescribe a second route |
| 300 | CRA: Art 71(2) application 11 December 2027; Art 13(8) support period at least five years unless expected use is shorter; Art 13(19) end date at purchase; Art 69(2) earlier products only if substantially modified; Annex I Part II point 1 SBOM covering at least top-level dependencies | `get cra --article 13, 69, 71`; Annex I read in data/law/32024R2847.eng.xhtml | MATCH | Art 14 applies earlier (11 September 2026), not claimed here |
| 301 | AI Act Art 51(2): presumption of high impact capabilities above 10^25 FLOP; duties in Arts 53 and 55 | `get ai_act --article 51, 53, 55` | MATCH | |
| 301 | 512 accelerators for 90 days is about 2.0 x 10^24 FLOP at half of H100 dense BF16 peak | Recomputed: 512 x 90 x 86,400 x 989e12 x 0.5 = 1.97e24 | MATCH | Peak 989 TFLOPS is Chapter 22's assumption |

## C. External figures against primary sources

| Line | Claim | Source | Verdict | Note |
|---|---|---|---|---|
| 27 | gpt-oss-120b 90,204.7 tokens/s and DeepSeek-R1 56,121.3 tokens/s, 8x B200 (CoreWeave), MLPerf v6.1 Server | data/mlperf_inference/tidy.csv (round v6.1, closed, E1) | MATCH | Rules page (master branch): gpt-oss-120b Server TTFT/TPOT 3,000 ms / 80 ms; DeepSeek-R1 2,000 ms / 80 ms. 12.5 tokens/s = 1/80 ms |
| 29, 28 | 14.3 kW provisioned | nvidia.com DGX B200 page: "~14.3 kW max" | MATCH | |
| 29 | 10.437 kW at load | Chapter 21 line 62 (derived from MLPerf v5.1 Lenovo power log) | MATCH (internal) | Not re-derived from the v5.1 repository |
| 30 | Eurostat nrg_pc_205, 2025-S2, band 70,000-149,999 MWh: SE 0.0728 excl. taxes; DE 0.1283 excl., 0.1869 incl. taxes | Eurostat API, fetched 5 December 2026 | MATCH | SE incl. taxes is 0.0917 |
| 31 | 1.0801 USD per EUR and 11.236 SEK per EUR on 4 December 2026 | ECB data API, fetched 5 December 2026 | MATCH | |
| 32 | Nebius on-demand B200 USD 8.50, H100 USD 4.50 per GPU-hour | nebius.com/prices, fetched 5 December 2026 | MATCH | |
| 33 | gpt-oss-120b USD 0.15 input and USD 0.60 output per million tokens | together.ai/pricing, fetched 5 December 2026 | MATCH | |
| 230 | Committed rent USD 7.64 per GPU-hour (index) | silicondata.com (B200 tile) | MATCH with note | see section A |
| 114 | SE3 data-centre applications 6,000 MW; page reviewed 10 November 2026 | svk.se page, fetched 5 December 2026 | MATCH (73.6%, see A) | |
| 246 | GB200 NVL72 about 120 kW | docs.nvidia.com DGX GB200 guide: "approximately 120kW" | MATCH | 120/14.3 = 8.4 |
| 246 | Vera Rubin NVL72 227 kW maximum (MaxP); HGX Rubin NVL8 named alongside the rack | NVIDIA datasheet (MaxP 227 kW, MaxQ 187, MaxLPS 156); NVIDIA newsroom 5 January 2026 | MATCH | 227/14.3 = 15.9 |
| 118 | Heat pump EUR 1.14 million per MW of heat including EUR 0.19 million piping; EUR 24 and 29 per MWh; COP 4.5 | Chapter 19 (DEA catalogue 0.95 + 0.19; Stockholm EUR 190,000 per MW at 8,000 h and 6,541 h) | MATCH | Chapter 25's own note about the piping is correct |

## D. Numbers quoted from Chapters 2 to 24

| Line | Claim | Chapter | Verdict |
|---|---|---|---|
| 21, 28 | USD 400,000 per server, 5 years, 8%, PUE 1.3, uplift 10%; USD 1.15 per EUR | 21 (Table 21.2) | MATCH |
| 21 | Chapter 15: ECB 1.0801, six-year life, EUR 10,000 per accelerator as an unit step (not a price) | 15 (lines 192, 287) | MATCH |
| 56, 60, 81 | 15 input tokens per output token; TTFT 2,000 ms; 12.5 tokens/s; EUR 1.00 and 4.00 per million (TKL-NR-0201, 70B dense) | 2 | MATCH |
| 60 | TKL-NR-1501 EUR 1.5 per million; TKL-NR-2101 EUR 0.75 per million (EUR 1,500 / 2,000 million); TKL-NR-0501 left to Chapter 25; TKL-NR-0601 20 tokens/s; TKL-NR-1201 and HWD-NR-1201 have no body | 15, 21, 5, 6, 12 | MATCH |
| 60 | Chapter 21's hosted figure about EUR 12,500 a year, output tokens only | 21 line 317 (EUR 1,043 x 12 = 12,522) | MATCH |
| 193 | Cloud agent: five calls of 30,000 input and 1,500 output tokens, 150,000 and 7,500 per claim, ceiling EUR 0.20 | 2 (TKL-HM-0201) | MATCH |
| 193, 217 | 6.67 tokens/s (150 ms) assumed in Chapter 2; anchor limit 12.5 | 2 | MATCH |
| 193 | Chapter 21's 200,000 output tokens per claim is 27 times 7,500 | 200,000 / 7,500 = 26.7 | MATCH |
| 230 | Two servers 3,539.7 bn tokens, u = 22.6%, EUR 271,593 / 286,916, 0.0679 / 0.0717, rent 0.0585, a* 26.2% and 27.7%, headroom 0.75 | 21 lines 123, 317, 329 | MATCH |
| 232 | Realised rate 0.15 of the anchor reproduces another source's cost (factor 6.7) | 21 line 146 | MATCH |
| 112 | Chapter 17: 3 MW stage 1 needed by 2029-12; 6 MW stage; 227 kW envelope; Ellevio 2.25 to 6.0 years above 5 MW; no published time below 5 MW; annual cadence | 17 | MATCH |
| 112 | Chapter 16 rack class A about 41 kW | 16 line 200 | MATCH |
| 112, 36 | Chapter 22: 1.2 MW IT, PUE 1.5, 1.8 MW rated input; 1,000 H100-hours of fine-tuning | 22 lines 227, 282 | MATCH |
| 116 | Summer cap 3.26 MW | 19 (12% summer share of 120 GWh over 2,208 h = 6.52 MW; half = 3.26) | MATCH |
| 118 | Chapter 19: ten-year payback needs EUR 29.2 per MWh (second reading) | recomputed 29.19 | MATCH |
| 151, 250, 277 | Chapter 12 defaults: 10 engineer-days, 1% quality drop, throughput 0.70, cost 1.25, 48 h rehearsal, six-monthly retest; open-weight pinned model | 12 (manifest lines 236-262) | MATCH |
| 226 | Wafer-scale: two to four wafers or one to two racks of 256 chips per replica, about 100 kW | 6 line 276 (100 kW is stated for the wafers) | MATCH (power attached to wafers only) |
| 250, 299 | Chapter 19 reads § 11 EnEfG: operator duties from 1 July 2027 | 19 lines 185, 347 | MATCH (as Chapter 19 reads it) |
| 351 | T2: Chapter 21 "supported with limits", Chapter 15 "finds support"; T3: Chapter 17 "supported against the vendor cadence at the connection, weakened for the building and against buyer replacement, open overall"; T5: Chapter 21 "supported for term, open for sovereignty" | 15 line 453; 17 line 286; 21 Summary | MATCH |
| 112 | Chapter 17 and Chapter 23: Nordvik's regional platform hosted elsewhere | 23 line 347 | MATCH |

## E. Independent recomputation of headline costs

Inputs as stated in the chapter (USD 400,000, FX 1.15, 5 years, 8%, facility USD 11,433 x CRF(14 y, 8%) + 309 per kW-year on 14.3 kW, 10.437 kW x PUE 1.3, uplift 10%, 8,760 h).

| Headline figure | Chapter | Recomputed | Verdict |
|---|---|---|---|
| Nordvik u | 0.84% | 2.0 / 237.06 = 0.8437% | MATCH |
| Own server per hour, month, year | EUR 14.67; 10,712; 128,540 | 14.6735; 10,711.7; 128,540.3 | MATCH |
| Hosted all-in per month and year | EUR 4,957; 59,478 (output 1,043; input 3,913) | 4,956.5; 59,478.3 (1,043.5; 3,913.0) | MATCH |
| Break-even u output-only / all-in / 5:1 | 8.7% (10.3x); 1.8% (2.2x); 3.9% (4.6x) | 8.66% (10.27x); 1.82% (2.16x); 3.85% (4.56x) | MATCH |
| At 1.0801: hosted, own, output-only break-even | 63,327; 136,243; 8.6% | 63,327.5; 136,242.9; 8.62% | MATCH |
| Hansa rent per claim and year | 0.0585; 234,137 | 0.058534; 234,137.4 | MATCH |
| Hansa one server excl. / incl. taxes | 135,796 / 143,458 | 135,796.5 / 143,458.0 | MATCH |
| Two servers | 271,593 / 286,916 | 271,592.9 / 286,915.9 | MATCH |
| Hybrid (1 server + 8% cloud) | 154,527 / 162,189; 0.0386 / 0.0405; 41.6% own use | 154,527.5 / 162,188.9; 0.03863 / 0.04055; 41.59% | MATCH |
| Hybrid against rent, two servers | 34% to 31% below rent; 43% below two servers; 57% of two servers | 34.0% / 30.7%; 43.1% / 43.5%; 56.9% / 56.5% | MATCH |
| Break-even server price | 1.83x (1.75x incl. taxes); 1.5x = 202,441; 2.0x = 250,354 | 1.8308x; 1.7508x; 202,440.9; 250,354.3 | MATCH |
| Doubled facility; 3-year life; 12% capital | 177,723; 207,166; 169,465 | 177,722.9; 207,165.6; 169,465.0 (the 12% figure re-annuitises the facility charge too; with the facility charge unchanged it is 164,840) | MATCH (state that the facility CRF is re-priced) |
| Reserve share, cloud share, volume, rent list break-evens | 17.1% / 15.5%; 39% to 42%; 504 to 533 bn (63% to 67%); 0.63x / 0.67x | 17.10% / 15.45%; 38.7% / 42.0%; 504.3 / 532.8 bn; 0.630 / 0.666 | MATCH |
| Committed rent | 465,575; 0.1164; 45.2% | 465,575.0; 0.11639; 45.20% | MATCH |
| Rate sensitivity | 0.55: rent 0.1064, hybrid with two servers 305,649 (0.0764); 0.15: four servers 543,186, hybrid 0.167, rent 0.390 | 0.10643; 305,649.3 (0.07641); 543,185.8; 0.16701; 0.39023. One server stops carrying 92% within 0.75 headroom at a rate of 0.5545 | MATCH |
| Exposure ratio 0.66 to 0.72 | as stated | 0.660 to 0.718 | MATCH |
| 500 kW and 1.2 MW halls | 34 servers, 2.4 trillion, 1,209x; 83 servers, 2,951x and 5,903x | 34; 2.418 trillion; 1,209.0x; 83; 2,951.4x; 5,902.7x | MATCH |
| Heat | 1.234 MW, 0.274 MW, 10.8 GWh, 2.4 GWh, 9%; revenue 259,000, electricity 175,000, margin 85,000; EUR 108 break-even; margin 139,000 at EUR 29; -127,000 at EUR 161; capex 1.41 million; payback 16.6 and 10.1 years; recovery 210,000 (10 y) and 143,000 (20 y); EUR 29.2 and about EUR 30 | 1.2343; 0.2743; 10.81; 2.40; 9.0%; 259,496; 174,920; 84,577; 108.0; 138,638 (3.3% below 143,315); -127,345; 1,407,086; 16.64; 10.15; 209,697; 143,315; 29.19 and 29.43 | MATCH |
| Pump share of rated input | 15% of 1.8 MW | 15.2% | MATCH |
| Procurement | 59,478 x 2 = 118,957; x 4 = 237,913; SEK 668,300 / 1,336,600 / 2,673,200; SEK 700,000 = EUR 62,300; 63,327 = SEK 711,500 | 118,956.5; 237,913.0; 668,295; 1,336,601; 2,673,190; 62,300; 711,542 | MATCH |
| Owning control | EUR 69,000 and 116,000 more; two servers EUR 257,000, 4.3x | 69,062; 116,018; 257,080; 4.32 | MATCH |
| Wall-socket energy | 0.186 J per token | 10,437 W / 56,121.3 = 0.1860 | MATCH |
| Ratio of utilisations | 54 | 45.20% / 0.8437% = 53.6 | MATCH |
