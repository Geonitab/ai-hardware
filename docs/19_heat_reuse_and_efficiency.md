# Heat reuse and efficiency: PUE, ERE and district heating {#heat-reuse-and-efficiency}

Every watt that enters a data hall leaves it as heat. That makes the facility (**L4 Facility**) a heat source as large as its electrical input, and the electricity that feeds it (**L5 Energy**) the cost of every joule of that heat. This chapter asks what becomes of the heat: how the efficiency metrics count it, at what temperature it leaves a liquid-cooled hall, what lifting it to network temperature costs, what the documented cases delivered and what they only planned, and what European and Swedish rules oblige. It concerns the **binding constraint** in its facility form and joules per token at the wall and at the meter, because the boundary at which reuse is counted decides whether the electricity of a heat pump appears in the ledger. It tests **T4**: heat is an asset only where there is a sink, and reuse lowers the net energy use of a district without lowering the data centre's own electricity demand. It touches **T3**: heat contracts of ten to fifteen years and heat pumps with a life of twenty-five outlast several generations of the chips that make the heat.

*Research question: Under what conditions does reusing the heat of an AI data centre lower the energy use of the heat system around it, and what does reuse do to the facility's own electricity demand and to the metrics that report it?*

*Answer in brief: Reuse lowers the net heat production of a district where a network takes the heat at a suitable temperature through the year. The delivered evidence is a short list of Nordic cases, mostly operator-reported, and reported European reuse was about 2 per cent of the heat generated in 2024. Almost every liquid-cooled facility needs a heat pump to reach network temperature, which adds about 22 to 27 per cent of the delivered heat as electricity, and reuse leaves the facility's own electricity demand unchanged. T4 is supported, with a narrow scope.*

![The heat chain from chip to network, with the temperatures at which heat can move and the point at which a heat pump adds electricity](images/diagram_19_heat_reuse.png)

*Figure 19.1: The heat chain of a liquid-cooled facility. Temperatures are the ranges reported in this chapter's sources (vendor-stated, consultant-estimated or national averages), not measurements of one site.*

## Seven propositions

The chapter argues seven propositions, each supported below at the evidence grade of its sources (E1 to E5, Chapter 2).

1. **No efficiency metric reports joules per token.** PUE can rise when IT becomes more efficient, and the ISO/IEC 30134 catalogue entries exclude accelerator-driven servers from the utilisation indicator and show no indicator stated to cover them.<!-- ledger: C19-A01, A07, A12, A13, A14 -->
2. **Reuse outside the boundary leaves PUE unchanged and lowers ERE.** Where the heat pump sits decides how one facility looks in PUE and ERF.<!-- ledger: C19-A02, A10, A33, A34, C30 -->
3. **Heat leaves a liquid-cooled facility below the temperature of nearly every network, so a heat pump is needed, and it adds electricity.** Planning values give 22 to 25 per cent of the delivered heat; a Finnish model gives about 27 per cent over a year.<!-- ledger: C19-C03, C05, C12, C15 to C20 -->
4. **Delivered figures are few and planned figures are many.** Operator-reported delivery exists for Stockholm (2022) and Mäntsälä (2018); most large figures elsewhere are designs, announcements or potentials.<!-- ledger: C19-B03, B19 and the case table -->
5. **The economics turn on the ratio of heat price to electricity price.** At about EUR 24 per MWh of heat and a COP of 4.5, electricity dearer than EUR 108 per MWh makes reuse a loss, and the data centre gains little where the heat is given away.<!-- ledger: C19-B04, B20, B25, C21, C25 -->
6. **Seasonality and distance, not technology, limit what a network takes.** EU reporting shows about 2 per cent of heat reused; a German consultant study and a German survey point the same way.<!-- ledger: C19-A20, C29, C31, C33, B29 -->
7. **The law makes reuse conditional on feasibility and on a sink.** The Directive, the Danish order and the German statute give way where no network takes the heat; Sweden has no reuse duty in force.<!-- ledger: C19-A24 to A26, D12 to D19, D31 to D34 -->

## What the metrics count, and what they hide

Each metric below has a boundary, and the boundary is where most disagreement starts.

