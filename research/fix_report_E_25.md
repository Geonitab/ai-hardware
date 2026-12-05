# Fix report E, Chapter 25 (2026-12-05)

## Cost arithmetic
Script kept outside the repository (scratchpad: model25.py, check25.py, heat25.py). Inputs named: USD 1.15 per EUR and five-year life (Chapter 21, Table 21.2), 8%, uplift 10%, PUE 1.3 (server energy) and 1.5 (hall design), ECB 1.0801 and SEK 11.236 (2026-12-04) as sensitivities. Every figure of the worked cases recomputed from these: all Nordvik figures (u 0.84%, EUR 14.67 an hour, 128,540 owned, 59,478 hosted all-in, break-evens 8.7%, 1.8%, 3.9%, ratios 10.3, 2.2, 4.6), site ratios (1,209, 2,951, 5,903), heat model (1.234 MW, 10.8 GWh, margin 85,000, payback 16.6, recovery 143,000 and 210,000, EUR 108 break-even), all Hansa rows (271,593, 286,916, 234,137, 154,527, 162,189, 465,575, a* 26.2% and 27.7%, reversals 1.83, 0.63, 42%, 17.1%, rate cases, sensitivities) and Table 25.5. All agree with the chapter and with Chapter 21 as it stands on this branch. New findings: at 1.0801 the one-year hosted value is EUR 63,327, SEK 711,500, above SEK 700,000 (now in Table 25.5 text); Directive Art 5(14) valuation rule added.
## Fix/D
`git fetch origin fix/D` failed ("couldn't find remote ref"): not available at 2026-12-05. Nothing diffed. Re-check once it exists: diff docs/21_economics.md, and re-run model25.py/check25.py if FX, life, PUE, uplift, facility, anchor rates or the Nordvik and Hansa results change; update Tables 25.1, 25.3 and 25.6 and the three YAML cost fields.
## Changes
- F7: TKL-NR-2501 is the one ledger target, Mode 1; 0201, 1501, 2101 "illustrative records, superseded for the worked case by TKL-NR-2501 in Chapter 25"; TKL-NR-1201 and HWD-NR-1201 not used.
- F8: two Hansa workloads stated side by side. F9: inputs and reasons stated, ECB sensitivity, PUE boundaries. F10/I3/I4/D4: site facts labelled case assumptions, dormant option, 2027 a design case, 2029 or later.
- D1 phrase, D3/T3 text in the chapter, V7: labels of Chapters 15, 17, 21 quoted.
- Law (fetch_eu_law, SFS): DORA Art 28(3), 28(8) reworded (Article does not prescribe a second route); Directive 2014/24/EU Arts 4(c), 5(14), 42, 67, 68 checked; EED Art 26(6) and 26(7)(d) checked and stated; CRA Arts 13(8), 13(19), 69, 71 and Annex I Part II point 1 checked and row rewritten (manufacturer's duty); AI Act Art 51(2); Lag 2016:1145 19 a kap. 2 §, Lag 2025:570 3 §, Cybersäkerhetslag 2 kap. 3 §, OSL 10 kap. 2 a §, Ellagen 4:8 and 8a, Elmarknadslag 6:12 and 13, Fjärrvärmelag 37 a and 37 c checked. Prop. 2026/27:20 status dated (submitted 24 November 2026, undecided on 5 December 2026, riksdagen.se).
- Diagram 25 redrawn top to bottom; passes validate_diagram_readability; PNG re-rendered.
- Trimmed repetition (propositions, counter-positions, closing table, sizing text); prose about 7,300 words before Sources, still over the 7,000 ceiling.
## Not verified
EnEfG § 11 German text; Delegated Regulation 2025/2152 itself; Prop. 2026/27:20 final wording; sub-agent critic rounds were not run in this session.
## Cross-fixes
See research/cross_fix_E_25.md. No new sources (range 3475 to 3499 unused); ECB source stays dated 2026-12-04.
