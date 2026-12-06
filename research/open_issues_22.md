# Open issues, Chapter 22

Status: updated 2026-12-05 (fix/E). Items 12, 16 and 36 below are superseded by the block at the end. Items are grouped by what was done with them in `docs/22_law_regulation_and_reporting.md`.

## Corrected against the ledger

1. **22A-33, 1.7 orders of magnitude.** The ledger says the Commission's example (370,000 H100-hours, 6.6 x 10^23 FLOP) is "about 1.7 orders of magnitude below 10^25". Recomputed: 10^25 / 6.59 x 10^23 = 15.2, that is 10^1.18. The chapter says "about 15 times below". The ledger row should be corrected (it may be the Commission's wording or a slip; the Guidelines text was not re-opened for this draft).
2. **Source label for 2201.** `format_citations --fix` derives the label "European Union (2024 & consolidated 2026-07-27), 2024" for source 2201 from the bibliography entry "European Union (2024, consolidated 2026-07-27)". Cosmetic; the integrators may shorten the entry's parenthesis.

## Left out of the chapter because the ledger marks them unverified

3. Field text of the Code of Practice Model Documentation Form (22A-26); the chapter states only that the Act sets no boundary and marks the comparability conclusion as the book's inference (E5, row 22A-27).
4. The Commission factpage describing the 10^25 threshold as "under review" (22A-40): not used.
5. The state of CEN-CENELEC standardisation under Article 40(2) (22A-35) and any code of conduct under Article 95 (22A-36): not stated in the chapter.
6. The Art 52(6) list of systemic-risk models and the count of notified models (22A-41): stated only as "none found".
7. Names of Code of Practice signatories (22A-25): the list was read through a summarising tool; no names or counts are printed.
8. Any statement on the WEEE revision and the Circular Economy Act (22C-41, E5): left out.
9. The datapoint reduction in the revised ESRS (22C-10, secondary sources only): left out.
10. Taxonomy Appendices A and B, and application dates of Delegated Regulation 2026/73 (22C-24, 22C-25): not stated.
11. Whether a digital product passport registry is operating (22C-35): not stated.
12. German EnEfG sections 11 and 12 were read on a third-party mirror (22B-36, E5); the chapter uses the PUE limits in Proposition 7 with "E5, third-party mirror, a reported 2026 amendment not opened" and leaves out the reused-energy shares. Needs the official text at gesetze-im-internet.de.
13. German implementation of NIS 2 and of the CSRD, and any German rule for colocation tenants: not in the ledger, so the Hansa register says "not verified here".
14. Uptime Institute figures, the JRC Code of Conduct participant list and the Commission's technical reports (22B unverified list): not used.
15. Whether Parliament or Council objected to or extended scrutiny of the rating act, and its Official Journal number (22B-21): the chapter says "adopted; no objection, extension or publication found" as of 2026-12-04.
16. Prop. 2026/27:20 and :21 are undecided before the Riksdag (NU5, CU6; motions to 9 December 2026): the chapter treats both as bills.
17. (Resolved in round 1) OJ dates: Directive 2026/470 26.2.2026, in force 18.3.2026; Regulation 2026/1744 24.7.2026, in force 27.7.2026; Delegated Regulation 2026/1563 21.9.2026.
18. Svenska kraftnät's report of 29 April 2026 was opened in round 1 (22D-64): no durations for data centres; the claim that data centres were 12 % of connection cases remains unverified and unused.
19. Whether any NIS 2 coordinated risk assessment covers AI accelerators (22D-09), whether Sweden has used the certification option of Article 24 (22D-11), and the Swedish CER law (22D-27): not stated.
20. Contents of the NIS 2 simplification proposal COM(2026) 13 (22D-63): only its status (committee stage) is used.
21. Effect of the Digital Omnibus on the CRA reporting provisions (22D-34): the chapter uses the original dates and says so.
22. CADA Annex II criteria (22D-46), the horizon difference between "five to seven years" and "2030" for capacity (22D-45), AI gigafactory call details and the 100,000-processor figure (22D-50 to 22D-52): not used in the chapter, which keeps to permitting and procurement.

## Gaps found while writing (facts the chapter needed and the ledger does not hold)

