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
