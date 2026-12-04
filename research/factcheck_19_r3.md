# Fact-check, Chapter 19 (docs/19_heat_reuse_and_efficiency.md), round 3

Date of check: 2026-12-04. Chapter state: HEAD 34e7ae9 (chapter text last changed in eadc72a; compared with c15b038, the state checked in round 2). Method: sources re-opened in this session (Sitra, SDCC, Smart Cities Marketplace, Datacenter-Forum, CSC, Google blog, Skatteverket, Verohallinto, Ei R2025:05, Covenant of Mayors PDF, Stockholm Exergi, Patterson et al. PDF, DG Energy technical report PDF, Energiforetagen PDF, Altinget, Helen, Council document of C(2026) 3472). The worked example was recomputed. Throwaway copy in the scratchpad (fragments merged with research/integrate_refs.py); docs/29_references.md in the repository untouched; chapter not edited.

Result: 2 MISMATCH (one in running text, one in a Sources item), 3 minor points or open items, 1 source not re-opened.

## Step 1: round 2 mismatches

| Round 2 item | State |
|---|---|
| Sitra "undated" (Proposition 4, table, "Reading the table", entry 1932, label) | Fixed. Page: "Published October 18, 2019", archive banner; chapter says "published 18 October 2019 (archived)", label "Sitra, 2019", entry 2019 with note. No "undated" remains for Sitra. |
| ERF "0.20 to 0.26" | Fixed in both places: "size-class averages of 0.10 to 0.26 (0.20 to 0.26 above 1 MW)". Figure 14 values 0.100, 0.147, 0.255, 0.203, 0.228 confirmed. |
| ITUE row "2011" | Fixed ("measured in January 2011"). |
| Kauniainen | Fixed (deleted). |
| Kajaani "Borealis and CSC (2026)" | Fixed ("Borealis (reported 2025) and CSC (2026)"). |
| March draft "20 per cent" | Fixed by removal of the clause; the 50 per cent statement is now labelled speculation and cites 1979. |
| Label of 1985 | Fixed ("Bang & Bjerre Milling Eriksen, 2024"; format_citations passes). |
| Rjukan / Val d'Europe "without a pump" | Fixed ("Rjukan is a direct-use counterexample (aquaculture); the Val d'Europe page names no heat pump"). |
| 1927 title | Fixed in entry and Sources item 24. |
| 1921 title order and integrator note | Fixed (entry and item 18); no "integrator" or "to be confirmed" text remains in the fragments. |
| 1985 full title and note | Entry fixed; Sources item 62 NOT fixed (see M2). |
| 1988, 1922 titles | Fixed. |
| Doubled "(n.d.), n.d." labels | Fixed. |

## Step 2: sentences added or changed in round 3

