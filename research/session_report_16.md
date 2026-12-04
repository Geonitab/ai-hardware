# Session report: Chapters 16 and 17 and the Part V introduction (2026-12-04)

Branch `chapters/16-power-and-cooling`, pushed. No pull request, nothing pushed to `main` or the integration branch. `docs/29_references.md` was never committed with changes.

## What was written

| File | Prose words (by the count: strip Sources, code, tables, headings, images, citation links) | Propositions |
|---|---|---|
| `docs/16_power_and_cooling.md` | about 6,840 | 8 |
| `docs/17_establishing_a_data_centre.md` | about 6,690 to 6,890 (two counting methods) | 7 |
| `docs/part_v_infrastructure.md` | about 330 prose, plus the chapter list | n/a |

The engine's `analyze_chapter_lengths` counts everything including tables and code (about 10,800 and 11,100 words) and flags both chapters against the 3,600 to 5,500 default of the authoring guide; the writing plan's ceiling of 7,000 words of prose applies (section 1), so the flag is expected.

Diagrams: `docs/images/diagram_16_power_cooling.mmd/.png` (temperature budget from rack inlet to outdoor air) and `docs/images/diagram_17_site_to_first_token.mmd/.png` (stages, gates and stated durations). Both pass the readability check.

Artefacts (all YAML, parse, under 60 lines): CALC-16-01 (heat and flow), SRD-NR-1601 (hall readiness, Chapter 16), SRD-NR-1701 and SRD-HM-1701 (site readiness, Chapter 17), LTM-17-01 (lead-time model).

## Rounds

Research round (eight researchers, 8 ledgers, 2 chapters), then for each chapter: draft, critic round 1, fact-check round 1, arithmetic and artefact check, revision; critic round 2, fact-check round 2, revision; critic round 3, fact-check round 3 (with editor pass), revision; Chapter 16 also a round 4 critic and a targeted fact-check. Substantive objections over the rounds: Chapter 16 18, 10, 3, 2 (last two mechanical, fixed); Chapter 17 27, 12, 1 (fixed). Fact-check mismatches were corrected in each round; the last fact-check of each chapter reported no unresolved mismatch other than the items under "Unverified" below. The stop rule is met in substance for both chapters; one caveat: Chapter 16's final critic round (round 4) found two mechanical substantive items, both fixed afterwards without a further critic pass.

Checks run with the bibliography fragments merged in a working copy (`docs/29_references.md` restored): `bookengine test -q` 262 passed, 3 failed, all outside the owned files (two length tests on stub chapters, one LaTeX caption test); `format_citations --check` 0 problems; `check_doc_numbering` passed; `validate_diagram_readability` passed; YAML blocks parse. `audit_references` shows no malformed or missing anchors in the two chapters. `check_mermaid_diagrams` still reports `diagram_02_conclusions.png` as diverging; that is another owner's file.

## Findings the integrators and other chapters must know

