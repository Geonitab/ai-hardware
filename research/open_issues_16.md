# Open issues for Chapter 16 (2026-12-04, after round 2 revision)

## Resolved in round 1 (kept for the audit trail)
- Regulation (EU) 2024/573 Annex IV point 7(d): the Official Journal text reads "with a GWP of 750" (verified in Cellar by the fact-checker); the chapter says so and reads 750 as the threshold.
- OCP Foundation page (source 1620) re-read raw by the fact-checker; the caveat was removed. Oracle release (source 1699) is still read through a summarising extract (HTTP 403 to curl); the chapter keeps the caveat.
- Texas RE 3,000 MW against 3,800 MW: resolved by PJM (source 1696, first wave 2,970 MW, second 1,099 MW).
- JUPITER H100 against GH200: the two agree; the sentence was cut for length.
- Duplicate numbers merged: 1682 into 1601, 1637 into 1602, 1665 into 1613, 1646 into 1614, 1629 and 1650 into 1618, 1621 into 1619, 1642 into 1605. The numbers 1637, 1682 and 1696 now hold the two AMD blog posts and the PJM note (ledger rows C16-E-01 to E-03). Source 1618 is corrected to Iyengar and Huffman.
- Chapter 17's fragment still holds three duplicates of this chapter's sources (1782 = 1612, 1783 = 1697, 1794 = 1685); the Chapter 17 owner merges them.

## Evidence gaps the chapter states (nothing invented to fill them)
1. Cost of the rack-class envelope (EUR per kW, stranded capital in oversized feeds, pipes and floors, cost of a per-generation build): not found in any source opened. The chapter says so in "What this means".
2. Warm-climate comparator for Proposition 7: no hour count was computed for a warm or temperate European station (Frankfurt, Milan, Madrid or similar), nor for Helsinki or Oslo. The chapter does not say whether climate or rack inlet class matters more.
3. Dry-cooler approach temperature: no primary source (manufacturer datasheet or ASHRAE guideline). The 8 K margin at a 45 °C rack inlet (45 - 3 - 34.0) is a bound before that approach, and uses a CDU approach of 3 K from Project Deschutes (E4).
4. PUE boundaries differ across Hamina, Kajaani, Green Mountain and the Uptime figures; none is audited. Hamina uses seawater cooling.
5. Item-level European lead times for data-hall transformers, switchgear and UPS (Wood Mackenzie is United States, Linesight Americas and Europe without a transformer figure, JRC grid scale).
6. Air share of heat for the Vera Rubin NVL72 (its shelves have air-cooled power supplies; NVIDIA states 100 per cent liquid cooling for the compute trays); the guide gives case values only.
7. A general heat-network supply temperature: only LUMI's 80 °C heat-pump outlet was opened. The step from LUMI's rack outlet (40 to 44 °C) to the 58 °C heat-pump inlet is unexplained in the source.
8. Whether any customer runs the Vera Rubin NVL72 at MaxP, and any delivery count; meaning of MaxP, MaxQ and MaxLPS.
9. Whether any incident has been attributed to AI-training power swings on a grid: none found. NERC, PJM and Texas RE describe loss of data-centre load after faults (ride-through), not shown to be AI load. The PJM account is preliminary.
10. No decided European instrument on ride-through or load-step data; ENTSO-E's text is a position (the chapter labels the consequence *speculation*).
11. No source measures the share of inference racks that are air-cooled, the delivery time of a complete hall, or in-service rack power.
12. LUMI heat share: 20 per cent was a 2020 projection; the realised share is not stated by CSC in the sources opened (the sentence was cut from the chapter).
13. SMHI counts use dry-bulb temperature at one station each, no wet-bulb.
14. ASHRAE A1 to A3 ranges and the full W-class table (ashrae.org returned 403); Kyber rack power, MGX 1.2 as published by OCP, Helios rack power, any Rubin TDP: no primary figure.
15. Directive (EU) 2023/1791 Article 12(5) report (due 15 May 2025): not checked. Swedish and German law on data-centre water, permits and emissions: not opened.
16. A 2025 edition of Uptime's cooling survey exists (not opened); the chapter dates the 2024 survey.
17. Grades: under Chapter 2's definition E2 is kept for law and peer-reviewed or standard texts. Uptime, EUDCA, ASHRAE TC 9.9 white paper, JRC, LBNL and Texas RE are graded E5, OCP and Mt. Diablo specifications E3, the Choukse preprint and PJM note E4. If Chapter 2's owner widens E2, these grades change.