23. The definition of D in C = 6 x P x D (22A-32): not stated in the ledger, so the chapter gives no architecture-based example and no tokens-in-training arithmetic.
24. A chip-generation cadence and any measured permit or grid-connection time in a Member State: not in this chapter's ledger. T3 is stated as supported only for the reporting and rating clock and open for permitting; Part II and Chapter 17 hold the other side.
25. Whether an organisation that uses a model only internally "places it on the market" under Article 3(3): the ledger quotes the definition only. The Hansa register says the sources read do not settle it.
26. How SERT ratings treat GPU servers (22B-13): not stated.
27. Cost data on reporting burdens (Proposition 7): none found; the chapter confines the proposition to reach and says the burden is untested. A Commission impact assessment for Directive 2023/1791 or a study of reporting costs would close it.

## Decisions for the integrators

28. **Record identifier.** `DCDR-NR-22-01` (changed from DCDR-NR-2201, which repeated the number of source 2201) is this chapter's own illustrative format and is not in the identifier list of section 5 of the writing plan or in `docs/EXAMPLE_ORGANISATIONS.md`. If it is kept, add "DCDR-NR-NN-SS and DCDR-HM-NN-SS (data-centre disclosure record)" to the profile in the same change.
29. **Consistency with Chapter 25.** The record assumes 1,200 kW installed IT power and 1.8 MW rated energy input for the Nordvik candidate site (marked as assumptions). Chapter 25 sets site values and should either adopt them or overwrite the Appendix A example. The register states no distance or temperature for the heat network.
30. **Cross-references to be checked when neighbouring chapters are written:** Chapter 2 (definition of the token ledger), Chapter 19 (PUE, WUE, ERF and REF definitions with limits), Chapter 23 (DORA, NIS 2 controls, confidential computing), Chapter 24 (exit conditions), Chapter 25 (Nordvik site values, obligation register for Chapter 22).
31. **Figure.** `docs/images/diagram_22_obligation_map.png` is referenced and is made by the graphic designer from a `.mmd` source: instrument, addressee (provider, operator, manufacturer), layers L1 to L5.
32. **Shared working tree.** `python3 research/integrate_refs.py` and `bookengine run format_citations --fix` were run in the working tree shared with the Chapter 23 writer. `docs/29_references.md` therefore still holds the merged fragments (uncommitted) and must be restored with `git checkout -- docs/29_references.md` before the branch is merged; `format_citations --fix` also rewrote the citation labels in `docs/23_operating_securing_and_retiring.md`, which is the Chapter 23 writer's file (a `git checkout` of that file was refused and was not retried, so the Chapter 23 writer should confirm the label changes). A commit made during the session (72980fd) already contains both chapters.

## Added in revision round 1

33. Export-control law (Dual-Use Regulation) names accelerators by performance parameters; not read for this chapter, so Proposition 1 is scoped to the instruments read and leaves export control to *AI Export Control*.
34. Whether Prop. 2026/27:20's limit to built or rebuilt sites is a transposition shortfall, and the Commission's infringement record for Article 26(6): not checked.
35. The national or site breakdown of the 67 reuse sites (COM(2026) 500 Figure 4 is a chart; the Commission dashboard was not opened): would let T4 be tested.
36. German EnEfG official text and the reported 2026 amendment; the staged PUE limits stay E5 and unverified.
37. Reduced energy tax on data-hall electricity after 1 July 2023: the chapter no longer states it; re-check before print.
38. The dense FP8 peak of the H100 (1,979 teraFLOPS) is the book's halving of the page's sparse figure; a datasheet that prints the dense value would replace the assumption.
39. Ownership of the obligation registers: Chapter 25's brief says it holds an obligation register for Chapter 22; Chapter 22 keeps the two registers as the worked example and Chapter 25 should either reuse or drop its own. Likewise Chapter 19 and Chapter 22 both touch Article 26: Chapter 22 reads the duty, Chapter 19 the engineering; Chapter 23 keeps CRA controls, Chapter 22 the scope and Article 14, 69(3) facts.

## State after fix/E (2026-12-05)

