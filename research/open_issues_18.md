# Open issues, Chapter 18 (energy supply), after round 3

As of 2026-12-04. Written with the revised `docs/18_energy_supply.md`. Prose count: about 6,670 words by the strict rule (everything outside tables, code blocks, figure and table captions, the ledger-ID lists of the seven propositions, citations and `## Sources`); 6,880 on a raw whitespace count of everything outside tables, code and Sources.

## 1. Ledger rows not used (51 of 176)

C18-A08, A13, A15, A19, A20, A21, A25, A28, A30, A33; B10, B12 to B15, B21, B22, B30, B34, B45 to B49, B51; C15, C19, C22, C25, C31, C33, C34, C38 to C41; D07, D13, D14, D15, D23, D24, D26, D32, D33, D34, D36, D38, D39, D40, D42.

Reasons: superseded or duplicated (A08, A15, A20, A21, A28, D39, D40, D07); dropped for length or overlap with Chapters 17, 19 and 22 (A19, A30, A33, B10, B21, B22, B30, B34, B45 to B49, B51, C15, C25, C31, D33, D34, D42); price and area-price comparisons dropped because they invite an inference the evidence does not carry (B12 to B15); sources to be re-opened before use (D13, D14, D15, D26, D32, D36, D38); no numbered source (C19, C33, C34, C38 to C41, D23, D24, A25, A13). Rows added in round 3: C18-B57 to B60.

## 2. Corrections applied in round 3

Crusoe's 4.5 GW is a joint venture with Engine No. 1, not placed at Abilene (C18-C37); EnEfG cabinet date 24 June 2026 without the unsupported "10 July" (the Bundesrat statement of 10 July 2026 is the likely origin); the bill's first reading on 24 September 2026 and the hearing on 5 October 2026 added (B59, B60; sources 1895 and 1891), no final vote found by 4 December 2026, and the Bundestag documentation system could not be read (JavaScript page); the Protocol's "to-be-determined date" moved to the September direction of travel (B42); the recital hit for "data centre" in Directive 2023/2413 and the Annex VII cooling exclusion stated (B31); Duane Arnold and restarts "to 2027 and 2029" in the Answer and Summary; Palisades labelled by the rule with the named decision (cessation certifications rescinded 25 August 2025) and the remaining step; Hermes 2 downgraded to *speculation* (permits are for test-reactor facilities); Data4 unlabelled; label dates added to Crane, Palisades and Duane Arnold; Regulation (EU) 2016/1388 (1883) and Directive (EU) 2023/1791 (1890) added with verified articles; bibliography fixes for 1893, 1846, 1849, 1856, 1880 (note on the unreachable official page), 1806 (background-notes URL), 1853.

## 3. Statements still resting on secondary or unopened primary texts (flagged in the text)

1. CRU decision CRU2025236 (two law-firm summaries; the tier wording of DLA Piper and Matheson is given for the 1 to 10 MVA tier). The decision PDF was not found on the CRU page.
2. FERC order of 16 July 2026 (Willkie memorandum of 30 July 2026).
3. EnEfG bill 21/8027: stage after the hearing of 5 October 2026 not found; the 1 January 2027 duty is stated as two scenarios. Official statute page unreachable (1880); text read at lxgesetze.de.
4. EirGrid's 32% by 2030 (worded as of demand and of growth on the same page).
5. SFS 2025:587: only sections 1 and 2 as issued were read; `fetch_eu_law sfs get 2026:1079` returned an error, so the statement is limited to the statute as issued.
6. Ember labels ("lifecycle", "provisional"; methodology PDF) and load factors (secondary compilation, E5).
7. The "no hourly or additionality rule" statement is limited to Directives 2018/2001 and 2023/2413 and Delegated Regulations 2023/1184 and 2024/1364 as read; the Taxonomy delegated act was not opened. `fetch_eu_law latest 32018L2001` confirmed 2024-07-16 as the latest consolidation Cellar lists.

## 4. Conflicts between ledger rows

| Item | Values | Treatment |
|---|---|---|
| EU data-centre use 2024 | 68 TWh against about 70 TWh (November 2025) against Ember's 96 TWh for a wider region | 68 TWh, 70 TWh noted; 96 TWh not used |
| Swedish queue | 5,500 (Nov 2025); 6,984 (secondary); 7,000 (trade press); 8,200 MW (1 Nov 2026, primary) | Svenska kraftnät figures only |
| Swedish present use | 2.5 TWh (table) against 3 TWh (text) | 2.5 TWh, text value noted in Table 18.1 |
| Irish decision date | 12 December 2025 (confirmed) against 16 December (EirGrid) | 12 December |
| EirGrid share | 32% of demand by 2030 against 32% of growth (same page); 30% by 2032 (fault-ride-through paper, not used); 24% in 2024 | Stated as unsettled |
| EnEfG cabinet date | 24 June 2026 confirmed by two sources; "10 July" unsupported | 24 June |
| Crane | 835 MW against 837 MW; 2027 against 2028 (2024) against a reported PJM 2031 | 835 MW, 2027, 2028, PJM stated |
| Ledger C and D | C18-C41 (X10) and C18-D28 (1867) are the same page | 1867 |
| German applications | 211 GW is storage alone (Q3 2025); 156 GW is all types (first cycle) | Both stated with dates |

## 5. Ledger-ID mismatch with the round 2 fact-check

