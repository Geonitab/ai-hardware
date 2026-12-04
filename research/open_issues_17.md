# Open issues for Chapter 17 (2026-12-04)

## Ledger addendum (rows to merge into claims_17.md; the writer may not edit the ledger)

- **C17-A-29 (new).** Under Elmarknadslagen (2026:1281) 1 kap. 3 §, the rules on permission to build or use power lines (*nätkoncession*) are in Lag (2026:1283) om elektriska ledningar, issued 2026-06-18, in force 2027-01-01; 2 kap. 1 § states: "En starkströmsledning får inte byggas eller användas utan en nätkoncession för linje eller en nätkoncession för område." Source [1796], read with `bookengine run fetch_eu_law sfs get 2026:1283 --chapter 2 --section 1` on 2026-12-04. Grade E2. Limitation: only 2 kap. 1 and 2 §§ were compared with Ellagen 2 kap.; the early-works rule (Ellagen 2 kap. 8 §, up to three years) and the examining authority provisions were not compared section by section with the new law.
- **C17-D-21 (clarified).** Source [1797] (Epoch AI blog, 17 April 2026, update note 23 April 2026) was given its own bibliography number because the chapter cites it directly; the chapter uses it only for the statement that Epoch cut its operational estimate for Abilene in April 2026 after an Oracle post implied about 200 MW operating.
- **Re-verification of statute text on 2026-12-04 with `fetch_eu_law sfs get`** (text matches the ledger quotations): Ellagen 4 kap. 1, 2, 4 a, 5, 6, 8, 8 a, 9, 10, 12 a, 13, 14 §§; Ellagen 2 kap. 1, 2, 4, 8 §§; Elmarknadslagen 6 kap. 1, 3, 6, 8, 12, 13, 16, 17, 18 §§; Lag (2026:1282) 1 §; Lag (2026:1283) 2 kap. 1, 2 §§; PBL 1 kap. 2 §, 4 kap. 2 §, 9 kap. 3, 9, 99 §§; Miljöbalken 9 kap. 1 and 6 c §§, 7 kap. 28 a §; Miljöprövningsförordningen 21 kap. 8, 9, 10, 11, 16 §§; Lag (1994:1776) 11 kap. 3 §; Directive (EU) 2023/1791 Article 26(6), (7), (8); Directive (EU) 2024/1711 Article 2.

## Facts the chapter needs in the shared files (EXAMPLE_ORGANISATIONS.md), for the integrators

- Nordvik: the SRD-NR-1701 record uses illustrative load stages of 3 MW and 6 MW (assumptions, not in the profile), a curtailable share of 0.3 and a rack-power envelope of 227 kW (a vendor design maximum). The profile gives no load figure. The grid company and municipality are "not stated in the book". The district-heating network is recorded as within reach with distance and temperature left to Chapter 25.
- Hansa: SRD-HM-1701 states no market for the colocation space (Germany only) and no provider; the chapter says that the Frankfurt operator's pro rata procedure is an example if the provider is in that market.
- Thesis wording (suggestion only; the chapter does not reword T3 or T0): WRITING_PLAN T3 says chips "are replaced in quarters". The ledger supports an annual vendor cadence of new system generations (vendor statements of intent) and slower buyer replacement (CoreWeave: six-year accounting life, two-year initial equipment leases). Chapter 17 tests T3 against the plan's falsifier on both comparators (supported against the vendor cadence, weakened against buyer replacement, open overall). Chapters 1 and 26 may refine the wording of T3 to say which replacement cycle is meant (vendor release cadence or buyer replacement) and to drop "quarters" unless a source is found.

## Not verified or not found (the chapter leaves these out or states the gap)