40. **Prop. 2026/27:20 and :21 (items 16, 34).** Riksdag case pages read 2026-12-05 (sources 3402, 3403): both at committee stage (NU5 and civilutskottet), motion period to 9 December 2026, no committee proposal, no chamber decision; next NU5 step 2027-01-21. Re-check before print.
41. **EnEfG §§ 11 to 13 (items 12, 36).** Official federal text read through `fetch_eu_law national de get enefg` (source 3401, version of 2 May 2024). PUE 1.5 from 2027 and 1.3 from 2030 for existing sites, 1.2 and 10/15/20 % reused energy for new sites are now E2. The 300 kW reporting threshold the Commission report names is not in § 13; § 12(3) holds a 300 kW validation threshold for public bodies. A government amendment draft (cabinet 2026-06-24, first reading September 2026; reported PUE 1.6 and 1.4) was seen only in search summaries and is stated as unverified. Open: the current consolidated text.
42. **Verified against the instrument text this round:** EED Arts 12, 26(6), 26(7)(d), 26(8)(c), 33(3), 34(6), 36(1); AI Act Arts 2(1)(a), 3(3), 3(67), 51 to 55, 97, 101, 111(3), 113 and Annex XI; Delegated Regulation 2024/1364 Arts 1, 3 and its measurement points; CRA Arts 3, 13(8), 13(19), 14, 69, 71 and Annex III entries; NIS 2 Arts 2, 6, 21; Directive 2026/470 Arts 3 and 5; Accounting Directive Arts 19a, 40a; Regulation 2019/424 Annex II 2.1, 2.2 and Art 8; ESPR Art 79(1); WEEE Art 2(4); Recommendation 2024/2395 section 3.4; lag (2025:570) 3, 4, 7 §§; cybersäkerhetslag 1:1, 1:7, 2:5, 2:6, 2:8; ellagen 4:1, 4:2, 4:8, 4:8 a. Corrected: CRA 13(8) five-year minimum is qualified by expected use; AI Act 51(3) is "shall adopt ... when necessary".
43. **Verified in round 2 (2026-12-05):** Taxonomy Annex I 8.1 (2021 text; wording corrected: refrigerant GWP 675 and DNSH added, no obligation), ESRS E1-7 and E3-4 in Delegated Regulation 2026/1563 (the chapter had put Scope 2 under E1-7; it is E1-8, corrected), Implementing Regulation 2024/2690 5.1.2(d), miljöbalken 2:2, 2:3, 2:7, 9:6, miljöprövningsförordningen 21:8 to 11 and 21:16, plan- och bygglagen 4:2 and 9:3. **Not re-opened, and said so in the text:** Cloud and AI Development Act Arts 13 and 30, the Council progress report, COM(2026) 500, the rating act, ENISA page, Commission and Energy Agency pages.
44. **D4, I2.** The 2027 reporting year is a design case (status `design_case`); DCDR-NR-22-01 is kept as a chapter-local record type; the profile should list it (cross_fix_E_22.md).
45. **Sub-agent review rounds** (critic, fact-check, editor) were not run: this agent had no sub-agent tool. A self-review against the instrument texts replaced them; the lead should schedule the three reviewers.
46. **Length.** About 7,100 words of prose (tables, code and sources excluded) against the 7,000 ceiling after trimming repetition; a further 100 words could go from Propositions 3 and 7.

## Review round (critic, editor, fact-check), 2026-12-05

47. **Applied:** T3 and T4 verdicts set to open (the rules' clock and a conditional duty are not evidence); "total rated energy input" stated as undefined in the Directive and the 0.67 to 0.74 MW IT-load figures labelled an assumption; the Swedish bill's narrowing labelled the book's reading with the Directive's own feasibility clause quoted; recital 111 added; Proposition 7 summary says reach tested, burden untested, with the consultation as the route for cost evidence; Ellag repeal 2027-01-01 with successors 908 and 975; labels on the 2027 design case and the reuse prediction; Art 12(4) wording; miljöprövningsförordningen 21:11 and 21:16 qualifiers; ellagen 4:5 reasonable-time rule (two-year limit, not a measured time); counting basis of "five of ten"; CSRD wave 2 date from Directive 2025/794 (new source 3404); PUE 1.36 period as the book's reading; BF16 dense value as the book's halving; `wall` and `meter` renamed `facility_at_input` and `facility_at_meter`.
48. **Section F of the fact-check, marked unverified in the chapter:** AI Continent Action Plan 48 months, Svenska kraftnät wording, Energy Agency page, rating act status, AI Act Service Desk FAQ, NIS 2 procedure file, ecodesign review page, the "none found" negatives; EnEfG items rest on the official text read through `fetch_eu_law national de` (the fact-checker could not re-read it).
49. **Not done:** recital 112 not used; critic items 7 (compliance-cost source: none found), 9 (colocation inference kept in Proposition 1, labelled the book's reading), 12 (term definitions) only partly; critic item 6 and editor item 5 are cross-fixes (cross_fix_E_22.md 6, 7). Length: about 7,050 words of prose by a plain count with citations stripped, headings included; tables, YAML and Sources excluded.
