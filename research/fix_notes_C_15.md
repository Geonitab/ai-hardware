# Fix notes, Chapter 15 (key C, 5 December 2026)

Prose by prose2: 7,581 words (ceiling 8,000; start 7,319 by the same script, then +800 of required additions, -540 of cuts). Not 5 per cent below the start; see below.

## What changed (docs/15_generations_of_tokens.md, by section)
- Answer in brief, propositions list (now one sentence), scope sentence on "constant quality" (ROUGE 99.9 on one OpenOrca task only).
- Table 15.2: column "Year of first availability or sale reported" (D2); H100 "planned to roll out" (r1 mismatch); GB200 row points to Chapter 16 for rack power (F1); Vera Rubin row: 2026, "NVIDIA states that it has shipped; no delivery count is public" with the 17 November 2026 press release [125] (D1), sparse footnote stated.
- Table 15.3: GB300 NVL72 v6.1 rack row (15,779 / 13,123, CoreWeave) and the 4- and 8-accelerator entries; observation four adds the GB300 ratios (1.11/0.89 v6.0; 1.09/0.91 v6.1); v6.1 flagged as outside the compatibility table; Figure 15.2 caption says so.
- Software: 2.7x and 1.68x re-read (NVIDIA says "same GB300 NVL72 hardware"; the Offline pair is a 72-accelerator entry against an 8-accelerator entry); 1.5x disaggregation is a 72-GPU GB200 rack against an 8-GPU DGX B200 (also Table 15.4); Proposition 2 states the H100 confounds (precision unstated in v4.x, v4.0 first LLM round).
- Decomposition: the "bracket" is withdrawn (peak is neither floor nor ceiling); 1.9 times a year is an upper bound including FP4 step, 2.2 to the v6.0 round.
- Independent benchmarks: "agree" replaced by "same order, no corroboration". Rubin Preview: scale and precision stated; "expected" removed from NVIDIA's 10x (a present-tense vendor statement; Table 15.5 row now "vendor statement").
- Joules: "two Lenovo 8x B200 systems"; Proposition 4 no longer ranks factors; Table 15.6 grades ML.ENERGY and Samsi both "E2 (preprint)".
- Cost: ECB confirmed; embedded YAML and Python equal `charts/` (capex null; cross-channel ratios; break-even capex); short-context scope sentence; cross-channel sign (H100 3-year reserved 0.421 against B200 on demand 0.743, 1.77 times); F9 paragraph (unit step, inputs 1.0801, 6 years, band IG 2026-S1 against Chapter 21's 1.15, 5 years, band IF 2025-S2, no recomputation); T3 form (chip half); Amazon quote re-cited to [1147], Meta dropped; "provisional" removed for SE and DE; T2 test against peak per euro (FP8 peak 1.07 and 0.83, FP4 peak 0.53 and 0.42, ledger 0.76 and 0.59); Proposition 5 limited to renter list prices.
- Hosted prices: Fable 5.2 at 8/40 added, Opus tier wording, Opus 5.5 per same text about 26; caption of Figure 15.4 mentions the marker; Table 15.8 row flags the 1.9 as throughput and an upper bound; Proposition 6 "indicative".
- Rebound: Table 15.9 scope wording corrected (r1); "must have fallen" replaced; Proposition 7 reworded.
- Counter-position: power-constrained operator's view added with its answer; ledger line pointed to the conclusions.
- Nordvik: one target TKL-NR-2501 (Chapter 25, Mode 1); TKL-NR-1501 labelled illustrative and superseded; "no data centre today"; Hansa uses break-even capex.
- Summary: T2 "narrow support" with its limits; "list price is not evidence of cost". Sources: [125] and [1147] added (no new source number in the 3260 to 3279 range was needed; no bibliography_fix file).
- Figure 15.3 caption names the reserved-price line.

## Verified this round (source, date, result)
All on 2026-12-05 unless stated. ECB XML (1.0801, 2026-12-04): confirmed. AWS eu-north-1 offer file 20261203190139: p5.48xlarge 58.8928, p6-b200.48xlarge 143.24201: confirmed. Nebius prices page: H100 4.50, B200 8.50: confirmed. MLPerf v5.0 and v5.1 summary_results.json: Fujitsu 4,952.05 and 4,994.26 W, Lenovo 10,401.0 and 10,434.7 W: confirmed. MLPerf v6.1 summary.csv: CoreWeave GB300 NVL72 72x Llama 2 70B 1,136,100 and 944,902; Oracle and NVIDIA 8x entries: confirmed. NVIDIA v5.0 blog "up to 1.5x in the last year": confirmed. NVIDIA 1 April 2026 blog "up to 2.7x" (same hardware, six months) and the 1.68x table: confirmed. Sept 2025 blog "nearly 1.5x" GB200 NVL72 against DGX B200: confirmed. Epoch "incomplete and noisy": confirmed. IEA slides (ADB copy): +17%, "almost 20%", "remains close": confirmed. DGX GB200 guide: "approximately 120kW", eight shelves of six 5.5 kW PSUs, N+N, 33 kW input each: confirmed. Cellar text (data/law, AI Act consolidated 2026-07-27): Art 53(1)(a) and Annex XI Section 1 point 2(e): confirmed. Anthropic Opus 5.5 page: 40% less, USD 4 and 20, 20% less than Opus 5: confirmed; pricing page tokenizer "approximately 30%": confirmed. Alphabet 10-K six years; Microsoft two to six; Amazon FY2024 10-K five to six and the quoted phrase: confirmed. NVIDIA Vera Rubin page: "Available Now", footnote 2 Sparse (NVFP4 inference 50 PFLOPS), footnote 3 Dense (training), 10x and one-tenth on Kimi-K2-Thinking 32K/8K: confirmed. HGX page: Rubin NVL8 sparse NVFP4 against HGX B200 dense, Kimi K2-Thinking ISL 4K OSL 4K, "Projected performance subject to change": confirmed. NVIDIA Q3 FY2027 release 17 November 2026: "has shipped": confirmed. Google Gemini pricing page: Gemini 3.8 Flash and 3.6 Flash both double on 2027-01-01 (two Flash models): confirmed. F6 ratios 0.571, 0.630, 0.698 recomputed in r1.

## Could not verify
Meta 5.5-year life (not in [141] or [143]); web.archive.org; MLCommons results pages (403 earlier); items listed in open_issues_15 "Remaining".

## Cross-fixes for other owners
- Chapter 16: the DGX guide (E3) says the GB200 rack's eight power shelves, six 5.5 kW PSUs each, provide N+N redundancy (33 kW input per shelf); check Chapter 16's shelf redundancy for GB300 and Vera Rubin against the guide, and say N+1 or N+N as the guide does. 15 points to Chapter 16 for 135 and 156/187/227 kW.
- Chapter 21 (line 193) and Chapter 23 (line 267): "Meta 5.5 years" is cited to [141] (Alphabet), which does not contain it; [143] (Q3 2026 10-Q) has no such sentence either. Chapter 21 line 200 quotes "the increased pace of technology development" to [141]; the filing is Amazon's [1147] and reads "an increased pace of technology development". Chapter 21 should add why 1.15 USD per EUR and five years (Chapter 15 says only that they are labelled illustrative and not an ECB rate).
- Chapter 14: 0.32 to 0.71 (line 164) against 0.32 to 0.85 (line 172) needs a clause naming the sets; Chapter 15 carries three cells, 0.57 to 0.70; Mode 4 against Mode 1 for the citizen assistant; Ironwood bandwidth 7.37 against 7.38 and its general-availability status (Chapter 15: 31 March 2026 per the Cloud TPU release notes [545]); Rubin 50 PFLOPS is the Sparse specification (page footnote).
- Chapter 17: the Table 15.2 column is "year of first availability or sale reported"; "about once a year" is labelled expected.
- Chapter 4: F1 (rack power).

## Glossary terms
No term changed. "Utilisation" in this chapter is the share of the MLPerf Server rate actually served (unchanged).

## Counts
Prose (prose2): 7,581. Start 7,319. Table 15.2 to 15.11, code and captions excluded.

## Round 2 (critic items 11 to 20, editor rows, cross-chapter)
Applied (docs/15_generations_of_tokens.md; line numbers approximate):
- 11/T2 (abstract, T2 test paragraph, summary): FP8 ranking labelled a straw comparison; FP4 peak gives the sign and overstates the fall (47 and 58 against 24 and 41 per cent); verdict reworded to "supported in size and channel dependence, not in direction"; equal-utilisation and FP4-against-FP8 caveats stated.
- 12 (abstract, Proposition 5, channel paragraph, summary): the span is stated (24 and 41 at the two list prices, 16 against the Silicon Data index H100, 77 per cent dearer against the three-year reserved H100; data span 41 lower to 77 higher). Critic's "25 per cent on Capacity Block" not reproduced: the B200 has no Capacity Block row, so only the 16 per cent (Nebius B200 against index H100, book arithmetic) is given.
- 13 (T3, owner's-case paragraph): accounting life no longer cited as evidence about buildings; 1.9 per year not used there; cadence labelled observable (NVIDIA first-sale years 2022, 2024, 2025, 2026; AMD and Google slower) and expected forward; building half deferred to Chapter 16.
- 14 and 19 (Proposition 6, counter-position): reworded to "hardware throughput cannot account for more than about 1.9 a year, including the one-off precision step, of a decline of 10 or more a year; the remainder is not apportioned"; "hardware-attributable" dropped.
- 15 (Proposition 7): direction supported for tokens, open for work done; disconfirming observation stated as not found because the series is unaudited.
- 16 (Proposition 4): direction graded E5 (two points), watts and tokens E1.
- 17 (observation four, Proposition 1, summary): scoped to Llama 2 70B; model dependence of rack effect added.
- 18: Hansa record marked superseded by TKL-HM-2501 (Chapter 25) and tied to Chapter 14's TKL-HM-1401 as the same estate; Nordvik record already superseded by TKL-NR-2501.
- 20 (Europe): two sentences on regional price (Stockholm 26 per cent above N. Virginia for the B200 instance) and residency, with sovereignty left to Chapters 14 and 21.
- Editor: "decides" replaced by "changes" (line 140); Figure 15.4 caption ending reworded; Source clauses added to Tables 15.1, 15.5, 15.6, 15.8, 15.9, 15.10, 15.11 (15.2 and 15.4 already sourced).
- GB200 NVL72 year: kept 2025; the cited release (26 Feb 2025) reports Blackwell sales in its first quarter (quarter ended 26 January 2025) and does not name the rack; limitation added to the table row.
Verified: Cloud TPU release notes fetched 5 Dec 2026: "TPU7x is generally available (GA)" dated 31 March 2026; Preview 24 November 2025. Chapter 15 is right.
Rejected: critic item 11's demand to lower the verdict to "not in direction" only, kept as "size and channel dependence" (same content, T2 is about the unit); the 25 per cent figure (above).
Cross-fixes: Chapter 14 line 115 ("no general-availability notice was found") should read: generally available 31 March 2026 per Cloud TPU release notes (https://cloud.google.com/tpu/docs/release-notes); also its 6 November 2025 blog says "coming weeks". Chapter 16 lines 7, 35, 291 "GB200 NVL72 shipped 2024": cited sources (149, 842, 900) do not establish 2024 shipment; NVIDIA's first-quarter Blackwell sales statement dates to the quarter ended January 2025, so use 2025 or give a 2024 source; the cadence evidence is NVIDIA only. Chapter 14 TKL-HM-1401 and Chapter 15 TKL-HM-1501 are placeholders superseded by TKL-HM-2501.
Prose (prose2): 7,599. Checks passed: check_charts, format_citations --check, audit_references, validate_figure_captions (no findings for file 15). No new sources.