- Duration of a Swedish detaljplan: no national figure in a primary source (Boverket and county board figures seen only in search summaries).
- Queue sizes and waiting times in years for data centres at regional and local grid companies (Vattenfall Eldistribution, Ellevio, E.ON, Göteborg Energi Nät); Ellevio's published process times are for all connections above 5 MW, and no process times were found for connections below 5 MW.
- Whether Ei or the government has issued rules under Ellagen 4 kap. 4 a § and 12 a § (Elmarknadslagen 6 kap. 6 § and 16 §); whether the Ellagen amendments of 2026 are explained in a bill (proposition number not retrieved); whether the Elmarknadslagen changes anything beyond renumbering in 6 kap.
- Legal form of Svk's pause of 2026-12-03, its relation to the duty to connect, whether Ei reviews it, and any extension after 2027-06-30. The notice was one day old.
- Ei's revision of the conditional-agreement position (2026-07-02) and the outcome of the dialogue of 2026-12-01; no adopted framework for permanent conditional agreements.
- Data-centre share of the 7,150 MW allocated by Svk to 2035 (a secondary source's 3,500 MW was not verified); the PDFs "Tilldelad, reserverad, ansökt effekt" were not downloaded.
- The national data-centre strategy (no primary text); the AI strategy text itself.
- The Swedish commitment of EUR 50 million to buy capacity from a node linked to a Finnish gigafactory (C17-A-28): provisional, not in the bibliography, not used in the chapter.
- Swedish transposition of Directive (EU) 2023/1791 Article 26(6): status after the consultation closing 2025-11-04 (check `fetch_eu_law sfs get 2013:268`).
- Norway: government primary statements (regjeringen.no blocked); adoption of the Storting committee proposals; whether Statnett's maturity requirement took effect on 2026-07-01 (inferred from the file title); Statnett's own connection lead time in years.
- Denmark: Energinet's own notice of 2026-11-30 and the Folketing's law text (the outcome for data centres rests on a trade-association reaction, which the chapter does not use for any conclusion).
- Finland: whether the Energy Authority has approved Fingrid's principles; Finnish permit sources; Fingrid's page read through a fetch-tool extract (36 months, agreement after valid permits).
- Netherlands: mid-2026 waiting-list figures; entry into force and transition of the hyperscale rule.
- Germany: Bundestag passage of the EnEfG amendment (Drucksache 21/8027); the transmission operators' own release on the first maturity cycle (the figures are trade press); Mainova's primary statement on the mid-2030s.
- Cloud and AI Development Act: the article number of the baseline permit (Article 13 inferred from the explanatory memorandum); Council position.
- Commission rating scheme (2026-09-21): dropped from the chapter because the end of the scrutiny period was not verified.
- Stargate Norway: whether 100,000 GPUs were delivered by the end of 2026; Stargate Abilene: operational dates rest on Epoch's inference, and the Oracle call transcript was not opened.
- xAI Colossus: the 122 days have no stated start point; the company's page was blocked.
- Schneider and Compass white paper: not opened; the figures are through Data Center Frontier. Schneider and Vertiv primary pages were blocked.
- Typical wholesale colocation lease term in Europe; Uptime Institute and ASHRAE design-life figures; IEA statements on build and grid times (iea.org blocked); CBRE vacancy figures.
- "Powered shell" lead times: no source; the chapter defines the term as the book's own descriptor.
- Climate, fibre and community as site criteria: the chapter gives only the Stockholm Data Parks collaborators, the JLL greenfield and distance figures and one Scottish refusal; Chapters 16 and 19 carry climate and heat.

## Bibliography fragment (for the integrators)

- Sources 1796 (Lag 2026:1283) and 1797 (Epoch blog) were added to `bibliography_17.md`. Number 1745 is unused.
- Sources 1728, 1729 and 1730 duplicate 1704, 1705 and 1710 (same documents; 1730 has a second address for the same Svk report). The chapter cites 1704, 1705, 1710 and 1730 (1730 only for the allocation-system proposal); `renumber_sources` should merge them.
- `integrate_refs.py` reports the same address for 1782 and 1612, 1783 and 1697, 1794 and 1685 (sources shared with Chapter 16); `renumber_sources --apply` should merge them.
- Derived labels are awkward for some entries because of the author field: "CoreWeave & Inc", "Nebius Group N.V", "Vahdat & A. and Lohmeyer", "Katzenmeyer & Mainova AG / NRM Netzdienste Rhein-Main GmbH". Chapter text uses the derived labels so `format_citations --check` passes; fixing the author fields in the bibliography entries would improve them.

## Process notes

- The diagram PNG was rendered with the engine's own render function and a Puppeteer configuration (`--no-sandbox`) because `check_mermaid_diagrams --write-missing` failed with the installed Chrome; it passes `check_mermaid_diagrams` and `validate_diagram_readability`. The same check reports `diagram_01` and `diagram_02` as diverging from their sources; those files are not Chapter 17's.
- The shared working tree is used by the Chapter 16 writer as well; `docs/29_references.md` was merged and restored several times, so the checks were run in one command chain (merge, check, restore).

## Round 2 additions (2026-12-04)

- Nebius Lappeenranta (310 MW, 9 to 21 months from announcement) and Stargate Norway (230 MW, about 17 months): the ledger does not say whether grid capacity existed before the announcements or whether a new station was needed; delivery of Stargate Norway is unverified. Needed: operator or Fingrid/Statnett statements of connection date and status.
- No source measures time to capacity for a renter (cloud, colocation, neocloud); the chapter states the scope and makes no claim.
- No source documents a buyer binding the chip late, an operator accepting a staged request without a chip specification, or the cost of stranded capacity; "late binding" is the book's inference.
- No source identifies the layer (grid, shell, equipment) behind the third-party delays in CoreWeave's and Nebius's filings.
- Ledger corrections for the integrator: C17-A-20's summed range (about 2.5 to 5.5 years) differs from the full-range sum used in the chapter (2.25 to 6.0); C17-D-24 to D-26 grade vendor roadmap and shipment statements E3, the chapter uses E4 (WRITING_PLAN 1.1, rules 2 and 4); C17-D-29 (Ironwood) should read announced, not shipped; C17-D-31 is reconciled by C17-E-02 (42 racks at 227 kW, 56 at about 188 kW, plus about 0.87 MW of networking and other load).
- Swedish transposition of Directive (EU) 2023/1791 Article 26(6): the statute named earlier (SFS 2013:268) does not exist in the Riksdag database; the transposing instrument is not identified. The chapter no longer states the consultation status.
- Elmarknadslagen 6 kap. 8 § uses *systemansvarig* (defined in 1 kap.) where Ellagen 4 kap. 5 § uses *nätföretag*; the bill was not retrieved to see whether the change was intended to alter who owes the two-year rule.
- EnEfG §§ 11 and 12 (superseded by round 3): the current text was read by the round-2 fact-check on 2026-12-04 (C17-E-15); the chapter no longer states the bill and cites only the two sections as sources 1753 and 1754.
- Cross-chapter: Chapter 16 Table 16.1 gives Vera Rubin NVL72 as "Production shipment; first customer 30 Sept 2026" (E3); Chapter 17 holds only NVIDIA's statements ("in full production", shipments "set to begin starting this fall") and marks the status *announced* with no customer confirmation. The integrators should align the status word. Chapter 16 and Chapter 17 share sources 1782/1612, 1783/1697 and 1794/1685 (same documents under two numbers); each chapter keeps its own number and the integrators merge.
- Bibliography fragment: 1724, 1728, 1729 and 1730 were deleted as duplicates of 1701, 1704, 1705 and 1710 (1730 is a second address of the same PDF); 1745 (Energinet release of 2026-11-30) was added; author fields of 1743, 1756, 1771, 1772, 1773 and 1788 were changed so that derived citation labels read correctly; the consolidation references of 1721 (SFS 2026:1583) and 1722 (SFS 2026:2125) were updated. Sources 1718, 1734, 1735, 1737, 1738, 1744, 1750 to 1754, 1757, 1760, 1769, 1781, 1793 and 1794 are no longer cited in Chapter 17 and are removed by `renumber_sources`.
- Diagram: `check_mermaid_diagrams --write-missing` now renders Figure 17.1 with a Puppeteer config file (PUPPETEER_CONFIG_FILE with --no-sandbox); it also rewrites diagrams 01 and 02 (not Chapter 17's), which were restored.
- Norway: the Storting proposal is from members of five parties, adoption not shown; Denmark: the Folketing text was not read, the model's adoption is as Energinet states it.

## Round 3 additions (2026-12-04)

- Time to service is not measured end to end: no interval in the sources ends at a first production workload; fit-out and commissioning have no figure (Table 17.1).
- The shell clocks omit the shell's own planning and procurement; no source quantifies them, so the grid-against-shell contrast is biased towards the connection by an unknown amount.
- The EuroHPC tender's 18-month set-up with interconnection agreements at the bid is neither a refutation nor a confirmation of Proposition 1; no gigafactory has been selected and no delivery exists.
- Unverifiable on 2026-12-04: Drucksache 388/26 passage (no longer used in the chapter); Statnett maturity document in-force date; the sec.gov copy of Nebius's letter (403 to automated clients; round-1 copy of the same day used); the GTC March 2025 date on the NVIDIA page.
- EnEfG §§ 11 and 12 could not be fetched by the round-3 writer (proxy closed the tunnel to gesetze-im-internet.de); the chapter relies on the fact-check copy.
- Integrators: align Chapter 16 Table 16.1 (Vera Rubin first customer 30 September 2026, E3) with Chapter 17 Table 17.2 (vendor statements, E4, expected); uncited bibliography entries after round 3: 1703, 1706, 1719, 1733, 1747, 1755, 1764, 1765, 1766 (plus those listed by the fact-check) are removed by `renumber_sources`.
- Tables renumbered: the Swedish statute concordance (old Table 17.5) was cut; old Table 17.6 is now Table 17.5.