1. **T3 wording.** The chapters test T3 against the plan's falsifier. The sources give an annual vendor cadence of system generations (stated intent; Chapter 17 Table 17.2), not replacement "in quarters", and buyers depreciate over about six years (CoreWeave 10-K) with two-year equipment leases. Chapters 1 and 26 may want to refine the wording of T3; Chapters 16 and 17 did not reword the thesis. Neither chapter found a measured chip replacement cycle or a measured hall delivery time; T3 is reported as open, supported against the vendor cadence at the grid connection and weak at the building.
2. **T4.** Chapter 16 reports rack outlet temperatures (about 40 to 44 degC at LUMI and JUPITER, 65 degC as a vendor maximum return) and leaves the test to Chapter 19.
3. **Swedish law changes on 2027-01-01.** Ellagen (1997:857) is repealed by Lag (2026:1282); Elmarknadslag (2026:1281) carries the connection rules (6 kap.) and Lag (2026:1283) om elektriska ledningar the concessions. Chapters 18 and 22 should cite the new laws from that date. EnEfG sections 11 and 12 were read from the official complete text; Bundestag passage of Drucksache 388/26 (relaxed PUE limits, renewable-cover date moved to 2030) was not verified.
4. **Svenska kraftnät pause.** Announced 2026-12-03: no new preliminary notices for withdrawals of 50 MW or more until 2027-06-30; queue on 2026-11-01 26,700 MW, of which 8,200 MW data centres. Statnett halt 2026-11-09 (Norway), Energinet batches (Denmark). Legal form of the Svk pause is open.
5. **Vera Rubin status.** Chapter 16 Table 16.1 (in production, first customer 2026-09-30, E3/E4 sources) and Chapter 17 Table 17.2 (announced or expected) differ; align at integration.
6. **Duplicate bibliography documents across chapters:** 1782 = 1612, 1783 = 1697, 1794 = 1685 (same address). Within each chapter one number per document. `renumber_sources` will remove uncited entries (about 24 in Chapter 17's fragment, none uncited in Chapter 16's).
7. **Source grades.** Chapter 16 extends the E1 to E5 definitions to source types they do not name (surveys E5, ASHRAE white papers E5, OCP specifications E3, preprints E4). This depends on Chapter 2's definition; recorded in `open_issues_16.md`. Chapter 17 grades operator, vendor and filing statements E4 (except filings used as law-like records, stated).
8. **Record types.** CALC-16-01 and LTM-17-01 are not registered in `docs/EXAMPLE_ORGANISATIONS.md`; register or rename. SRD-NR-1601 and SRD-NR-1701 use the same field conventions.
9. **New Nordvik/Hansa facts.** Nordvik's illustrative load stages (3 MW and 6 MW, 0.3 curtailable share) and a 227 kW rack envelope (vendor design maximum, marked assumption); Hansa: no colocation market or provider named. Propose adding the stages to the profile "In this book" section; nothing in the profile was contradicted.
10. LBNL 2024 report: the final peer-reviewed copy was used for the water figures; an earlier copy read in research carried an "embargoed" header.

## Unverified or open (full lists in `research/open_issues_16.md` and `research/open_issues_17.md`)

- No source gives Kyber kW or ship date, Helios rack power, any Rubin TDP, a dry-cooler approach temperature, the cost of a multi-generation hall envelope, a measured chip replacement cycle, a renter's time to capacity, or a hall delivery time.
- Item-level European transformer and switchgear lead times (Wood Mackenzie figures are US, JRC figures are grid scale).
- Danish bill text (L 23) and Energinet's own 30 November notice; Swedish duration of a detaljplan; connection status of Nebius Lappeenranta and Stargate Norway; Statnett document in-force date; the Swedish transposition of Directive 2023/1791 Article 26(6); Commission's EED Article 12(5) report; German EnEfG bill passage.
- Read only through fetch summaries or blocked pages (re-check before print): Oracle release of 2026-10-27, Supermicro datasheet, OCP Foundation page, JRC144103, Nebius letter on sec.gov.
- Dominion/RPI 14.7 Hz oscillation preprint was read but no verified address is held, so it is not cited.

## Glossary words (fragments `research/glossary_16.md`, `research/glossary_17.md`)

Chapter 16: rack density, modal rack density, TDP and TBP, direct liquid cooling, cold plate, coolant distribution unit, approach temperature, facility water class, rack inlet, coolant rise, liquid-to-air unit, immersion cooling, power shelf, busbar, sidecar power rack, higher-voltage DC distribution, ride-through, power smoothing, design ambient, reserved route, rack class. Chapter 17: time to service, system generation, grid connection tier, connection queue, preliminary notice (förhandsbesked), maturity test, flexible (conditional) connection, detaljplan, bygglov, nätkoncession, pre-let, late binding, site-readiness record (SRD).

## Files

`docs/16_power_and_cooling.md`, `docs/17_establishing_a_data_centre.md`, `docs/part_v_infrastructure.md`, the two diagrams, `research/claims_16.md`, `claims_17.md`, `bibliography_16.md`, `bibliography_17.md`, `glossary_16.md`, `glossary_17.md`, `tools_16.md`, `tools_17.md`, `open_issues_16.md`, `open_issues_17.md`, `session_report_16.md`; per-part research ledgers in `research/_part/` (can be deleted by the integrators once merged).