The fact-check cites rows by a numbering that differs from the ledgers for B30 to B43. The ledger `claims_18_b.md` is authoritative, and the chapter's tokens use it. Mapping of the fact-check's identifiers to the ledger: B30 to B33 (Recommendation recitals) = B36 to B38; B34 (Delegated Regulation 2024/1364) = B39; B35 (Delegated Regulation 2023/1184) = B32, B33, B35; B36 (Ember intensity) = B44; B37 (GHG Protocol) = B40, B41; B38 (Riepin and Brown) = B54; B39 (Princeton) = B53; B40 (Edinburgh) = B52; B41 (MIT) = B55; B42 (Google) = B50; B43 (Microsoft) = B51. The proposition lists in the chapter were rebuilt from the tokens actually cited.

## 6. Bibliography

1. Overflow numbers in use: 1880, 1881, 1882, 1884 to 1889, 1892, 1893, 1894, 1896 to 1899 (as in round 2), plus the new entries 1883 (Regulation 2016/1388), 1890 (Directive 2023/1791), 1891 (Bundestag hib 774/2026), 1895 (Bundestag first reading, 24 September 2026). All 20 numbers in 1880 to 1899 are cited; no free slot remains.
2. Duplicates deleted in round 2 (1811, 1874). Remaining cross-chapter duplicates with Chapter 19's fragments: 1915 = 1831, 1916 = 1801, 1918 = 1803, 1976 = 1880 (and one inside Chapter 19).
3. Numbered but uncited in the final text: 1807, 1813, 1816, 1818, 1824, 1825, 1834, 1835, 1850, 1863, 1870, 1875, 1877, 1879.
4. 1895 has a descriptive title (the page's own title was not captured). 1880 keeps the official address with a note that the text was read at lxgesetze.de.

## 7. Gaps (stated in the chapter)

No IEA report page; no measured AI share of European data-centre electricity; no verified waiting time for a European grid connection; no European equipment lead time; no independent measurement of the shiftable share of AI load or of hourly data-centre response in Europe; no regional-grid queue figures; no Energinet primary and no Norwegian national peak; no order-to-power times for the Southaven and Abilene gas plants; the Duke report, the Joule, Nature Climate Change and Energy Strategy Reviews articles and Google's methodology document; the status after 4 December 2026 of the bill, the Swedish proposals, the FERC filing, the Crane and Palisades approvals and the Talen reconfiguration.

## 8. Objections not followed in full (with reason)

1. **Critic 1 (drop "locally" altogether).** Kept only where an area figure is cited (Dublin, SE3, Rhein-Main); the rationing rules are stated as national.
2. **Critic 2 (answer the "where" half).** Answered as "no source documents a facility moved, refused or delayed because of rationing"; the question is not otherwise narrowed further.
3. **Critic 18 (annual matching "at its best").** Stated through the Protocol's second theory of change and attributed to companies and industry groups in the consultation; no further source for annual matching was read.
4. **Critic 24 (open the Ember methodology).** Not opened; "lifecycle" follows ledger row B44 and B47, which quote the methodology.
5. **Critic 26 and the profile.** The 20 MW hall, the 2 MW share, the 0.70 case and the 5 J are assumptions marked in the chapter; `docs/EXAMPLE_ORGANISATIONS.md` is unchanged. Role titles are those of the profiles.
6. **Serial commas.** Applied to the lists a sweep found; the H1 title is fixed by the brief and left as is.
7. **Critic 28 (name the Idaho project).** Named as the Carbon Free Power Project of UAMPS and NuScale.

## 9. For the integrators and other chapter owners

1. The chapter's `###` headings for the usage modes and Nordvik and Hansa follow the authoring guide; Chapter 19 does the same.
2. Chapter 17 treats the Swedish connection sequence; this chapter keeps one sentence. Chapter 19 defines the reporting scheme; Chapter 22 the reporting duty and the accounting.
3. Chapter 25 must fix Nordvik's electricity area; identifiers SRD-HM-1801 and SRD-NR-1801. Chapter 15's measured joules per token should replace the assumed 5 J (range 2 to 10 J).
4. Chapters 1 and 26: T0 is tested only at its present step and T3 only for durations; both verdicts are "open".
5. I did not commit or push.

## 10. Round 4 changes (closing pass)

"Rationing" is defined once in the scope box as allocation rules; proposition 2, the Answer in brief, the Summary and the counter-position answer use it and do not claim that any facility was refused; the German first cycle (23.4 GW offered against 156 GW applied for, types not split) is stated. The growth and connection claims carry their region (a United States model; Swedish requests as requests). Labels applied uniformly (Data4 and EnEfG *expected*; xAI unlabelled as not a supply date; Berkeley 2030 figures and NERC's risk statement labelled); the unsourced industry-requests clause is deleted; Palisades is *expected* on named NRC final documentation of 24 July 2025 (the August 2025 rescission is a licensee notification) with the licensing-basis approval still to come; titles of 1881 and 1895 follow the pages; "not hourly" removed (neither law-firm note says it); the Crusoe pairing is attributed to the campus operator; Method 2 is described as a proposal with wording open; the Swedish SE3 share is given on both bases; the figure paragraph follows the top-to-bottom diagram; the carbon basis is "lifecycle" for Ember throughout. C18-B58 is mapped to proposition 1. Strict prose count: about 6,720 words.

## 11. Round 5 changes

Palisades is *expected* on NRC final documentation of 24 July 2025 and the steps the NRC page names (Restart Panel review, inspections, further licensing actions); no approval claim. "Provisional" removed for Ember. "Rationed area" and "if rationing binds" reworded to allocation rules. NERC's risk statement is attributed, not labelled. 15% of 2,980 MW given as about 450 MW.