## For the integrators and shared files
18. The worked-example block no longer carries a `record: CALC-16-01` key (renamed `worked_example:`, since CALC is not a record type in `docs/EXAMPLE_ORGANISATIONS.md`); register a calculation record type there if later chapters need one. SRD-NR-1601 uses `record:` and `status: illustrative`; Chapter 17's SRD-NR-1701 uses `id:` and `status: draft`; align across chapters.
19. The 14 uncited entries (1634, 1636, 1648, 1651, 1652, 1656, 1663, 1672, 1673, 1675, 1678, 1684, 1685, 1686) and six entries cut in round 2 (1627, 1628, 1633, 1657, 1664, 1680) were removed from `bibliography_16.md`; their ledger rows remain. New entries 1621, 1629 and 1646 reuse numbers freed by the round 1 mergers. The fact-checker's optional N2 (author of source 1692 as Elmeleegy) was not applied.
20. Prose is about 6,840 words after round 4 (a count excluding headings, tables, code, image lines, citation links and Sources; the earlier figure was by another method) (headings, captions, tables, code, citations and Sources excluded; the ceiling is 6,900 by the editor's instruction).

## Round 2 additions
21. Chapter 2 is a stub. How to read the figures extends the book's E1 to E5 (WRITING_PLAN 0.1) to source types the definitions do not name: consortium specifications E3; event and practice reports by operators, grid operators and reliability bodies (PJM, NERC incident review and Level 3 alert) E4; surveys, committee white papers (ASHRAE, NERC), laboratory technical reports (PNNL) and modelled estimates (LBNL) E5; NIST reference data E2; manufacturer data sheet (Dow) E3; the book's own counts (SMHI) E5. Chapter 2's owner is to confirm or replace this mapping.
22. T3 needs two quantities that no source opened gives: the service life or replacement interval of installed chips, and the delivery time of a complete hall. The chapter does not run the test and hands delivery time to Chapter 17.
23. T4 is open in this chapter: rack outlet temperatures are given (40 to 44 degC at LUMI and JUPITER, E4; 55 degC NVIDIA blog is a chip-exit figure, not a rack outlet, E4; 65 degC QCT maximum, E3), the falsifiers (reuse at scale outside heat networks; reuse changing the hall's own electricity demand) are not tested, and heat-pump and heat-network detail was cut to a pointer. Chapter 19 owns the test.
24. A Dominion Energy and RPI preprint on 14.7 Hz oscillations from a data centre was read in fact-check round 2 but no verified URL is held; it is not cited. PNNL-39191 is cited through the NASPI documents page linked from the US Department of Energy article; the NASPI page rejected an automated request in round 3, so the PDF text was read from the fact-checker's copy. Re-verify the address before print.
25. LBNL (source 1635) is now cited from the peer-reviewed final version (escholarship, 20 December 2024; ledger C16-E-07); 0.36, 0.45 to 0.48, 66 billion litres and 4.52 L/kWh are confirmed. The break-even in Proposition 5 is one figure on two boundaries, not a range: 0.36 ÷ 4.52 is about 8 per cent of the data centres' total electricity (both per kWh of that electricity), and the book's 0.52 L/kWh (66 billion litres over about 126 TWh of IT energy) gives about 12 per cent of IT energy (PUE 1.4, 8 × 1.4 is about 11 to 12). Chapter 19 owns WUE and should settle the boundary.
26. Citation labels for sources 1664 (removed), 1669, 1670 ("European Union") and 1643 ("NIST") pass `format_citations --check`; the bibliography names the authors in full.
27. Cost of the class D reservation per kW and any stranded-capital figure remain not found; the practical guide (step 2) makes pricing a condition of approving class D.
28. No grid disturbance attributed to synchronous AI-training swings was found in NERC (white paper, incident review, Level 3 alert), PNNL, WECC, PJM, Texas RE or Dominion/RPI material opened; the NERC Q2 2026 Large Loads Action Plan update, ERCOT's own presentation of its October 2024 event and NERC's 2026 State of Reliability were not opened.

29. Round 3: T3 is stated as open (not 'supported in direction'); the series wording that chips are replaced in quarters is narrowed by the annual vendor cadence of Table 16.1. The grade dependency on Chapter 2 (items 17 and 21, ASHRAE E5, OCP E3) is kept for its owner.