| Sentence or cell | Source | Result |
|---|---|---|
| Mäntsälä row: 15 MW, 20 GWh, 54 %, heat price cut 11 %, page published 18 October 2019 | 1932 | MATCH. "In 2018, 20 GWh or 54% of Mäntsälä's heat needs were covered"; "reduce their district heating prices by 11%"; "15 MW data centre". "Other sources give 75 MW (not verified)" is honestly flagged and remains unverified. |
| "size-class averages of 0.10 to 0.26 (0.20 to 0.26 above 1 MW)"; 23.5 %; 0.02 | 1953 | MATCH (Figure 14, p. 42; 23.5 % and ERF 0.235 in the text; 1.9 % overall). The report's own caveat "data points are similarly limited" is reflected ("few data points"). |
| ITUE/TUE "Proposed for one supercomputer, measured in January 2011" | 1910 | MATCH. "For January 2011, the average aggregate output power ... are 5,259.56 kW and 4,209.90 kW"; ITUE for January 2011 computed. Only power was monitored; the converter efficiencies come from vendor ratings, which the chapter states two sentences later ("vendor-estimated"). The quotation on PUE as "an infrastructure measure" is exact. |
| Tallaght row and "given away" | 1931 | MATCH. "provides this recycled heat at no cost"; "over 1,500 tonnes per year" (first phase, "carbon emissions reduction"); 133 apartments "will connect in early 2025"; no opening date on the page. |
| Hamina row and "given away" | 1933 | MATCH. "offered at no cost ... except for a nominal annual fee of EUR 1 + VAT"; "Starting next year" (page of 20 May 2024) supports "scheduled for 2025". The 80 per cent is "according to Haminan Energia", not Google's own figure (attribution only; chapter says "expected"). |
| Kajaani: "agreements with Borealis (reported 2025) and CSC (2026)" | 1982, 1983 | MATCH. Borealis page "updated: 25-08-2025", no signing date; "expected to be up and running by May 1, 2026" (chapter says start not verified). CSC page 23.04.2026. "Reported" is a fair word for a page with only an update date. |
| Val d'Europe row: 7.8 MW at 48 to 55 degrees C, 90 % of future demand, names no heat pump | 1988 | MATCH for figures and "no heat pump". |
| Val d'Europe limitation: "network status not stated (it says both 'will be constructed' and 'operating')" | 1988 | **MISMATCH (M1).** "A new local district heating network with 4 km distribution pipelines will be constructed" is on the page, but "operating" belongs to "The data centre is operating all year round". The page also lists "Installed heating capacity: 7.8 MW", "Production: approximately 20,000 MWh annually" and "Project begun in 2013". Replace with: "network status unclear: the page says a network 'will be constructed' and lists 'Installed heating capacity: 7.8 MW'". The status cell "Planned" is a reading of that, not a statement of the page. |
| Swedish tax: abolished the energy tax reduction for data halls, including refund of tax on electricity used to supply heat or cooling to a data hall, from 1 July 2023 | 1965 | MATCH. "inte möjlighet att få återbetalning av energiskatt på el i samband med leveranser av värme eller kyla till en datorhall"; "Från den 1 juli 2023"; page dated 2022-12-16. |
| Finland: data-hall electricity to general class from 1 July 2026; pumps and boilers feeding district heating stay in the low class | 1975 | MATCH ("Datakeskuksissa käytetty sähkö siirrettiin I-veroluokkaan 1.7.2026"; heat pumps and electric boilers feeding a network, and heat pumps of 0.5 MW or more, qualify for class II). |
| Ei: regulated access "is not used" (own translation), no reason to change the law | 1969 | MATCH (section 6.3.4: "det reglerade tillträdet inte används"; heading "Ei ser inget behov av att ändra i fjärrvärmelagen"). |
| "mainly industrial heat"; about 4.5 TWh in 2023; barriers low temperature and weak supplier interest; data centres "may become" future sources | 1969 | MATCH in substance. "cirka 4,5 TWh" in 2023, "De huvudsakliga spillvärmeleverantörerna är tillverkande företag", "för låg temperatur ... och det ljumma intresset hos potentiella spillvärmeleverantörer". The data-centre sentence ("Viktiga framtida källor ... kan bli datorhallar") is in the Energimyndigheten-derived passage, and "may become" in quotation marks is the chapter's own English for "kan bli" (unlabelled translation; the chapter's note on own translations covers it). The inference that the finding "does not show whether the law constrains data-centre heat" is the chapter's own and fair. |
| Industry statistics 4,748 GWh, 8.0 %; 49.7 TWh delivered in 2024 | 1955 | MATCH (slide values 4 748 and 8,0 %; table 2024: 49,7). |
| Stockholm payment: about EUR 190,000 a year per MW delivered; Exergi finances the connection; page gives about SEK 2 million, outdoor-temperature dependent, "contact us" | 1921, 1920 | MATCH. PDF: "cirka 190 000 EUR per år per MW levererad värme", "baserat på en prognos av de kostnader som skulle ha uppkommit om den värmen hade producerats på annat sätt". Exergi page: "pays for delivered heat capacity ... approximately two million SEK annually for heat deliveries of 1MW". Neither source gives hours: the 8,000 h is the chapter's assumption and is so labelled ("assumed"). The PDF also says the heat pumps are financed by Exergi and repaid monthly by the data centre over 15 years; the chapter's "the data centre pays for the heat pump" agrees in effect. |
| Heat price EUR 24 (8,000 h) and EUR 29 (6,541 equivalent hours, 134.6 GWh over 20.57 MW) | derived | MATCH. 190,000 / 8,000 = 23.75; 134.55 GWh / 20.571 MW = 6,540.7 h; 190,000 / 6,540.7 = 29.05. Capacity payment on 20.57 MW = EUR 3.909 million (chapter 3.91). The basis is a capacity payment per MW per year, so "equivalent hours" is the correct framing and 8,000 h is an assumption. |
| Worked example arithmetic | derived | MATCH. Q 20.57 MW, W 4.57 MW, 134.6 GWh taken, 29.9 GWh electricity, 104.7 GWh from the loop, revenue 3.23 / 3.90 million, margins 1.73, -1.58, 2.41, -0.91 million, break-even 108 and 131 (130.5), payback 13.5 and 9.7 years, 100 GWh network 0.64 million, COP 3.7 (88.8), cap 30 % 90.0 GWh, summer 8 / 16 % 128.6 / 140.6 GWh, Espoo range break-even 64 and 225 and margins 0.43 and 5.23 million, PUE 1.37, ERF 0.56, ERE 0.60. |
| Commission statement "around half ... four million households" (speculation label) | 1979, 1917 | 1917 re-opened: "reusing an average of 50% of all data centres' waste heat can cover the total heating demand of almost 4 million households in Europe". 1979 itself returned HTTP 429 twice in this session and was not re-opened (round 2 matched it). |

