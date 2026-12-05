# Fix report D, Chapter 20 (2026-12-05)

Changed: `docs/20_supply_chain_and_geopolitics.md`; new `research/bibliography_fix_D_20.md` (3360), `research/claims_20F.md`, `research/cross_fix_D_20.md`, `research/open_issues_20.md`.

What changed in the chapter
- Intel foundry row now cites the Intel 10-K (source 3360) instead of AMD's (error); Sources entry 56 added.
- T3 given the D3 wording in the opening and in What this means and the Summary; T5 verdict now "supported for exposure, not tested for realised effect, open for T5 as stated".
- Chips Act 2.0 status dated (Parliament Legislative Observatory, read 2026-12-05); Article 40(1) report and Digital Decade review (Decision Article 4(2)) named as not found; ECA 11.7% described as a value-chain revenue share.
- Wood Mackenzie geography caveat stated; Table 20.3 introduction says dates and thresholds were checked against the Federal Register and that rules are read in *AI Export Control*.
- Nordvik sentence aligned with Chapter 25 (hosted tokens, dormant site).

Verified in this round (ledger 20F): TrendForce, Counterpoint, Supermicro, Micron, ASML sales, BCG and SIA, Wood Mackenzie, interim final rule text, Proclamation 11002, Chips Act articles, Decision 2022/2481, Directive 2014/24/EU, NIS 2, Chips Act 2.0 text, Intel 10-K. No numeric mismatch found in these. Vera Rubin does not appear in the chapter (D1 not needed).

Not verified: see open_issues_20.md (TSMC and NVIDIA transcripts, 10-Q, 2026/2288 annex, Swedish act, Exhibit 6 zero). No sub-agent tool was available: critic, fact-check and editor rounds were not run and should be run by the coordinator.

Tests: `validate_diagram_readability` (diagram 20 passes; other chapters' diagrams fail, not mine) and `check_mermaid_diagrams` (all match). `bookengine test` was started; see the reply.

## Second round (critic objections 1 to 20)
1-3: one T3 wording everywhere, premises labelled untested; verdicts T0 not tested, T3 not tested here, T5 open. 4: Proposition 2 headline and Answer reworded (one builder ranks, no chip-side source ranks). 5: motive inference cut, symmetric clause in scope paragraph. 6: 7 nm and below named as such. 7: source 3361 added and cited. 8: YAML sources mapped. 9: 10-Q Note 10 and 2026/2288 Annex re-read; call quotes, Proclamation bands and Exhibit 6 zero stated as not re-opened (Limitation column added to Table 20.4). 10: "in the sources read", scope in ledger 20F-20. 11: Intel 14A labelled speculation; N3 fabs, 2027 tender and 17 February dates labelled. 12: LOU and Cybersäkerhetslag read and cited (1174, 1200); DORA as the profile reads it. 13: titles confirmed. 14: falsifier scoped to a European buyer. 16-20: Prop 1 headline, dates, garbled sentence, counter-position split by thread, Summary shortened, Grade column added to Table 20.3.
Not verified: see open_issues_20.md. Prose about 6,970 words. Checks: fetch_eu_law check ok; format_citations --check flags only 3360 and 3361 (fix-file sources); diagram checks pass for Chapter 20.
