# Open issues for Chapter 16 (2026-12-04, after round 1 revision)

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
18. Artefact type CALC-16-01 is not a record type in `docs/EXAMPLE_ORGANISATIONS.md` ("Programmes and identifiers"); register it there or rename. SRD-NR-1601 uses `record:` and `status: illustrative`; Chapter 17's SRD-NR-1701 uses `id:` and `status: draft`; align across chapters.
19. Sources the chapter no longer cites (1634, 1672, 1675, 1686 and most of 1601 to 1699 that were never cited) are removed by `renumber_sources --apply`. The fact-checker's optional N2 (author of source 1692 as Elmeleegy) was not applied.
20. Prose is about 6,950 words (headings, captions, tables, code and citations excluded; the ceiling is 7,000). If the editor must cut, the candidates are the Proposition 7 case paragraph and the Proposition 5 legal paragraph (Chapter 22 owns the reporting duties).

## Consolidation round (2026-12-05)
- Shelf redundancy: the DGX VR user guide (841) names no scheme; the SuperPOD document (626) says four shelves, three required, N+N redundancy in the data centre. Chapter says both; 440 kW nameplate, 330 kW three needed, 227 kW MaxP.
- MaxLPS blog (3280, 24 Aug 2026) gives 136 to 101 kW provisioned (text says Vera Rubin, figure says GB300); not reconciled with the datasheet's 156 kW. Open.
- Annex VII of Directive 2023/1791 and Annexes I and II of 2024/1364 and Annex IV of 2024/573 are not served by fetch_eu_law; not re-read this round.
- Still open: items 1 to 17 above. Prose now 6,994 words by prose2.

## Round 2
- Annexes of Directive (EU) 2023/1791 and Delegated Regulation (EU) 2024/1364 still unverified; Annex IV 7(d) of 2024/573 not re-opened.
- Phase count and permitted draw of the 100 A whips; N+N vs N+1 not settled by a source.
- Hall time to power and hall life: no source; European data-hall transformer lead time absent.
- GB200 NVL72 year (2024 shipped per NVIDIA vs 2025 in Chapter 15) not independently sourced.
- Source 3280 awaits integration into docs/29_references.md.