## Step 3: bibliography and Sources section

Run in the throwaway copy: `format_citations --check`: 0 problems. `audit_references`: 0 malformed citations, 0 cited sources without anchors; 4 chapters without `## Sources` and 43 orphaned anchors are book-level, not Chapter 19 (the orphans are fragment entries that renumbering drops).

Scripted checks on Chapter 19: 181 inline citations, 63 distinct sources, all anchors equal the printed numbers, 63 Sources items, each cited, none duplicated; every cited entry ends in "(accessed 2026-12-04)"; no two Chapter 19 numbers share a URL; years in labels agree with the entries.

| Item | Result |
|---|---|
| **M2.** Sources item 62 | Title still shortened: "Dansk Erhverv og Synergi: Overskudsvarme er en lavthængende frugt for den grønne omstilling." The page headline ends "– vi plukker den bare ikke" (Altinget, 23 January 2024, Ulrich Bang and Katrine Bjerre; confirmed). The bibliography entry has the full title; the Sources item should match it. |
| 1910 | Entry note still reads "venue and year per the ORNL and OSTI records seen in search". Round 2 asked for the Crossref provenance; the DOI 10.1007/978-3-642-38750-0_28 and pages are now in the entry, so the note is weak but not wrong. Replace with "Author copy; the published version is the ISC 2013 paper (DOI above)". |
| 1977 | Still the Bundestag news page (hib 718/2026); the Drucksache is named in the title but its own address (dserver.bundestag.de/btd/21/080/2108027.pdf) is not given. Optional. |
| Labels 1914 and 1972 | "European Union, 2023" against entry "European Parliament and Council (2023)"; "Klima- & Energi-" against "Klima-, Energi-". `format_citations` accepts them. Cosmetic. |
| Cross-chapter duplicate addresses (book level) | In the merged bibliography, Chapter 19 entries share an address with Chapter 18 entries that Chapter 18 cites: 1915 = 1831, 1916 = 1801, 1918 = 1803, 1976 = 1880 (1914 = 1890, but 1890 is not cited in Chapter 18). `integrate_refs.py --check` reports all five. The integrator must give each source one number and update both chapters before merge. Not a Chapter 19 defect on its own. |

## OPEN

1. Source 1979 not re-opened (HTTP 429); statement stands on 1917 and round 2.
2. Mäntsälä "75 MW in other sources" not verified (stated as such in the chapter).
3. Hamina 80 per cent is Haminan Energia's figure relayed by Google; chapter attributes it to "expected" without naming the origin. Optional.
4. The 8,000-hour basis of the EUR 24 reading is an assumption by design; no source gives hours for the Stockholm payment.

## Notes for the writer

- Two edits remain: the Val d'Europe limitation cell (M1) and the title of Sources item 62 (M2).
- The Exergi payment basis is a capacity payment per MW per year that varies with outdoor temperature (Exergi page). The chapter's wording "at an assumed 8,000 full-load hours ... about 6,541 equivalent hours" is correct and needs no change.
