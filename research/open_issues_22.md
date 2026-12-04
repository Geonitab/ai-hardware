# Open issues, Chapter 22

Status of the draft: 2026-12-04. Items are grouped by what was done with them in `docs/22_law_regulation_and_reporting.md`.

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
15. Whether Parliament or Council objected to the rating act, and its Official Journal number (22B-21): the chapter says "adopted, in scrutiny, not in force" as of 2026-12-04.
16. Whether the Riksdag has decided Prop. 2026/27:20 or Prop. 2026/27:21 (22B-34, 22C-07): the chapter treats both as proposals.
17. OJ publication dates of Directive 2026/470 and of Delegated Regulation 2026/1563 (22C-01, 22C-09): the chapter uses the entry-into-force statements that were read, not the publication dates.
18. Svenska kraftnät's April 2026 report (22D-61) and the claim that data centres were 12 % of connection cases: not opened, not used.
19. Whether any NIS 2 coordinated risk assessment covers AI accelerators (22D-09), whether Sweden has used the certification option of Article 24 (22D-11), and the Swedish CER law (22D-27): not stated.
20. Contents of the NIS 2 simplification proposal COM(2026) 13 (22D-63): only its status (committee stage) is used.
21. Effect of the Digital Omnibus on the CRA reporting provisions (22D-34): the chapter uses the original dates and says so.
22. CADA Annex II criteria (22D-46), the horizon difference between "five to seven years" and "2030" for capacity (22D-45), AI gigafactory call details and the 100,000-processor figure (22D-50 to 22D-52): not used in the chapter, which keeps to permitting and procurement.

## Gaps found while writing (facts the chapter needed and the ledger does not hold)

23. The definition of D in C = 6 x P x D (22A-32): not stated in the ledger, so the chapter gives no architecture-based example and no tokens-in-training arithmetic.
24. A chip-generation cadence and any measured permit or grid-connection time in a Member State: not in this chapter's ledger. The T3 verdict in the Summary says so; Part II and Chapter 17 hold the other side.
25. Whether an organisation that uses a model only internally "places it on the market" under Article 3(3): the ledger quotes the definition only. The Hansa register says the sources read do not settle it.
26. How SERT ratings treat GPU servers (22B-13): not stated.
27. Cost data on reporting burdens (Proposition 7): none in the ledger, so the chapter says the asymmetry is not measured.

## Decisions for the integrators

28. **Record identifier.** `DCDR-NR-2201` is this chapter's own illustrative format and is not in the identifier list of section 5 of the writing plan or in `docs/EXAMPLE_ORGANISATIONS.md`. If it is kept, add "DCDR-NR-NNSS and DCDR-HM-NNSS (data-centre disclosure record)" to the profile in the same change.
29. **Consistency with Chapter 25.** The record assumes 1,200 kW installed IT power and 1.8 MW rated energy input for the Nordvik candidate site (marked as assumptions). Chapter 25 sets site values and should either adopt them or overwrite the Appendix A example. The register states no distance or temperature for the heat network.
30. **Cross-references to be checked when neighbouring chapters are written:** Chapter 2 (definition of the token ledger), Chapter 19 (PUE, WUE, ERF and REF definitions with limits), Chapter 23 (DORA, NIS 2 controls, confidential computing), Chapter 24 (exit conditions), Chapter 25 (Nordvik site values, obligation register for Chapter 22).
31. **Figure.** `docs/images/diagram_22_obligation_map.png` is referenced and is made by the graphic designer from a `.mmd` source: instrument, addressee (provider, operator, manufacturer), layers L1 to L5.
32. **Shared working tree.** `python3 research/integrate_refs.py` and `bookengine run format_citations --fix` were run in the working tree shared with the Chapter 23 writer. `docs/29_references.md` therefore still holds the merged fragments (uncommitted) and must be restored with `git checkout -- docs/29_references.md` before the branch is merged; `format_citations --fix` also rewrote the citation labels in `docs/23_operating_securing_and_retiring.md`, which is the Chapter 23 writer's file (a `git checkout` of that file was refused and was not retried, so the Chapter 23 writer should confirm the label changes). A commit made during the session (72980fd) already contains both chapters.