| Metric | Definition | Boundary or note | Source |
|---|---|---|---|
| PUE | Total data-centre energy over IT energy, E_DC / E_IT | E_DC at the input before the supply transfer switchgear; E_IT at the UPS outputs; fans and conversion losses inside servers stay in E_IT | ([1907, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1907)) ([1915, European Commission, 2024](29_references.md#source-1915)); ISO/IEC 30134-2:2026 ([1901, ISO/IEC, 2026](29_references.md#source-1901)) |
| WUE | Water input over IT energy, W_IN / E_IT | Water measured to EN 50600-4-9; ISO/IEC 30134-9:2022 | ([1902, ISO/IEC, 2022](29_references.md#source-1902)) ([1915, European Commission, 2024](29_references.md#source-1915)) |
| CUE | Annual CO2 emissions over IT energy | ISO/IEC 30134-8:2022; emission-factor basis not shown in the sample pages; not in the EU reporting set | ([1903, ISO/IEC, 2022](29_references.md#source-1903)) |
| REF | Renewable energy over total, E_RES-TOT / E_DC | EU reporting indicator | ([1915, European Commission, 2024](29_references.md#source-1915)) |
| ERF | Reused energy over total, E_REUSE / E_DC | E_REUSE measured where heat is handed off outside the boundary; EN 50600-4-6:2020; the 2012 harmonisation defined ERF as the share of energy exported for reuse, 0.0 to 1.0 | ([1915, European Commission, 2024](29_references.md#source-1915)) ([1906, CENELEC, 2020](29_references.md#source-1906)) ([1908, Data Center Knowledge, 2012](29_references.md#source-1908)) |
| ERE | (1 − ERF) × PUE; equals PUE when nothing is reused | Green Grid metric, as restated in a secondary review; not in the EU reporting set | ([1909, Ray, 2011](29_references.md#source-1909)) |
| ITUE, TUE | Losses inside IT equipment; TUE = ITUE × PUE | Proposed for one supercomputer, 2011 | ([1910, Patterson et al., 2013](29_references.md#source-1910)) |

The book read the scope and foreword of ISO/IEC 30134-2 (second edition, January 2026) and not its equations; the ratio comes from the 2011 recommendations of the US agencies and The Green Grid and from Annex III of Delegated Regulation (EU) 2024/1364. The series "does not specify limits or targets for any KPI" ([1901, ISO/IEC, 2026](29_references.md#source-1901)). Two catalogue summaries of EN 50600-4-6 disagree on whether ERF reflects the efficiency of the reuse process, which lies outside the data centre; the book has not resolved the conflict ([1906, CENELEC, 2020](29_references.md#source-1906)).

### What reuse does to each metric

The 2011 recommendations already stated that heat handed to a user outside the boundary leaves PUE unchanged ("the PUE of the data center is not affected"), while reuse inside it, such as warming a battery space, lowers PUE ([1907, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1907)). Two consequences follow from the forms. Reuse outside the boundary leaves PUE where it was and lowers ERE. And the European scheme reports ERF, not ERE.

### Why PUE hides IT-side improvements

PUE is a ratio of overhead to IT. A hall with 10 MW of IT load and 2 MW of overhead has a PUE of 1.20. If a refresh does the same work with 8 MW of IT and the overhead stays at 2 MW, the PUE is 1.25 while the hall uses 10 MW instead of 12 (the book's arithmetic, illustrative). Patterson and colleagues make the peer-reviewed form of the point: PUE "is an infrastructure measure, to trend changes in the infrastructure over time, not to trend changes in the IT equipment", and a rise after a refresh is "a non-issue" ([1910, Patterson et al., 2013](29_references.md#source-1910)). Their case is one supercomputer, the conversion efficiency in it was vendor-estimated, and they note that similar issues remain in ITUE and TUE.

The Uptime Institute says that IT energy efficiency, water use and temperature trade-offs are outside the scope of PUE, which suits one site over time ([1912, Uptime Institute, 2026](29_references.md#source-1912)). For AI hardware the gap is wider. The ISO catalogue entry for ITEUsv (server utilisation) says servers whose computation is mostly done by accelerators are out of scope ([1904, ISO/IEC, 2017](29_references.md#source-1904)), and the entry for ITEEsv does not say whether accelerators are covered ([1905, ISO/IEC, 2017](29_references.md#source-1905)); both entries were read on the ISO committee pages, not in the standards. A computer-architecture researcher argues that PUE says nothing about how efficiently electricity becomes IT services ([1911, Falsafi, 2025](29_references.md#source-1911)), an opinion in a blog post (E5). No source examined measures how much IT-side improvement PUE masks in AI facilities, so the chapter states no magnitude.

### Measured levels

Two sets of numbers describe PUE in practice, and they should not be subtracted. In the first reporting period under the Delegated Regulation (2024) the average reported PUE of EU data centres was 1.3625, weighted by each facility's total energy, from 681 facilities whose PUE was "deemed reliable"; national averages ran from 1.15 to 1.66 ([1916, European Commission, 2026](29_references.md#source-1916)). Uptime's surveys of its respondents give 1.54 for 2025 and 1.52 for 2026, self-reported and described as a seven-year trend of "relative stasis" ([1912, Uptime Institute, 2026](29_references.md#source-1912)) ([1913, Uptime Institute, 2025](29_references.md#source-1913)). The populations and weightings differ, neither set is audited, and the EU reporting is incomplete: 770 data centres reported, about 36 per cent of the Commission's estimate of the obligated population, and six Member States reported none ([1916, European Commission, 2026](29_references.md#source-1916)).

## Where heat leaves a liquid-cooled facility

What reuse needs is the temperature at which heat can be handed off, set against the temperature the network wants.

| What | Temperature | Grade and limitation |
|---|---|---|
| EU data centres, first reporting period, mostly air-cooled | Waste heat average 24 °C, median 23 °C ([1953, European Commission, 2025](29_references.md#source-1953)) | E2; self-reported; 74.5 per cent valid answers; not AI-factory heat |
| Air-side cooling, literature | Typically 25 to 50 °C ([1945, Hyvönen et al., 2024](29_references.md#source-1945)) | E2; introductory statement citing another source |
| ASHRAE liquid-cooling classes | Named for upper facility-water supply: W17, W27, W32, W40, W45, W+ ([1941, Upsite Technologies (undated; publisher inferred from the domain & date not shown on the page), n.d.](29_references.md#source-1941)) | E5; trade report; ASHRAE text not opened |
| Lenovo Neptune top tier | Facility water supply 40 to 45 °C ([1940, Ziegler et al., 2024](29_references.md#source-1940)) | E3; one vendor, 2024 |
| NVIDIA Rubin | Liquid "up to 45 °C" ([1942, Parker, 2026](29_references.md#source-1942)) | E4; blog; supply or loop inlet not stated |
| Water-cooled data centres, German consultant | Usable heat about 35 to 60 °C ([1952, B E T Consulting GmbH, 2026](29_references.md#source-1952)) | E5; consultancy report |
| Danish networks, average | 70 °C supply, 40 °C return, winter 2016 ([1949, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1949)) | E2; Denmark only |
| Finnish network, Espoo model | 75 to 120 °C supply by outdoor temperature ([1945, Hyvönen et al., 2024](29_references.md#source-1945)) | E2; model description |
| Helsinki (Helen, Telia) | About 85 °C requirement; supply 80 to 85 °C, return about 30 °C ([1925, Helen (n.d.), n.d.](29_references.md#source-1925)) ([1926, Telia Finland, 2024](29_references.md#source-1926)) | E4; operators |
| Fourth-generation research case | 55 °C supply, 25 °C return, against 80 and 45 °C for the third generation ([1948, Lund et al., 2018](29_references.md#source-1948)) | E2; modelling assumptions |

The share of power captured by the liquid is a design target. Lenovo gives 95 to 100 per cent with an insulated rack or rear-door heat exchanger and 80 to 85 per cent without, for its top tier, and lower values for the other tiers ([1940, Ziegler et al., 2024](29_references.md#source-1940)) (E3); the remainder leaves as warm air. NVIDIA's chief executive said at CES in January 2026 that a Rubin data centre at 45 °C needs no chiller ([1943, Martucci, 2026](29_references.md#source-1943)); industry commentary notes that Blackwell already ran with water up to 40 °C and that chillers are not going away ([1944, Haddon, 2026](29_references.md#source-1944)) (a cooling vendor with an interest).

These are supply temperatures and design ranges. The heat a district receives leaves at the return temperature, which exceeds the supply by the temperature rise of the loop, and no source verified for this chapter gives a return temperature for a direct-to-chip system. Chapter 16 derives heat and flow for a stated rack. The worked example below therefore treats the return temperature as an assumption.

The comparison is plain. Heat at 35 to 60 °C meets networks at 55 to 120 °C, and a lift is needed in almost every case. The German consultant study says sinks needing at most 50 °C can take water-cooled heat directly, and that heat from 60 °C water still needs a heat pump for a network ([1952, B E T Consulting GmbH, 2026](29_references.md#source-1952)). Direct use at scale outside such sinks is not documented in this chapter's cases, and finding it would weaken proposition 3.

## Heat pumps: what lifting the heat costs

A heat pump moves heat from a lower to a higher temperature using electricity. Its coefficient of performance (COP) is the heat delivered divided by the electricity used, and it falls as the lift rises. The Danish Energy Agency's technology catalogue gives planning values for a 3 MW compression heat pump with a source at 30 to 20 °C: COP 5.33 for a supply of 60 °C (lift 40 K), 4.52 for 70 °C (50 K) and 3.95 for 80 °C (60 K), calculated from 40 to 60 per cent of the Lorenz efficiency ([1947, Danish Energy Agency, 2026](29_references.md#source-1947)). These are for industrial excess heat at 30 °C, not a liquid loop; a warmer source gives a higher COP.

The electricity share follows from the definition: for heat Q delivered at COP c, the electricity is Q / c and the heat taken from the source is Q × (1 − 1/c). At 4.52 the electricity is 22 per cent of the delivered heat and at 3.95 it is 25 per cent (the book's arithmetic). A modelled 25 MW air-cooled data centre in Helsinki, with a design COP of 4.1, recovers 148.7 GWh of waste heat a year, delivers 204.5 GWh and needs 55.8 GWh of added electricity ([1945, Hyvönen et al., 2024](29_references.md#source-1945)); the implied annual COP is 3.7, the electricity is 27 per cent of the delivered heat, and it equals about 25 per cent of the data centre's own consumption (derived from the paper's Table 7; one model). One Stockholm design states a COP of 3.0 ([1922, European Commission, n.d.](29_references.md#source-1922)), a third of the heat as electricity. The book uses 22 to 27 per cent as the supported range and a COP of 4.5 in the worked example. The catalogue gives EUR 0.95 million per MW of heat pump (2025 euro) plus EUR 0.19 million for piping, a 25-year life, and excludes the network connection and the data-centre-side exchangers ([1947, Danish Energy Agency, 2026](29_references.md#source-1947)).

The electricity matters to the metrics as well as to the accounts. The token ledger states joules per token at a boundary (Chapter 2): the facility at the wall, the grid at the meter. A heat pump on the site's side of the grid connection adds its electricity at the meter and, if it sits outside the facility boundary, not at the wall. The German statute addresses this directly by excluding the electricity of plant that only upgrades waste heat from the efficiency calculation of EnEfG § 11(2) ([1976, Bundesministerium der Justiz und für Verbraucherschutz, 2026](29_references.md#source-1976)). The EU text measures reuse "at the point where the energy provided is handed off" ([1915, European Commission, 2024](29_references.md#source-1915)), and no primary document opened for this chapter says whether a heat pump outside that point counts anywhere.

Warmer coolant may save cooling electricity: an NVIDIA engineer says chillers might be needed for about 1 per cent of the year in some climates ([1942, Parker, 2026](29_references.md#source-1942)) (climate unstated). No independent measurement of the net was found, and the saving belongs to the cooling design and exists without reuse.

## District heating networks and the documented cases

The table gives the cases the ledger could document, as of 2026-12-04. *Delivered* means heat an operator reports as supplied in a past period; *planned* means a design value or a scheduled start; *could* means a potential stated in an agreement or release. Almost every figure comes from an operator, a supplier or a municipality (E4); a few come from a public body that relays the operator's data (E2) or from the press (E5). No peer-reviewed evaluation of measured delivery for Stockholm, Helsinki or Odense was found.

| Site (as of) | Scale | Status | Commercial model | Source, grade | Limitation |
|---|---|---|---|---|---|
| Stockholm, Open District Heating (2022) | 20 suppliers; over 100 GWh; 1.5 % of Exergi's customer demand | Delivered | Data centres finance heat pumps; Exergi finances the connection (repaid monthly over 15 years) and pays about EUR 190,000 per MW per year | ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)), E2 (relays Exergi data) | All suppliers, mainly data halls; heat basis not stated; Exergi's page gives 11,000 apartments, the case study 30,000 |
| Stockholm, Bahnhof Thule (design) | About 1.6 MW heat at about 68 °C from about 1.2 MW cooling; COP 3.0 | Design values | Bahnhof EUR 0.53 million; network owner EUR 0.26 million | ([1922, European Commission, n.d.](29_references.md#source-1922)), E3 | COP stated, not measured; no year of operation or GWh |
| Mäntsälä, Finland (2018) | 15 MW data centre; 20 GWh, 54 % of the town's heat | Delivered | Not stated; heat price cut 11 % | ([1932, Sitra (n.d.), n.d.](29_references.md#source-1932)), E2 | Undated page; operator not named; other sources give 75 MW (not verified) |
| Helsinki, Telia (from spring 2023) | About 7,000 homes or offices; about 60 % of heat reused | Delivered, per operator | Helen buys the heat; Telia reports lower electricity tax and cooling savings | ([1926, Telia Finland, 2024](29_references.md#source-1926)), E4; Helen's potential: 14,000 apartments ([1925, Helen (n.d.), n.d.](29_references.md#source-1925)), E4 | Offices and homes mixed; no MW or GWh |
| Helsinki, Elisa (agreement 2022-08-10) | Up to 1,000 one-bedroom flats | Could | Not disclosed | ([1980, Helen, 2022](29_references.md#source-1980)), E4 | Upper bound; no delivery data |
| Helsinki, OnZero (agreement 2026-08-31) | More than 500,000 MWh a year, about 70,000 flats | Planned; recovery from 2027 | Not disclosed | ([1927, Helen, 2026](29_references.md#source-1927)), E4 | Potential output; no MW |
| Espoo, Kirkkonummi, Kauniainen (Microsoft sites, Fortum) | Heat pumps up to 180 MW heat, 200 MW electric boilers, 800 MWh storage, about EUR 225 million; about 40 % of 2 TWh expected | Plant started 2026-05-06; data-centre heat from 2027 | Not disclosed | ([1923, Fortum, 2026](29_references.md#source-1923)), E4; ([1924, City of Espoo, 2024](29_references.md#source-1924)), E4 | The plant also runs on boilers and air, so it does not measure reuse; Espoo's and Fortum's 40 % refer to different areas |
| Kajaani, Finland | Heat pump plant over 30 MW (12 MW in 2026, 18 MW in 2027); over 80 % of regional demand expected | Planned; agreements with Borealis (2025) and CSC (2026) | Not disclosed | ([1935, Caverion via Datacenter-Forum (n.d.), n.d.](29_references.md#source-1935)), E3; ([1982, Datacenter-Forum, 2025](29_references.md#source-1982)) ([1983, CSC, 2026](29_references.md#source-1983)), E4 | Supplier release; covers all Kajaani data centres; start of first modules not verified |
| Hamina, Finland (Google) | 80 % of the network's annual heat demand expected from 2025 | Forecast; operation not verified | Google supplies the heat free; network pays EUR 1 plus VAT a year | ([1933, Google, 2024](29_references.md#source-1933)), E4 | No MW, GWh or homes |
| Odense, Denmark (Meta, Fjernvarme Fyn) | About 45 MW; 215,000 MWh (Ramboll), 100,000 MWh (Meta, 2018 projection), about 11,000 households (2025, press) | Operating; delivered MWh not verified | Fjernvarme Fyn invested DKK 400 million; heat offered free (advocacy source) | ([1928, Ramboll (n.d.), n.d.](29_references.md#source-1928)) ([1929, Meta, 2018](29_references.md#source-1929)), E4; ([1939, TechRadar, 2026](29_references.md#source-1939)) ([1985, Bang & U. and Bjerre, 2024](29_references.md#source-1985)), E5 | Three conflicting counts; Ramboll's page is in the future tense |
| Hattersheim, Germany (2024) | Over 600 households; about 5 GWh a year; heat lifted from about 30 to 70 to 75 °C | Planned; heat pumps expected end 2024 | Not stated | ([1930, Mainova AG, 2024](29_references.md#source-1930)), E4 | No pump MW or COP; gas CHP kept for peaks; delivery not verified |
| Frankfurt, Westville (2021) | About 1,300 apartments; about 4 GWh a year; at least 60 % of heat | Planned; supply from early 2023 | Not stated | ([1981, Zeitung für kommunale Wirtschaft, 2021](29_references.md#source-1981)), E4 | Trade press; delivery not verified |
| Tallaght, Dublin (AWS) | Council buildings, 133 apartments, TU Dublin; over 1,500 t CO2 a year in phase one | Opened (date not on page) | AWS supplies the heat at no cost | ([1931, South Dublin County Council (n.d.), n.d.](29_references.md#source-1931)), E4 | No MW or MWh; who pays pump electricity not stated |
| Val d'Europe, France | 7.8 MW at 48 to 55 °C; 90 % of future demand of connected buildings | Planned | Not stated | ([1988, European Commission, 2023](29_references.md#source-1988)), E3 | Gas boiler for peaks; no heat pump |
| Rjukan, Norway (Green Mountain) | Tested at up to 1.75 MW; phase two aimed at 8 MW | Operating since autumn 2025, per press release | Not disclosed | ([1936, Green Mountain, 2026](29_references.md#source-1936)), E4 | A trout farm, not district heating |

### Reading the table

Two cases carry delivered figures. Stockholm Exergi's Open District Heating recovered over 100 GWh in 2022 and covered 1.5 per cent of the company's customer demand ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)); against the 49.7 TWh of district heat delivered in Sweden in 2024 ([1955, Energiföretagen Sverige, 2025](29_references.md#source-1955)) that is about 0.2 per cent (the book's arithmetic, mixing years). Mäntsälä delivered 20 GWh, 54 per cent of a town's heat ([1932, Sitra (n.d.), n.d.](29_references.md#source-1932)). A metropolitan network with twenty suppliers reports 1.5 per cent; a small network with one large data centre reports 54. Almost everything else is planned or "could". Odense shows the counting problem: 215,000 MWh and more than 12,000 homes on Ramboll's page, which says the plant "will recover" that energy ([1928, Ramboll (n.d.), n.d.](29_references.md#source-1928)); 100,000 MWh and about 6,900 homes in Meta's 2018 projection ([1929, Meta, 2018](29_references.md#source-1929)); the same 100,000 MWh and 7,000 homes in a supplier story of January 2026 ([1984, Alfa Laval, 2026](29_references.md#source-1984)); about 11,000 households confirmed by Fjernvarme Fyn in 2025, according to the press ([1939, TechRadar, 2026](29_references.md#source-1939)). The differences may reflect phases and an assumed consumption per home, and no metered delivery was found.

A plant is not a measure of reuse. Fortum's plants for the Microsoft sites can produce 180 MW of heat but also hold 200 MW of electric boilers ([1923, Fortum, 2026](29_references.md#source-1923)). Data-centre heat to them is scheduled in phases from 2027, and that is *expected* on the basis of the operator's release; no delay was found and Microsoft's own schedule was not verified. The same label applies to the LUMI AI Factory heat in Kajaani, from the second half of 2027 ([1983, CSC, 2026](29_references.md#source-1983)), and to the recovery from OnZero's data centre in 2027 ([1927, Helen, 2026](29_references.md#source-1927)).

## Economics, seasonality and distance

**Who pays whom.** The data centre pays for the heat pump and its own exchangers; the network pays for the connection and the pipes; the network pays the data centre for the heat, or does not. In Stockholm Exergi finances the connection and pays about EUR 190,000 a year per MW delivered ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)), which its own page gives as about SEK 2 million, depending on outdoor temperature, with details "on request" ([1920, Stockholm Exergi (n.d.), n.d.](29_references.md#source-1920)). The price follows what the heat would cost Exergi to produce. At an assumed 8,000 full-load hours it is about EUR 24 per MWh (derived); the Espoo buy-in price in the Finnish model averages about EUR 25 (derived) ([1945, Hyvönen et al., 2024](29_references.md#source-1945)). In Helsinki the data centre may build its own recovery and sell, or let Helen build and fund the pumps and take the heat without paying ([1925, Helen (n.d.), n.d.](29_references.md#source-1925)). At Hamina and Tallaght the heat is given away, and the data centre gains cooling, tax or reputation, not revenue.

**The ratio.** Per MWh of heat the pump uses 1/COP MWh of electricity, so the operation breaks even when the electricity price equals the heat price times the COP: EUR 24 × 4.5 = EUR 108 per MWh. The Finnish model shows how fast the ratio moves. The 25 MW data centre earned an operating margin of EUR 2.39 million a year at 2019 prices and lost EUR 3.85 million at 2022 prices, with revenue unchanged at EUR 5.13 million, because pump electricity cost EUR 2.74 million in the first case and EUR 8.99 million in the second, about EUR 49 and EUR 161 per MWh (derived; one model; investment excluded) ([1945, Hyvönen et al., 2024](29_references.md#source-1945)). A 2018 survey of Northern Europe, read as an abstract only, found low heat quality and high investment costs the main barriers ([1946, Wahlroos et al., 2018](29_references.md#source-1946)). Tax is part of the ratio: from 1 July 2026 Finnish data-centre electricity moved to the general class, while pumps and boilers that feed district heating stay in the low class ([1975, Verohallinto, 2026](29_references.md#source-1975)).

**Contract length.** The Swedish regulated access agreement runs ten years (37 c §) ([1960, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1960)), the Stockholm connection is repaid over fifteen ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)), and the pump has an assumed life of 25 years ([1947, Danish Energy Agency, 2026](29_references.md#source-1947)). The interface between facility and network is a long-lived asset attached to short-lived equipment, which is T3 in a contract.

**Seasonality.** The Commission names seasonality as the main barrier: "the seasonality of heat demand remains a major barrier for high heat reuse rates" ([1953, European Commission, 2025](29_references.md#source-1953)), and for data centres above 10 MW only small parts of the heat are likely to be reused for lack of offtakers ([1953, European Commission, 2025](29_references.md#source-1953)). No source opened gives a monthly profile of heat absorbed by a network that takes data-centre heat, so the worked example assumes one.

**Distance.** B E T Consulting studied eleven planned data centres in the Rhenish lignite region, about 2 GW of connected load. At the 20 per cent reuse quota the heat is 4.3 TWh a year, and this potential "cannot by far be exhausted" by the networks of 2045 (E5, planned facilities and model assumptions; the study's shares for its two variants have no clear denominator, so the chapter does not use them). Heat from one 150 MW data centre over a 20 km pipeline costs about as much as other green heat only with federal grants, which the study calls an essential precondition ([1952, B E T Consulting GmbH, 2026](29_references.md#source-1952)). A DENEFF survey of 100 operators, municipalities and energy suppliers, reported in February 2024, found 31 per cent had put data-centre waste-heat projects on hold, citing lack of demand (56 per cent), technical challenges (53) and economic viability (52) ([1934, Clean Energy Wire, 2024](29_references.md#source-1934)) (multi-answer; sampling not stated).

## The counter-position at its best

The strongest opposing view is that heat reuse is a marketing device with little system effect. Most of the evidence above supports its premises.

At continental scale the reuse is small. The Commission's report of 21 September 2026 puts the heat reused in 2024 at about 1.8 per cent of the heat generated, from 67 data centres, and notes that some computed values "seemed unrealistically high" and that Member States with known projects reported none ([1916, European Commission, 2026](29_references.md#source-1916)); its first technical report gives about 1.9 per cent ([1953, European Commission, 2025](29_references.md#source-1953)). A ministerial answer reported by Ingeniøren in 2022 put data-centre surplus heat at under 1 per cent of Danish district heating ([1937, Ingeniøren, 2022](29_references.md#source-1937)), and a later article, whose year could not be confirmed, reports that four of about 50 Danish data centres appear to use it ([1938, Ingeniøren (n.d. & 17 August; year not shown), n.d.](29_references.md#source-1938)) (E5; bodies paywalled). The best-run Swedish scheme covers 1.5 per cent of one company's demand. Sweden's regulator found the statutory access right for sellers of heat unused, and negotiated arrangements working ([1969, Energimarknadsinspektionen, 2025](29_references.md#source-1969)), which suggests, in the book's reading, that the law is not the constraint.

The physics adds to it. The heat is low-grade, a pump is needed, and the network's saving is bought with electricity. Where heat is given away the data centre's incentive is weak. The figures that attract attention, such as the Commission's statement that reusing around half of the waste heat from data centres in Europe corresponds to the heating demand of four million households ([1979, European Commission, 2026](29_references.md#source-1979)), are potentials whose basis could not be traced; the book labels that figure *speculation* for that reason and not because the Commission is thought wrong. It also moved: the March 2026 draft read 20 per cent where the transmitted text reads 50 ([1917, European Commission, 2026](29_references.md#source-1917)). A scale check for Sweden: 2.8 to 3.2 TWh of data-centre electricity in 2022 ([1954, RISE Research Institutes of Sweden for the Swedish Energy Agency, 2023](29_references.md#source-1954)) (a consultant's estimate), if all left as heat and all were used, would equal 5.6 to 6.4 per cent of 49.7 TWh of district heat delivered in 2024 (the book's arithmetic; different years), an upper bound before any pump, siting or season.

**What the book concedes.** In December 2026 reuse is small at national and European scale, most large figures are potentials, the data are poor, and the claims that sell reuse, homes heated and tonnes of CO2, are mostly the operator's. No peer-reviewed author in the material examined argues the marketing-device position; the book has built it from the scale figures.

**What the book does not concede.** Reuse is a local matter, and T4 is a local claim. Where a network is small and the data centre large, delivered reuse is material (Mäntsälä), and where a metropolitan network has a fifteen-year arrangement the reuse is real if small in share (Stockholm). The counter-position is right that reuse is no general answer and wrong if it concludes that reuse has no effect where a sink exists. It points to a second error in the other direction: reuse does not reduce the electricity the data centre consumes, so a claim that reuse makes AI cheaper to power at the meter is not supported.

## The Energy Efficiency Directive and the rating scheme

Directive (EU) 2023/1791 on energy efficiency (the recast Energy Efficiency Directive, EED) deals with data centres in Articles 12 and 26. The following describes what the instruments say and what follows for an organisation that builds or buys capacity; it is not legal advice. The text was read in the Publications Office's consolidated version of 2026-08-05, where Articles 12 and 26 match the original ([1914, European Union, 2023](29_references.md#source-1914)).

| Provision | What it says | Note |
|---|---|---|
| Article 12(1) | Member States require owners and operators of data centres with installed IT power of at least 500 kW to publish the Annex VII information each year from 15 May 2024, except trade secrets and confidential information | Annex VII(c): waste heat utilisation, water usage and renewable energy, based on EN 50600-4 until a delegated act applies |
| Article 12(4), (5) | Member States "shall encourage" operators of 1 MW or more to follow the Code of Conduct; the Commission to assess the data by 15 May 2025 | Report adopted as COM(2026) 500 final on 21 September 2026; a proposal on minimum performance standards is planned for Q2 2027, consultation until 14 December 2026 ([1918, European Commission, 2026](29_references.md#source-1918)) |
| Article 26(6) | Member States ensure that data centres with a total rated energy input exceeding 1 MW "utilise the waste heat or other waste heat recovery applications unless they can show that it is not technically or economically feasible in accordance with the assessment referred to in paragraph 7" | The addressee is the Member State; "total rated energy input" is not defined and differs from Article 12's IT power |
| Article 26(7)(d), Annex XI | A cost-benefit analysis where such a data centre is newly planned or substantially refurbished, covering technical feasibility, cost-efficiency and "local heat demand, including seasonal variation", connection to a district heating network, and cooling solutions that capture heat "at useful temperature level with minimal ancillary energy inputs" | Annex XI: heat exchangers, heat pumps and heat-to-power on site; industry, agriculture and district heating off site; positive when discounted benefits exceed discounted costs. No price, return, temperature or minimum share |
| Article 26(8)(c), (10) | Member States may exempt "data centres whose waste heat is or will be used in a district heating network or directly for space heating", may set thresholds on available heat, demand or distance, and may exempt individual installations for "imperative reasons of law, ownership or finance" | Exemptions are notified to the Commission |
| Article 26(12) | Member States collect and publish data on the analyses: heat amounts and parameters, operating hours, location | No Member State publication was searched for |
| Article 26(1) | An efficient district heating system uses at least 50 % renewable energy, 50 % waste heat or a mix, from 1 January 2028 (tightening to 2050) | A criterion for what qualifies as efficient, not a duty to take data-centre heat |

The implication is that the Directive makes feasibility the test and the sink the variable. A data centre that cannot show a sink, a temperature or a price has an easy case for infeasibility; one beside a network that wants its heat has a case for reuse, and may be exempted from the analysis once it supplies. The organisational task is to produce the assessment (the artefact below) early enough to design the cooling loop for it.

**Delegated Regulation (EU) 2024/1364** gives the reporting scheme. It applies to data centres with installed IT power of at least 500 kW, with reports due by 15 September 2024, 15 May 2025 and annually after that, and it is in force as of 2026-12-04 ([1915, European Commission, 2024](29_references.md#source-1915)). Annex II asks for the average waste-heat temperature at the heat exchanger at the computer-room boundary. In the first period operators could omit some indicators "for technical reasons" (Article 3(2)), so the 2024 data are incomplete.

**The rating scheme: status unresolved.** On 21 September 2026 the Commission adopted a delegated regulation on a common rating scheme, C(2026) 3472 final, supplementing the Directive and amending Delegated Regulation 2024/1364, and sent it to the Parliament and the Council ([1917, European Commission, 2026](29_references.md#source-1917)). The Commission's page and one law-firm note call it proposed and subject to a two-month scrutiny period; another note says adopted. The book found no publication in the Official Journal, no objection and no entry into force, and treats it as not yet law. If it takes effect as transmitted, labels are due by 15 August 2027 (Article 3(1)) (*expected*, basis: the transmitted text, subject to scrutiny and publication). The label rests on PUE and WUE classes A to G only, with PUE class A at 1.15 or less, C up to 1.35, E up to 1.7 and G above 1.9, and WUE class A at 0.1 or less and G above 1.0 (Annex I). Waste heat appears only as a "waste heat reuse ready" flag, meaning designed or retrofitted to capture and provide heat to external users at the boundary, reported "regardless of the value of E_REUSE"; there is no ERF class. The book's reading follows: a facility could earn class A for PUE and reuse nothing, and a reader who looks to the label for reuse will find readiness. The review date moved from 31 March 2029 in the March draft to 31 December 2028 in the transmitted text.

**Taxonomy.** Annex I section 8.1 of Delegated Regulation (EU) 2021/2139 sets no PUE or ERF threshold for data processing and hosting: the criteria are implementation of all "expected practices" of the EU Code of Conduct, verified by a third party at least every three years, and a refrigerant global warming potential of at most 675 ([1919, European Commission, 2021](29_references.md#source-1919)). Chapter 22 treats the reporting instruments as a whole.

## Sweden, Denmark, Finland and Germany

This section describes national law as of 2026-12-04. Sweden's law is meant where "Swedish" is written. English renderings of Swedish, Danish, Finnish and German text are the book's own and are not official translations.

### Sweden

| Instrument and section | Content | Status |
|---|---|---|
| Fjärrvärmelag (2008:263), 37 § | The district heating company must negotiate access with anyone who wants to sell heat to the network or use the pipes, try to agree, and state its reasons if access is refused ([1960, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1960)) | In force; unchanged since 2008 |
| 2 § and 37 a § | Regulated access applies only to "prima värme på framledningen": heat that at the connection point can be fed into the supply line "without additional heat energy or pump energy having to be supplied"; only for a plant not already or earlier connected; the company may refuse if it shows a risk of harm | In force (Lag 2014:444) |
| 37 b to 37 d §§ | Written proposal on reasonable terms; ten-year agreement; the requester pays the connection investment; the company receives heat in reasonable amounts and pays compensation that "shall correspond to the district heating company's benefit from the heat"; the supervisory authority decides disputes | In force (Lag 2014:444) |
| Lag (2025:570) | Owners or managers of data centres with installed IT power of at least 500 kW report energy performance annually to the Article 12 database (3 §); secrecy and defence exceptions (4 §) ([1961, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1961)) | In force from 1 July 2025; first reports due 15 May 2026 ([1968, Energimyndigheten, 2026](29_references.md#source-1968)) (read through a summary) |
| Prop. 2026/27:20 | Cost-benefit analysis when a data centre above 1 MW installed power is planned or substantially upgraded; a new 4 a § to "use waste heat or take measures to ensure recovery of waste heat" where feasible; no change to 37 to 37 d §§ ([1962, Regeringen, 2026](29_references.md#source-1962)) | Proposal of 2026-11-19, proposed in force 1 April 2027; not adopted |
| Lag (1994:1776) om skatt på energi, 11 kap. 3 § and 9 § | General rate 36.0 öre per kWh; deduction of 9.6 öre per kWh in listed northern municipalities ([1964, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1964)) | In force as amended by Lag (2025:1357); the municipality list and the year of the rate were not checked |

**What follows from the district heating act.** A data centre that sells heat into a network is, on the text, a seller of heat to the network company and not itself a district heating company; the reading is the book's, and no source states it for data centres. The next inference is also the book's: heat at liquid-cooling temperature that needs a pump to reach the supply line is not prima värme, so the seller has the negotiated route of 37 § and not the regulated one. The regulator's finding limits the consequence. In January 2025 Ei reported that "the regulated access under the district heating act is not used" and saw no reason to change the legislation, because third-party access works through negotiation ([1969, Energimarknadsinspektionen, 2025](29_references.md#source-1969)). The report concerns mainly industrial heat. Swedish district heating took about 4.5 TWh of third-party waste heat in 2023, from about 85 companies and mostly from manufacturing; the main barriers are low temperature and weak supplier interest; and data centres "may become" important future sources ([1969, Energimarknadsinspektionen, 2025](29_references.md#source-1969)). The industry statistics for 2024 give 4,748 GWh of recovered industrial waste heat, 8.0 per cent of the energy supplied, and 3,967 GWh from heat pumps, of which 1,179 GWh was electricity ([1971, Energiföretagen Sverige, 2026](29_references.md#source-1971)); data-centre heat is a separate category in neither. No Swedish source examined quantifies data-centre heat delivered to a network.

**What follows from the proposition.** The bill would implement the reuse duty of Article 26(6) narrowly. The government reads it as applying only to data centres that are new or substantially upgraded and have therefore done the analysis, not to all existing data centres above 1 MW, records that the Commission's recommendation reads it more broadly, and notes the "large administrative and financial burden" the broader reading would put on existing ones ([1962, Regeringen, 2026](29_references.md#source-1962)). That is a national choice the Commission could contest. The bill also declines to oblige data centres to share information with district heating companies, despite a request from the industry association and Fortum. Entry into force on 1 April 2027 is *expected* only if the Riksdag adopts the bill as submitted; no decision was found.

**Tax history.** Sweden reduced the energy tax on electricity used in data halls from 1 January 2017 (installed power limit 0.5 MW, widened on 1 January 2018 to 0.1 MW and to electricity used to produce heat and cooling for a data hall), at 0.6 öre per kWh against an ordinary 36.0 then ([1966, Finansdepartementet, 2022](29_references.md#source-1966)). The reduction, with the refund for heat and cooling, was abolished from 1 July 2023, because of the 2022 energy crisis and the need for electricity in other industries ([1965, Skatteverket, 2022](29_references.md#source-1965)) ([1966, Finansdepartementet, 2022](29_references.md#source-1966)). A working paper of Tillväxtanalys estimated the cost of the 2017 to 2023 reduction at no less than SEK 1 billion (gross) and found a low tax elasticity ([1967, Johansson et al., 2023](29_references.md#source-1967)); it does not study heat reuse. The Stockholm case study records that removal of the rebate reduced the incentive for new centres ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)); that is the case study's statement, and the statute was not its source.

### Denmark, Finland and Germany

| Member State | Instrument | Content | Status |
|---|---|---|---|
| Denmark | Energistyrelsen Order no. 1167 of 2 October 2025 ([1973, Energistyrelsen, 2025](29_references.md#source-1973)) | Cost-benefit analysis for data centres above 1 MW nominal energy input when built or substantially renovated; § 6: they "shall use surplus heat or other forms of recovery of surplus heat" unless the analysis shows it is not feasible; exemption where heat is or will be used in a network or on site | In force 11 October 2025 |
| Denmark | Act no. 738 of 20 June 2025 ([1972, Klima- & Energi- og Forsyningsministeriet / Energistyrelsen, 2026](29_references.md#source-1972)) | Repealed the price cap on surplus heat | In force 1 July 2025; an advocacy piece had argued the cap put Fjernvarme Fyn's DKK 400 million investment at risk ([1985, Bang & U. and Bjerre, 2024](29_references.md#source-1985)) (E5) |
| Finland | RP 156/2025 ([1974, Finlands regering, 2025](29_references.md#source-1974)); Tax Administration ([1975, Verohallinto, 2026](29_references.md#source-1975)) | Data-hall electricity moved from tax class II (0.05 cent per kWh) to class I (2.24 cent); heat pumps and boilers feeding district heating stay in class II | Moved on 1 July 2026, per the Tax Administration; the enacting act was not opened |
| Germany | EnEfG § 11(1) ([1976, Bundesministerium der Justiz und für Verbraucherschutz, 2026](29_references.md#source-1976)) | Existing data centres (operational before 1 July 2026): energy consumption effectiveness at most 1.5 from 1 July 2027 and 1.3 from 1 July 2030 | In force; the text as published on 2026-12-04 |
| Germany | EnEfG § 11(2) | New data centres (from 1 July 2026): at most 1.2 and a reuse share to EN 50600-4-6 of at least 10 %, planned 15 % from 1 July 2027 and 20 % from 1 July 2028, as annual averages within two years of commissioning | In force |
| Germany | EnEfG § 11(3) | The reuse requirement lapses if the share falls for reasons outside the operator's responsibility, if a written agreement with a nearby municipality or network operator declares a concrete intention to build the networks within ten years, or if a nearby network operator does not accept within six months an offer of reused energy at cost of production | In force |
| Germany | Drucksache 21/8027 of 2026-09-16 ([1977, Deutscher Bundestag, 2026](29_references.md#source-1977)) ([1978, CMS Deutschland, 2026](29_references.md#source-1978)) | New data centres to get four instead of two years; per a law firm's summary of the cabinet draft, PUE limits for existing data centres rise to 1.6 and 1.4, internal use counts as reuse, and an exemption applies where no reasonable connection exists | Bill, not enacted as far as the book could show |

Denmark has in force what Sweden has proposed, in the wording of the Directive. Germany goes furthest, with numeric shares, and the German design makes the duty exactly as strong as the sink: § 11(3) releases the operator when the network does not take the offer. The statute's term "Energieverbrauchseffektivität" is read here as PUE by reference to the standard, which was not opened.

## Worked example: the heat of a stated facility against the demand of a stated network

*Illustrative. Every input is cited or marked as an assumption. The arithmetic is reproduced by the script in Appendix A.*

| Input | Value | Basis |
|---|---|---|
| IT load | 20 MW average over 8,760 h | Assumption |
| PUE | 1.2, so facility input 24 MW, 210.2 GWh a year | Assumption; the German limit for new data centres, § 11(2) ([1976, Bundesministerium der Justiz und für Verbraucherschutz, 2026](29_references.md#source-1976)) |
| Liquid capture | 80 % of IT heat, 16 MW; the rest leaves as air | Assumption; vendor range 80 to 85 % for a tier without a rear-door exchanger ([1940, Ziegler et al., 2024](29_references.md#source-1940)) |
| Loop return | 40 °C | Assumption; no verified return temperature |
| Heat pump | Lift to 70 °C, COP 4.5 | 70 °C is the Danish average supply ([1949, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1949)); COP rounded down from the catalogue's 4.52 ([1947, Danish Energy Agency, 2026](29_references.md#source-1947)) |
| Network | 300 GWh a year; a smaller one of 100 GWh | Assumption |
| Seasonal shares of demand | Winter, November to March (151 days, 3,624 h) 60 %; shoulder, April, May, September, October (122 days, 2,928 h) 28 %; summer, June to August (92 days, 2,208 h) 12 % | Assumption; no source gives a monthly profile |
| Acceptance cap | Half the network's instantaneous demand | Assumption standing for other plants, must-run units and security of supply |
| Heat price | EUR 24 per MWh | Derived from Stockholm's EUR 190,000 per MW at 8,000 h (assumed) ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921)) |
| Electricity price | EUR 50 and EUR 161 per MWh | The 2019 and 2022 values of the Finnish model ([1945, Hyvönen et al., 2024](29_references.md#source-1945)) |
| Heat pump capital cost | EUR 1.14 million per MW of heat | 0.95 plus 0.19 for piping ([1947, Danish Energy Agency, 2026](29_references.md#source-1947)); excludes connection and exchangers |

**The heat.** The pump delivers Q = 16 × 4.5 / 3.5 = 20.57 MW at 70 °C using W = 20.57 / 4.5 = 4.57 MW of electricity, 22 per cent of the delivered heat. Over a year it could deliver 180.2 GWh with 40.0 GWh of electricity. Heat taken in a period is the smaller of the 20.57 MW offered and half the network's average demand in that period.

| Period | Hours | Demand, 300 GWh network (GWh) | Average demand (MW) | Cap at 50 % (MW) | Heat taken (MW) | Heat taken (GWh) |
|---|---|---|---|---|---|---|
| Winter | 3,624 | 180.0 | 49.7 | 24.8 | 20.57 | 74.6 |
| Shoulder | 2,928 | 84.0 | 28.7 | 14.3 | 14.34 | 42.0 |
| Summer | 2,208 | 36.0 | 16.3 | 8.2 | 8.15 | 18.0 |
| Year | 8,760 | 300.0 | | | | 134.6 |

The 300 GWh network takes 134.6 GWh, 75 per cent of what the pump could deliver; the rest leaves through the cooling plant the hall would have used anyway. Summer is the limit. The 100 GWh network, with the same shape, takes 30.0, 14.0 and 6.0 GWh, 50.0 GWh in all and 28 per cent; a district with no network takes nothing. The same facility reuses 75, 28 or 0 per cent of its heat depending only on the network beside it, which is T4 in numbers.

**What the district gains.** For the 300 GWh network the pump uses 134.6 / 4.5 = 29.9 GWh of electricity and takes 104.7 GWh from the hall's loop. The network produces 134.6 GWh less heat in its own plants and the district uses 29.9 GWh more electricity: each MWh of electricity displaces 4.5 MWh of heat production, where a boiler yields less than 1 MWh of heat per MWh of fuel. Whether that saves primary energy or emissions depends on the displaced plant and the added electricity, and the chapter does not compute it.

**What the facility does not gain.** The hall's electricity is 210.2 GWh with or without the network. A pump behind the meter adds 29.9 GWh, 14 per cent, and the total at the meter rises to 240.1 GWh. Reuse has not lowered the facility's electricity demand; it has raised the combined plant's demand by the pump.

**What the metrics say.**

| Pump placement | E_DC (GWh) | Reused energy (GWh) | PUE | ERF | ERE |
|---|---|---|---|---|---|
| Outside the boundary | 210.2 | 104.7 (heat at the evaporator) | 1.20 | 0.50 | 0.60 |
| Inside the boundary | 240.1 | 134.6 (heat delivered) | 1.37 | 0.56 | 0.60 |

The placement moves PUE from 1.20 to 1.37 and ERF from 0.50 to 0.56 and leaves ERE at 0.60, because ERE nets the reuse against total energy and the pump's electricity enters both terms (the book's arithmetic) from the forms in ([1907, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1907)), ([1909, Ray, 2011](29_references.md#source-1909)) and ([1915, European Commission, 2024](29_references.md#source-1915)). An operator who reports PUE and ERF must say where the pump sits. Against the ERF of 0.50 to 0.56 of this best case, the first EU reporting period observed about 0.02 ([1916, European Commission, 2026](29_references.md#source-1916)) ([1953, European Commission, 2025](29_references.md#source-1953)).

**What it costs and earns.**

| Item (300 GWh network) | Electricity at EUR 50 per MWh | Electricity at EUR 161 per MWh |
|---|---|---|
| Revenue, 134.6 GWh at EUR 24 | EUR 3.23 million | EUR 3.23 million |
| Pump electricity, 29.9 GWh | EUR 1.50 million | EUR 4.81 million |
| Operating margin | EUR 1.73 million | EUR −1.58 million |

Break-even is EUR 24 × 4.5 = EUR 108 per MWh of electricity. The pump needs 1.14 × 20.57 = EUR 23.5 million, before the connection and exchangers, so the undiscounted payback at EUR 50 is 13.6 years against a 25-year life, and at EUR 161 there is none. For the 100 GWh network the margin at EUR 50 is EUR 0.64 million. The figures omit grid charges, taxes and saved cooling energy.

**Sensitivities.** The example is a best case: a flat load, a catalogue COP and a network that cooperates in every season. A COP of 3.7, the Finnish annual value, raises the electricity to 27 per cent of the delivered heat and lowers the break-even to about EUR 89 per MWh. An acceptance cap of 30 per cent cuts the heat taken from 134.6 to 90.0 GWh.

### Artefact: a heat-reuse assessment record

The record keeps the assumptions in version control so that the assessment can be redone when the load, the network or the price changes. It is illustrative; the identifier is an example, not one of the book's reserved ranges. The long version is in Appendix A.

```yaml
record: heat-reuse-assessment
id: example-hra-01
status: illustrative
as_of: 2026-12-04
facility:
  it_load_mw: 20.0            # assumption: annual average
  pue_design: 1.2             # assumption
  boundary_note: "heat pump outside the data-centre boundary"
  liquid_capture_share: 0.80  # assumption; vendor range 0.80-0.85 (source 1940)
  loop_return_c: 40           # assumption; no verified return temperature
heat_pump:
  cop: 4.5                    # assumption; catalogue 4.52 at 70 C (source 1947)
  supply_c: 70                # Danish average supply (source 1949)
  capex_meur_per_mw: 1.14     # 0.95 plus 0.19 piping (source 1947), excl. connection
network:
  demand_gwh_per_year: 300    # assumption
  season_shares: {winter: 0.60, shoulder: 0.28, summer: 0.12}  # assumption
  acceptance_cap_share: 0.50  # assumption
prices:
  heat_eur_per_mwh: 24        # derived from source 1921, 8000 h assumed
  electricity_eur_per_mwh: [50, 161]   # 2019 and 2022 Finnish values, source 1945
results:
  heat_delivered_mw: 20.57
  heat_taken_gwh: 134.6
  heat_pump_electricity_gwh: 29.9
  facility_electricity_gwh: 210.2
  erf_outside: 0.50
  ere: 0.60
  breakeven_electricity_eur_per_mwh: 108
checks:
  - "ERF and PUE reported with the heat pump boundary stated"
  - "Article 26(7)(d) analysis covers seasonal variation and heat pumps"
  - "Contract term compared with the refresh cycle of the racks"
review_trigger:
  - "electricity or heat price moves so that break-even is crossed"
  - "rack generation changes loop return temperature by more than 5 K"
```

### Practical guide: assessing a heat-reuse option before committing

**Purpose.** To decide, before the cooling loop is specified, whether a sink exists at a temperature and price that justify designing for reuse, and to fix the metrics boundary before anyone reports a number.

**Roles.** The facility owner (accountable); the network company's planning contact; the architect who owns the cooling and power design (Chapters 16 and 17); the finance lead; the person who reports under Article 12 and Delegated Regulation 2024/1364 (Chapter 22).

**Steps.**

1. Find the nearest network that could take the heat, with its temperatures by season, yearly demand, summer minimum and distance. If none lies within a distance a pipeline can justify, record "no sink" and stop.
2. Obtain the network company's buying terms in writing: the price formula, the share of demand it will accept, the contract term and who finances the connection. In Sweden request negotiation under 37 § of the district heating act and ask for the reasons if access is declined.
3. Ask the vendor for the facility-water supply and the return at the rack load; treat a figure given only as a supply limit as a limit.
4. Compute the lift, the COP and the electricity share (1 / COP); check against the Danish Energy Agency's catalogue and ask the pump supplier for an annual value.
5. Run the seasonal calculation of the worked example with the network's actual profile and acceptance cap.
6. Compute the break-even electricity price (heat price times COP) and compare it with the contracted electricity price at an optimistic and a stress price.
7. State the boundary of the pump in the reporting record before the first report, and its effect on PUE, ERF and ERE.
8. Compare the contract term and pump life with the rack refresh cycle (T3), and name the return temperature the next generation must reach.
9. Where the facility exceeds 1 MW of total rated energy input and is new or substantially refurbished, file the record as the basis of the Article 26(7)(d) analysis or its national equivalent.

**Defaults, to be adapted to the contract and risk appetite.** Use a stress electricity price at least as high as the highest of the last five years; review the record yearly and at each rack generation; commit no capital to the pump before the buying terms are signed.

**Definition of done.** The record is in version control, every input is cited or marked as an assumption, the pump boundary and break-even price are stated, and the network company has confirmed the terms or the record says "no sink".

## What the evidence supports for T4

This section is the book's own conclusion. T4 has two parts, and the evidence treats them differently.

**Heat is an asset only where there is a sink: supported, at low evidence grades.** Every delivered figure in the record comes from a place with a network that wanted the heat, Stockholm and Mäntsälä. The worked example reuses 75, 28 or 0 per cent of the same facility's heat depending only on the network. Where there is no network, the evidence is a survey of paused projects, a study in which supply exceeds the reachable sinks, and EU reporting of about 2 per cent. The cases are mostly E4 and E5, and the EU reporting, E2, is operator-reported and incomplete.

**Reuse lowers a district's net energy use and does not lower the data centre's electricity demand: supported, with a boundary.** In the example 29.9 GWh of electricity displaces 134.6 GWh of heat production and the hall's 210.2 GWh is unchanged. The first half rests on the physics of the pump and the Danish and Finnish figures (E2); the second rests on the facility boundary, and a reader who reports the combined plant at the meter will see electricity rise. The only evidence the other way is a vendor statement that warmer coolant cuts chiller hours, a cooling-design effect available without reuse.

**What would show T4 wrong.** Reuse at scale documented outside areas with a heat network, for example a later EU reporting period in which Member States with little district heating report high ERF; a metered facility in which saved cooling energy exceeds the pump electricity within one meter boundary; or heat from liquid-cooled halls taken without a pump at network scale, which would remove the added electricity. None was found as of 2026-12-04.

**What is expected.** Labels from 2027 (*expected*, basis: C(2026) 3472 as transmitted); a Commission proposal on minimum performance standards in the second quarter of 2027 (*expected*, basis: its consultation); Sweden's duty from 1 April 2027 (*expected* only if the Riksdag adopts it); data-centre heat to Helsinki and Espoo networks from 2027 (*expected*, operator releases). That the next rack generation changes return temperatures enough to alter any of this is *speculation*; the evidence is a vendor statement that liquid can run up to 45 °C.

### Across the usage modes

The heat a facility offers follows its electrical load, and the load follows the work. The reading is the book's, drawn from the first law of thermodynamics and not from a source on each mode.

| Usage mode | Load the mode implies | Effect on the heat offered |
|---|---|---|
| **Mode 0 Ambient AI** | Many small, mostly interactive requests | Output follows the daily cycle of use |
| **Mode 1 Conversational assistants** | Interactive inference with daytime peaks | Day-shaped output; a facility's weekday peak and a network's winter peaks need not coincide |
| **Mode 2 Embedded workplace assistants** | Inference tied to office hours | As Mode 1, with a weekly rhythm |
| **Mode 3 Agentic work tools** | Longer, bursty sessions | Less predictable, so less can be contracted with confidence |
| **Mode 4 Built AI applications** | Production serving with steady traffic | A flatter base load, the shape a baseload buyer prefers |
| **Mode 5 Autonomous production agents** | Continuous, queue-driven work | Flat output; the mismatch is with the network's seasonal demand, not the facility's load |

A training load (W1 Train) could in principle be moved towards the hours in which a network needs heat; Chapter 18 treats flexibility. The seasonal mismatch lies on the demand side and does not change with the mode.

### Nordvik Region and Hansa Mutual

*Illustrative. Facts follow `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region.** Nordvik has no data centre of its own and runs most workloads on a regional shared-services platform and a public cloud contract. A district heating network run by a municipal company lies within reach of its candidate site; the distance and temperature are set in Chapter 25 and not here. Before the site is chosen Nordvik asks the municipal company for its buying terms and seasonal profile and records the answer as the assessment above. If the facility exceeds 1 MW it plans for the analysis that Proposition 2026/27:20 would require from 1 April 2027 and Article 26(7)(d) already describes; if its IT power is 500 kW or more, whoever owns or manages it reports under Lag (2025:570). The district heating act gives a right to negotiation (37 §), and the regulated route of 37 a § is likely closed to heat that needs a pump, so the negotiated price is the one that matters. Nordvik is a public authority, so buying terms and contract length are procurement questions as well as technical ones, and the result may be "no sink at a price".

**Hansa Mutual.** Hansa's fixed-size inference estate sits in colocation space in Germany. The requirements of § 11 of the EnEfG address the operator, but they shape what Hansa can buy: a facility operational before 1 July 2026 must reach 1.5 from 1 July 2027 and 1.3 from 1 July 2030, and a new one 1.2 and a reuse share of at least 10 per cent rising to 20, unless an exemption of § 11(3) applies; the pending bill would change the figures. For Hansa as a customer this means three questions in the colocation contract: the operator's annual PUE and ERF with the pump boundary stated; its reuse arrangement, or the exemption it relies on; and the clause that governs a change in loop temperature when Hansa's racks change generation. The European database of Article 12(3) is public only at an aggregated level, so a question to a cloud provider is the way to learn its heat arrangements.

## Summary

T4 holds on the evidence of 2026-12-04, with a narrow scope. Heat is an asset only where a network takes it at a suitable temperature through the year. The cases with delivered figures are Stockholm (over 100 GWh in 2022, 1.5 per cent of one operator's customer demand) and Mäntsälä (20 GWh in 2018, 54 per cent of a small town's heat); nearly every other large figure is a design, an announcement or a potential, and the grades are mostly operator-reported (E4 and E5). Reported European reuse was about 2 per cent of the heat generated in 2024, and Danish and German evidence points the same way. The counter-position, that reuse is a marketing device with little system effect, is right about scale and about the potentials quoted for effect, and wrong about places where a network exists.

The second half of T4 also holds. Reuse lowers a district's net heat production, by 134.6 GWh for 29.9 GWh of electricity in the worked example, and leaves the facility's own electricity demand at 210.2 GWh. Heat leaves a liquid-cooled hall below the temperature of nearly every network, so a heat pump is needed and adds about 22 to 27 per cent of the delivered heat as electricity. Where the pump sits decides what PUE and ERF report; ERE does not change with it, and none of the three reports joules per token. The economics turn on the ratio of heat price to electricity price: at EUR 24 per MWh of heat and a COP of 4.5 the break-even electricity price is EUR 108 per MWh, a threshold the Finnish record crossed between 2019 and 2022.

The rules tell the same story. The Directive makes feasibility the test; Denmark has the duty in force, Germany sets reuse shares that lapse where no network accepts the heat, and Sweden has a reporting duty and a proposal. The rating scheme, if it takes effect as transmitted, will grade PUE and WUE and flag readiness, which is not reuse. For the red thread, reuse concerns **L4 Facility** and **L5 Energy**: it is one of the few ways in which the building returns something to the heat system, and it does not move the **binding constraint**, which is the electricity the facility still has to receive in full. It touches T3 through contracts that outlast the racks. Chapter 20 turns from the building and its energy to the supply chain that delivers the chips for it.

## Sources

1. **ISO/IEC (2026).** *Information technology: Data centres key performance indicators, Part 2: Power usage effectiveness (PUE)* (ISO/IEC 30134-2:2026). ([1901, ISO/IEC, 2026](29_references.md#source-1901))
2. **ISO/IEC (2022).** *Part 9: Water usage effectiveness (WUE)* (ISO/IEC 30134-9:2022). ([1902, ISO/IEC, 2022](29_references.md#source-1902))
3. **ISO/IEC (2022).** *Part 8: Carbon usage effectiveness (CUE)* (ISO/IEC 30134-8:2022). ([1903, ISO/IEC, 2022](29_references.md#source-1903))
4. **ISO/IEC (2017).** *Part 5: IT Equipment Utilization for servers (ITEUsv)* (ISO/IEC 30134-5:2017). ([1904, ISO/IEC, 2017](29_references.md#source-1904))
5. **ISO/IEC (2017).** *Part 4: IT Equipment Energy Efficiency for servers (ITEEsv)* (ISO/IEC 30134-4:2017). ([1905, ISO/IEC, 2017](29_references.md#source-1905))
6. **CENELEC (2020).** *Part 4-6: Energy Reuse Factor* (EN 50600-4-6:2020). ([1906, CENELEC, 2020](29_references.md#source-1906))
7. **US EPA ENERGY STAR, US DOE, The Green Grid and others (2011).** *Recommendations for Measuring and Reporting Overall Data Center Efficiency, Version 2.* ([1907, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1907))
8. **Data Center Knowledge (2012).** *Green Grid harmonizes metrics on green energy, reuse.* ([1908, Data Center Knowledge, 2012](29_references.md#source-1908))
9. **Ray, P. P. (2011).** *The Green Grid saga: a green initiative to data centers: a review.* ([1909, Ray, 2011](29_references.md#source-1909))
10. **Patterson, M. K. et al. (2013).** *TUE, a new energy-efficiency metric applied at ORNL's Jaguar.* ([1910, Patterson et al., 2013](29_references.md#source-1910))
11. **Falsafi, B. (2025).** *To measure is to know: breaking down datacenter power consumption.* ([1911, Falsafi, 2025](29_references.md#source-1911))
12. **Uptime Institute (2026).** *Global Data Center Survey 2026.* ([1912, Uptime Institute, 2026](29_references.md#source-1912))
13. **Uptime Institute (2025).** *Global Data Center Survey 2025.* ([1913, Uptime Institute, 2025](29_references.md#source-1913))
14. **European Parliament and Council (2023).** *Directive (EU) 2023/1791 on energy efficiency (recast).* ([1914, European Union, 2023](29_references.md#source-1914))
15. **European Commission (2024).** *Delegated Regulation (EU) 2024/1364.* ([1915, European Commission, 2024](29_references.md#source-1915))
16. **European Commission (2026).** *Report on the energy efficiency of data centres in the EU, COM(2026) 500 final.* ([1916, European Commission, 2026](29_references.md#source-1916))
17. **European Commission (2026).** *Delegated Regulation on a common Union rating scheme for data centres, C(2026) 3472 final.* ([1917, European Commission, 2026](29_references.md#source-1917))
18. **European Commission, DG Energy (2026).** *Energy performance of data centres.* ([1918, European Commission, 2026](29_references.md#source-1918))
19. **European Commission (2021).** *Delegated Regulation (EU) 2021/2139.* ([1919, European Commission, 2021](29_references.md#source-1919))
20. **Stockholm Exergi (n.d.).** *Heat recovery.* ([1920, Stockholm Exergi (n.d.), n.d.](29_references.md#source-1920))
21. **Covenant of Mayors for Climate and Energy (2023).** *Stockholm, Sverige: Värmeåtervinning från datahallar.* ([1921, Covenant of Mayors for Climate and Energy & European Commission, 2023](29_references.md#source-1921))
22. **European Commission, Smart Cities Marketplace (n.d.).** *Open District Heating, Stockholm, Sweden.* ([1922, European Commission, n.d.](29_references.md#source-1922))
23. **Fortum (2026).** *Fortum has started heat production at two large data centre sites in Finland.* ([1923, Fortum, 2026](29_references.md#source-1923))
24. **City of Espoo (2024).** *Using waste heat from a new data center to cover 40% of Espoo's district heating needs.* ([1924, City of Espoo, 2024](29_references.md#source-1924))
25. **Helen (n.d.).** *Heat recovery service for data centers.* ([1925, Helen (n.d.), n.d.](29_references.md#source-1925))
26. **Telia Finland (2024).** *Telia Helsinki Data Center serves as a radiator for thousands of homes.* ([1926, Telia Finland, 2024](29_references.md#source-1926))
27. **Helen (2026).** *Helen hyödyntää uuden datakeskuksen hukkalämpöä Helsingin kaukolämmössä.* ([1927, Helen, 2026](29_references.md#source-1927))
28. **Ramboll (n.d.).** *Meta: surplus heat to district heating.* ([1928, Ramboll (n.d.), n.d.](29_references.md#source-1928))
29. **Meta (2018).** *Odense data center.* ([1929, Meta, 2018](29_references.md#source-1929))
30. **Mainova AG (2024).** *Klimafreundliche Abwärme aus Rechenzentrum heizt künftig über 600 Haushalte in Hattersheim.* ([1930, Mainova AG, 2024](29_references.md#source-1930))
31. **South Dublin County Council (n.d.).** *Tallaght District Heating Network and Energy Centre officially opened.* ([1931, South Dublin County Council (n.d.), n.d.](29_references.md#source-1931))
32. **Sitra (n.d.).** *District heating from data centre waste heat: Mäntsälä.* ([1932, Sitra (n.d.), n.d.](29_references.md#source-1932))
33. **Google (2024).** *Our first offsite heat recovery project lands in Finland.* ([1933, Google, 2024](29_references.md#source-1933))
34. **Clean Energy Wire (2024).** *Plans to use waste heat from German data centres on hold due to lack of demand, survey.* ([1934, Clean Energy Wire, 2024](29_references.md#source-1934))
35. **Caverion (n.d.).** *Caverion to deliver a 30 MW heat pump plant in Kajaani, Finland.* ([1935, Caverion via Datacenter-Forum (n.d.), n.d.](29_references.md#source-1935))
36. **Green Mountain (2026).** *Green Mountain and Hima Seafood launch groundbreaking heat reuse project.* ([1936, Green Mountain, 2026](29_references.md#source-1936))
37. **Ingeniøren (2022).** *Overskudsvarme fra datacentre bidrager med under en procent af fjernvarmen.* ([1937, Ingeniøren, 2022](29_references.md#source-1937))
38. **Ingeniøren (n.d.).** *Fyrer stadig gråspurvene: meget få datacentre udnytter overskudsvarmen.* ([1938, Ingeniøren (n.d. & 17 August; year not shown), n.d.](29_references.md#source-1938))
39. **TechRadar (2026).** *Finally, some good usage: this Danish data center is providing heat to power thousands of household radiators.* ([1939, TechRadar, 2026](29_references.md#source-1939))
40. **Ziegler, M. et al. (2024).** *Lenovo Neptune Direct Water-Cooling Standards (LP2018).* ([1940, Ziegler et al., 2024](29_references.md#source-1940))
41. **Upsite Technologies (n.d.).** *What You Need to Know About ASHRAE's Fifth Edition of Thermal Guidelines.* ([1941, Upsite Technologies (undated; publisher inferred from the domain & date not shown on the page), n.d.](29_references.md#source-1941))
42. **Parker, J. (2026).** *Hotter Than a Hot Tub: The 45°C Breakthrough to Cool AI's Biggest Machines.* ([1942, Parker, 2026](29_references.md#source-1942))
43. **Martucci, B. (2026).** *No chillers needed for Vera Rubin server racks: Nvidia CEO.* ([1943, Martucci, 2026](29_references.md#source-1943))
44. **Haddon, J. (2026).** *What does NVIDIA Rubin really mean for data centre cooling?* ([1944, Haddon, 2026](29_references.md#source-1944))
45. **Hyvönen, J. et al. (2024).** *Potential of solar photovoltaics and waste heat utilization in cold climate data centers.* ([1945, Hyvönen et al., 2024](29_references.md#source-1945))
46. **Wahlroos, M. et al. (2018).** *Future views on waste heat utilization: Case of data centers in Northern Europe.* ([1946, Wahlroos et al., 2018](29_references.md#source-1946))
47. **Danish Energy Agency (2026).** *Technology Data for Industrial Process Heat.* ([1947, Danish Energy Agency, 2026](29_references.md#source-1947))
48. **Lund, H. et al. (2018).** *The status of 4th generation district heating: Research and results.* ([1948, Lund et al., 2018](29_references.md#source-1948))
49. **Ramboll for the Danish Energy Agency (2023).** *How to create compliance in the district heating system when lowering the district heating grid temperature.* ([1949, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1949))
50. **B E T Consulting GmbH (2026).** *Abwärmenutzung aus Rechenzentren im Rheinischen Revier: Ergebnisbericht der Studie.* ([1952, B E T Consulting GmbH, 2026](29_references.md#source-1952))
51. **European Commission, DG Energy (2025).** *Assessment of the energy performance and sustainability of data centres in EU: First technical report.* ([1953, European Commission, 2025](29_references.md#source-1953))
52. **RISE for the Swedish Energy Agency (2023).** *Energianvändning i datacenter och digitala system.* ([1954, RISE Research Institutes of Sweden for the Swedish Energy Agency, 2023](29_references.md#source-1954))
53. **Energiföretagen Sverige (2025).** *Energiåret 2024.* ([1955, Energiföretagen Sverige, 2025](29_references.md#source-1955))
54. **Sveriges riksdag (2026).** *Fjärrvärmelag (2008:263).* ([1960, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1960))
55. **Sveriges riksdag (2026).** *Lag (2025:570) om offentliggörande av information om datacenters energiprestanda.* ([1961, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1961))
56. **Regeringen (2026).** *Energieffektivitet i företag och i fjärrvärme- och fjärrkylesektorn, Proposition 2026/27:20.* ([1962, Regeringen, 2026](29_references.md#source-1962))
57. **Sveriges riksdag (2026).** *Lag (1994:1776) om skatt på energi.* ([1964, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1964))
58. **Skatteverket (2022).** *Slopad skattenedsättning för datorhallar.* ([1965, Skatteverket, 2022](29_references.md#source-1965))
59. **Finansdepartementet (2022).** *Avskaffad avfallsförbränningsskatt och slopad energiskattenedsättning för datorhallar, Fi2022/02588.* ([1966, Finansdepartementet, 2022](29_references.md#source-1966))
60. **Johansson, P.-O., Kriström, B. and Falck, S. (2023).** *Sammanfattning av Working Paper WP2023:04.* ([1967, Johansson et al., 2023](29_references.md#source-1967))
61. **Energimyndigheten (2026).** *Data centre energy performance reporting.* ([1968, Energimyndigheten, 2026](29_references.md#source-1968))
62. **Energimarknadsinspektionen (2025).** *Informationsåtgärder för kundskydd och analys av tredjepartstillträde på fjärrvärmemarknaden, Ei R2025:05.* ([1969, Energimarknadsinspektionen, 2025](29_references.md#source-1969))
63. **Energiföretagen Sverige (2026).** *Energiåret 2024* (statistics deck). ([1971, Energiföretagen Sverige, 2026](29_references.md#source-1971))
64. **Klima-, Energi- og Forsyningsministeriet (2026).** *Bekendtgørelse af lov om varmeforsyning.* ([1972, Klima- & Energi- og Forsyningsministeriet / Energistyrelsen, 2026](29_references.md#source-1972))
65. **Energistyrelsen (2025).** *Bekendtgørelse nr. 1167 om cost-benefit-analyser for industrianlæg, servicefaciliteter og datacentre.* ([1973, Energistyrelsen, 2025](29_references.md#source-1973))
66. **Finlands regering (2025).** *Regeringens proposition RP 156/2025 rd.* ([1974, Finlands regering, 2025](29_references.md#source-1974))
67. **Verohallinto (2026).** *Sähkövero.* ([1975, Verohallinto, 2026](29_references.md#source-1975))
68. **Bundesministerium der Justiz und für Verbraucherschutz (2026).** *Energieeffizienzgesetz, § 11 Klimaneutrale Rechenzentren.* ([1976, Bundesministerium der Justiz und für Verbraucherschutz, 2026](29_references.md#source-1976))
69. **Deutscher Bundestag (2026).** *Gesetz zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie, Drucksache 21/8027.* ([1977, Deutscher Bundestag, 2026](29_references.md#source-1977))
70. **CMS Deutschland (2026).** *EnEfG-Novelle bringt Entlastung für Rechenzentren.* ([1978, CMS Deutschland, 2026](29_references.md#source-1978))
71. **European Commission (2026).** *Making data centres energy efficient thanks to a new EU rating system.* ([1979, European Commission, 2026](29_references.md#source-1979))
72. **Helen (2022).** *Helen and Elisa to heat homes in Helsinki with waste heat from a data centre.* ([1980, Helen, 2022](29_references.md#source-1980))
73. **Zeitung für kommunale Wirtschaft (2021).** *Abwärme aus Rechenzentren versorgt Frankfurter Wohnquartier Westville.* ([1981, Zeitung für kommunale Wirtschaft, 2021](29_references.md#source-1981))
74. **Datacenter-Forum (2025).** *Borealis and Loiste sign waste heat reuse agreement in Kajaani, Finland.* ([1982, Datacenter-Forum, 2025](29_references.md#source-1982))
75. **CSC (2026).** *CSC and Loiste advance utilisation of data center waste heat in Kajaani, Finland.* ([1983, CSC, 2026](29_references.md#source-1983))
76. **Alfa Laval (2026).** *Waste heat from Odense data center to warm local community.* ([1984, Alfa Laval, 2026](29_references.md#source-1984))
77. **Bang, U. and Bjerre, K. (2024).** *Overskudsvarme er en lavthængende frugt for den grønne omstilling.* ([1985, Bang & U. and Bjerre, 2024](29_references.md#source-1985))
78. **European Commission, Smart Cities Marketplace (2023).** *Excess heat from data centre, Val d'Europe, France.* ([1988, European Commission, 2023](29_references.md#source-1988))
