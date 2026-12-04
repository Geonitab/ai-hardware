# Open issues for Chapter 16 (2026-12-04)

## Verification still needed (the text states each as unverified or flags it)
1. Regulation (EU) 2024/573, Annex IV point 7(d): the text as retrieved from Cellar (`data/law/32024R0573.eng.xhtml`) reads "with a GWP of 750" for chillers above 12 kW from 1 January 2027. Compare with the printed Official Journal for "or more". The chapter says so.
2. Quotations and facts read through a summarising extract (WebFetch) and to be re-checked against the live page: OCP Foundation (source 1620); NVIDIA and Oracle release of 27 October 2026 (source 1699); several ledger rows of Part B and C marked [fetch summary].
3. Directive (EU) 2023/1791 Article 12(5): whether the Commission delivered its report due 15 May 2025, or proposed minimum performance standards, was not checked.
4. Swedish and German law on data-centre water, permits, emissions and the transposition of Directive (EU) 2015/2193 were not opened (`fetch_eu_law sfs` not run). The chapter says German statutes were not opened.
5. Dry-cooler approach temperature: no primary source (manufacturer datasheet or ASHRAE liquid-cooling guideline). Proposition 7's margin of 11 K at a 45 °C supply is therefore a bound before the approach.
6. ASHRAE A1 to A3 allowable ranges and the full W-class table (ashrae.org returned 403); only the rename (W17 to W+), H1 and the OCP restatement are used. No table of classes is printed.
7. Kyber rack power, MGX 1.2 as published by OCP, Helios rack power, any Rubin TDP: no primary figure. The chapter gives none as fact.
8. Meaning of Max-P, Max-Q and Max-LPS: the datasheet does not define them. The chapter calls them profiles.
9. Uptime 2025 and 2026 sample sizes differ by question; the 2026 series 7.5 to 7.8 kW is used as the trend.

## Evidence gaps the chapter states
10. No source measures the share of inference racks that are air-cooled, the delivery time of a complete hall, or in-service rack power.
11. Lead-time figures for Europe at item level (transformers, switchgear, UPS) are not in an opened primary source; Wood Mackenzie figures are for the United States, Linesight for the Americas and Europe (E5), JRC for grid-scale items (E2).
12. JUPITER: no PUE, no measured heat reuse; the slide names H100 GPUs, the press and EuroHPC GH200; the chapter follows the press.
13. LUMI heat share: 20 per cent was a 2020 projection; 26.7 GWh in 2023 is about 9.5 per cent of 2019 sales (different years). The realised share is not stated by CSC in the sources opened.
14. SMHI counts use dry-bulb temperature at one station each, no wet-bulb; Helsinki and Oslo series were not computed.
15. LUMI outlet temperature: about 40 °C (Robertsén, 2024) against +44 °C (CSC diagram). The chapter gives both.

## Bibliography housekeeping for the integrators
16. Duplicate numbers for one document in bibliography_16.md: 1601 = 1682 (Uptime 2025); 1602 = 1637 (Uptime 2026); 1614 = 1646 (NVIDIA 800 VDC blog); 1618 = 1629 = 1650 (Google, 29 April 2025); 1619 = 1621 (ASHRAE TC 9.9); 1613 = 1665 (NVIDIA OCP post). The chapter cites 1601, 1602, 1614, 1618, 1621 and 1613 only. `renumber_sources --apply` merges them.
17. Sources added from the ledger's X list, with the new numbers: X1 = 1688 (A100), X2 = 1689 (H100), X4 = 1690 (V100), X5 = 1691 (DGX A100), X11 = 1692, X14 = 1693, X16 = 1694, X15 = 1695, X18 = 1697, X19 = 1698, X20 = 1699. X17 (AFCOM via Data Center Knowledge) was not added, because the chapter does not cite it; 1696 is left free.
18. Entries of bibliography_16.md that the chapter does not cite (most of 1601 to 1687) are removed by `renumber_sources`. Entries with "(n.d.)" were rewritten without it so that `format_citations` derives the label "n.d."; several author names were shortened (AMD, NERC, Texas RE, EUDCA, QCT, Supermicro).
19. Chapter 17's fragment has sources with the same address as sources of this chapter (1783 = 1697, 1794 = 1685); the integrators merge them.
20. `bookengine run check_mermaid_diagrams --write-missing` rendered `docs/images/diagram_17_site_to_first_token.png` from the other writer's source as a side effect; the PNGs of diagrams 01 and 02 that it also rewrote were restored with `git checkout`.

## Length
21. Prose is about 6,900 words (headings, captions, tables, code and citations excluded), close to the ceiling of 7,000. If the editor must cut, the candidates are the Proposition 5 designs paragraph and the Proposition 7 case paragraph on LUMI and JUPITER.
