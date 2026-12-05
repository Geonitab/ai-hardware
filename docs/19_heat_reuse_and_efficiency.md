# Heat reuse and efficiency: PUE, ERE and district heating {#heat-reuse-and-efficiency}

In steady state almost all the electricity that enters a data hall leaves it as heat (the first law of thermodynamics, the book's physics and not a sourced finding). That makes the facility (**L4 Facility**) a heat source as large as its electrical input, and the electricity that feeds it (**L5 Energy**) the energy bill behind that heat. This chapter asks how the metrics count the heat, at what temperature it can leave a liquid-cooled hall, what lifting it costs, what the documented cases delivered and only planned, and what European and Swedish rules oblige. It concerns the **binding constraint** in its facility form and joules per token at the wall and at the meter, because the boundary at which reuse is counted decides whether a heat pump's electricity appears in the ledger. It tests **T4**, which the book's thesis words as: heat is an asset only where there is a sink, and reuse lowers the net energy use of a district without lowering the data centre's own electricity demand. The chapter reads it in three parts: (1) heat is an asset only where there is a sink; (2) reuse reduces the heat a district's plants must produce; and (3) reuse is not shown to lower the data centre's own electricity demand, while a heat pump adds electricity at the meter. It departs from the thesis wording twice. The thesis says "net energy use"; the chapter tests only the heat the district's plants must produce, because the district also uses more electricity and the primary-energy balance is open. And where the thesis says reuse does not lower the facility's demand, the evidence can show only that a lowering is not shown, a weaker claim. It touches **T3**, which the book words as: "Buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip." The annual cadence is a vendor statement of intent ([965, NVIDIA, 2025](29_references.md#source-965)) and the accounting life is CoreWeave's filed six years, five before 2023 ([956, CoreWeave Inc, 2026](29_references.md#source-956)); Chapter 17 sets out both. Heat contracts of ten to fifteen years and heat pumps with a 25-year life belong to the slow side of that sentence, and this chapter tests T3 only in that contract-length sense.

*Research question: Under what conditions does reusing the heat of an AI data centre reduce the heat a district's plants must produce, and what does reuse do to the electricity the facility and the combined plant draw and to the metrics that report it?*

*Answer in brief: (1) A sink is needed: consistent with the cases, not tested by them. (2) Reuse reduces the heat a district's plants must produce: consistent, on one delivered case (Stockholm, E4, a relayed figure with no metered data and no check that the heat displaced plant output); primary energy and emissions are open and not computed, so "net energy use" stays open. (3) The data centre's own electricity demand: open, not tested; reuse is not shown to lower it, a weaker claim than the thesis makes. Heat entering a network at 70 °C or above needs a heat pump, which adds 22 to 27 per cent of the delivered heat as electricity at the meter, and a cooling-side saving is unmeasured. EU reporting shows about 2 per cent of heat reused. T4 as stated is open; T3 is consistent in the contract-length sense and not tested. The scope is narrow and the evidence thin.*

![The heat chain from chip to network, with the temperatures at which heat can move and the electricity a heat pump adds](images/diagram_19_heat_reuse.png)

*Figure 19.1: Illustrative heat chain of a liquid-cooled facility. Temperatures are the ranges reported in this chapter's sources (vendor-stated, consultant-estimated or national averages), not measurements of one site. Source: the chapter's tables, with sources 852, 1076, 1077, 1078, 1079 and 1080.*

## Seven propositions

The chapter argues seven propositions, each supported below at the evidence grade of its sources (E1 to E5, Chapter 2).

1. **No efficiency metric reports joules per token.** PUE can rise when IT becomes more efficient, and the ISO/IEC 30134 catalogue entries show no server indicator stated to cover accelerators.<!-- ledger: C19-A01, A04, A07, A08, A12, A13, A14, A15 -->
2. **Reuse outside the boundary leaves PUE unchanged and lowers ERE.**<!-- ledger: C19-A02, A09, A10, A11, A33, A34, C30 -->
3. **Heat entering a network at 70 °C or above needs a heat pump, which adds 22 to 27 per cent of the delivered heat as electricity.**<!-- ledger: C19-C03, C04, C05, C09, C10, C11, C12, C13, C15 to C20 -->
4. **Delivered figures are few and planned figures are many.** Stockholm (2022) and Telia in Helsinki (from 2023) are reported as delivered by network companies or operators; a Sitra page of 2019 reports Mäntsälä (2018); most large figures elsewhere are designs, schedules or potentials.<!-- ledger: C19-B01 to B35, C27, C28 -->
5. **The economics turn on the ratio of heat price to electricity price.** At an assumed EUR 24 to 29 per MWh of heat (derived from one Stockholm payment) and a COP of 4.5, electricity dearer than EUR 108 to 131 per MWh makes reuse a loss.<!-- ledger: C19-B01, B04, B07, B20, B25, C18, C21, C23, C25, D28 -->
6. **Seasonality, distance and the pump's cost limit what a network takes.** EU reporting shows about 2 per cent reused; German evidence points the same way.<!-- ledger: C19-A20, B27, B29, C29, C31, C33, C34 -->
7. **The law makes reuse conditional on feasibility and on a sink.** The Directive, the Danish order and the German statute give way where no network takes the heat; no Swedish duty was found in force.<!-- ledger: C19-A21 to A29, A32 to A39, D01 to D06, D08, D12 to D16, D18 to D20, D22 to D29, D31 to D36 -->

## What the metrics count, and what they hide

| Metric | Definition | Boundary or note | Source |
|---|---|---|---|
| PUE | Total data-centre energy over IT energy, E_DC / E_IT | E_DC at the input before the supply transfer switchgear; E_IT at the UPS outputs, so on the chapter's reading fans and conversion losses inside servers stay in E_IT | ([1053, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1053)) ([885, European Commission, 2024](29_references.md#source-885)); ISO/IEC 30134-2:2026 ([1048, ISO/IEC, 2026](29_references.md#source-1048)) |
| WUE | Water input over IT energy, W_IN / E_IT | Water measured to EN 50600-4-9; ISO/IEC 30134-9:2022 | ([862, ISO/IEC, 2022](29_references.md#source-862)) ([885, European Commission, 2024](29_references.md#source-885)) |
| CUE | Annual CO2 emissions over IT energy | ISO/IEC 30134-8:2022; emission-factor basis not shown in the sample pages; not in the EU reporting set | ([1049, ISO/IEC, 2022](29_references.md#source-1049)) |
| REF | Renewable energy over total, E_RES-TOT / E_DC | EU reporting indicator | ([885, European Commission, 2024](29_references.md#source-885)) |
| ERF | Reused energy over total, E_REUSE / E_DC | E_REUSE measured where heat is handed off outside the boundary, with any part reused to cool the data centre itself subtracted (Delegated Regulation 2024/1364, Annex II); EN 50600-4-6:2020; the 2012 harmonisation defined ERF as the share of energy exported for reuse, 0.0 to 1.0 (trade press) | ([885, European Commission, 2024](29_references.md#source-885)) ([1052, CENELEC, 2020](29_references.md#source-1052)) ([1054, Data Center Knowledge, 2012](29_references.md#source-1054)) |
| ERE | (1 − ERF) × PUE; equals PUE when nothing is reused | Green Grid metric, as restated in a secondary review; not in the EU reporting set | ([1055, Ray, 2010](29_references.md#source-1055)) |
| ITUE, TUE | Losses inside IT equipment; TUE = ITUE × PUE | Proposed for one supercomputer, measured in January 2011 | ([1056, Patterson et al., 2013](29_references.md#source-1056)) |

The chapter read the scope and foreword of ISO/IEC 30134-2 (second edition, January 2026) and not its equations; the ratio comes from the 2011 recommendations of the US agencies and The Green Grid and from Annex III of Delegated Regulation (EU) 2024/1364. The series "does not specify limits or targets for any KPI" ([1048, ISO/IEC, 2026](29_references.md#source-1048)). Two catalogue summaries of EN 50600-4-6 disagree on whether ERF reflects the efficiency of the reuse process; the conflict is not resolved here ([1052, CENELEC, 2020](29_references.md#source-1052)).

### What reuse does to each metric

The 2011 recommendations already stated that heat handed to a user outside the boundary leaves PUE unchanged ("the PUE of the data center is not affected"), while reuse inside it, such as warming a battery space, lowers PUE ([1053, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1053)). Reuse outside the boundary therefore leaves PUE where it was and lowers ERE, and the European scheme reports ERF, not ERE. ERE falls with reuse and says nothing about the meter.

### Why PUE hides IT-side improvements

PUE is a ratio of overhead to IT. A hall with 10 MW of IT load and 2 MW of overhead has a PUE of 1.20. If a refresh does the same work with 8 MW of IT and the overhead stays at 2 MW, the PUE is 1.25 while the hall uses 10 MW instead of 12 (illustrative arithmetic). Patterson and colleagues state the peer-reviewed form of the point: PUE "is an infrastructure measure, to trend changes in the infrastructure over time, not to trend changes in the IT equipment" ([1056, Patterson et al., 2013](29_references.md#source-1056)). Their case is one supercomputer with vendor-estimated conversion efficiency.

The Uptime Institute says that IT energy efficiency, water use and temperature trade-offs are outside the scope of PUE ([835, Uptime Institute, 2026](29_references.md#source-835)). For AI hardware the gap is wider: the ISO catalogue entry for ITEUsv (server utilisation) says servers whose computation is mostly done by accelerators are out of scope ([1050, ISO/IEC, 2017](29_references.md#source-1050)), and the entry for ITEEsv does not say whether accelerators are covered ([1051, ISO/IEC, 2017](29_references.md#source-1051)). Both entries were read on the ISO committee pages, not in the standards. No source examined measures how much IT-side improvement PUE masks in AI facilities, so the chapter states no magnitude.

### Measured levels

In the first reporting period under the Delegated Regulation (2024) the average reported PUE of EU data centres was 1.3625, weighted by each facility's total energy, from 681 facilities whose PUE was "deemed reliable"; national averages ran from 1.15 to 1.66. The reporting is incomplete: 770 data centres reported, about 36 per cent of the Commission's estimate of the obligated population, and six Member States reported none ([977, European Commission, 2026](29_references.md#source-977)).

## Where heat leaves a liquid-cooled facility

Reuse needs a temperature at which heat can be handed off, set against what the network wants. Coolant temperatures belong to Chapter 16; the table keeps only what decides the lift.

| What | Temperature | Grade and limitation |
|---|---|---|
| EU data centres, first reporting period | Waste heat average 24 °C, median 23 °C ([1081, European Commission, 2025](29_references.md#source-1081)) | E2; self-reported; 74.5 per cent valid answers; the report does not describe the cooling mix |
| Air-side cooling, literature | Typically 25 to 50 °C ([1077, Hyvönen et al., 2024](29_references.md#source-1077)) | E2; introductory statement citing another source |
| Lenovo Neptune tiers | Facility water supply 40 to 45 °C (top tier), 27 to 32 °C (middle tier) ([1076, Ziegler et al., 2024](29_references.md#source-1076)) | E3; one vendor, 2024 |
| NVIDIA Rubin | Liquid "up to 45 °C" ([852, Parker, 2026](29_references.md#source-852)) | E4; blog; supply or loop inlet not stated |
| Water-cooled data centres, German consultant | Usable heat about 35 to 60 °C ([1080, B E T Consulting GmbH, 2026](29_references.md#source-1080)) | E5; consultancy report |
| Danish networks, average | 70 °C supply, 40 °C return, winter 2016 ([1079, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1079)) | E2; Denmark only |
| Finnish network, Espoo model | 75 to 120 °C supply by outdoor temperature ([1077, Hyvönen et al., 2024](29_references.md#source-1077)) | E2; model description |
| Helsinki (Helen, Telia) | Helen buys heat at about 85 °C ([1062, Helen, n.d.](29_references.md#source-1062)); Telia's outgoing district water is about 80 to 85 °C and its pumps take about 30 °C return water from the cooling cycle ([1063, Telia Finland, 2024](29_references.md#source-1063)) | E4; operators; the 30 °C is the pump's source side, not the network return, which is not given |

The share of power captured by the liquid is a design target: Lenovo gives 95 to 100 per cent for its top tier, 80 to 85 per cent for its middle tier without a rear-door heat exchanger, and 70 per cent for CPU-only cold plates ([1076, Ziegler et al., 2024](29_references.md#source-1076)) (E3); the remainder leaves as warm air.

The vendor figures are supply temperatures, the cold side. The heat a district receives leaves at the return, which exceeds the supply by the temperature rise of the loop, and no source verified for this chapter gives a return temperature for a direct-to-chip system. The premise of proposition 3 therefore rests on the networks' temperatures and on the German consultant's 35 to 60 °C (E5), not on a measured return. The consultant says sinks needing at most 50 °C can take water-cooled heat directly, and that heat from 60 °C water still needs a pump for a network ([1080, B E T Consulting GmbH, 2026](29_references.md#source-1080)). Direct use at scale outside such sinks is not documented in this chapter's cases, and finding it would weaken proposition 3.

## Heat pumps: what lifting the heat costs

A heat pump moves heat from a lower to a higher temperature using electricity. Its coefficient of performance (COP) is the heat delivered divided by the electricity used, and it falls as the lift rises. The Danish Energy Agency's catalogue gives planning values for a 3 MW heat pump with a source at 30 to 20 °C: COP 5.33 for a supply of 60 °C (lift 40 K), 4.52 for 70 °C (50 K) and 3.95 for 80 °C (60 K), from 40 to 60 per cent of the Lorenz efficiency ([1078, Danish Energy Agency, 2026](29_references.md#source-1078)). These are for industrial excess heat at 30 °C; a warmer source gives a higher COP.

For heat Q delivered at COP c, the electricity is Q / c and the heat taken from the source is Q × (1 − 1/c). At 4.52 the electricity is 22 per cent of the delivered heat and at 3.95 it is 25 per cent (the chapter's arithmetic). A modelled 25 MW air-cooled data centre in Helsinki, with a design COP of 4.1, recovers 148.7 GWh of waste heat a year, delivers 204.5 GWh and needs 55.8 GWh of added electricity ([1077, Hyvönen et al., 2024](29_references.md#source-1077)); the implied annual COP is 3.7, so the electricity is 27 per cent of the delivered heat and about 25 per cent of the data centre's own consumption (derived from Table 7, which counts 67 per cent of consumption as recoverable; one model). The catalogue gives EUR 0.95 million per MW of heat pump plus EUR 0.19 million for piping and a 25-year life, and excludes the connection and the data-centre-side exchangers ([1078, Danish Energy Agency, 2026](29_references.md#source-1078)).

The electricity matters to the metrics as well as the accounts. The token ledger states joules per token at a boundary (Chapter 2): the system at the wall, the facility at the facility meter, the grid at the meter. A pump on the site's side of the grid connection adds its electricity at the grid meter and, if outside the facility boundary, not at the facility meter and not at the system's wall. The German statute excludes the electricity of plant that only upgrades waste heat from the efficiency calculation of EnEfG § 11(2) ([946, Bundesrepublik Deutschland, 2023](29_references.md#source-946)); the EU text measures reuse "at the point where the energy provided is handed off" ([885, European Commission, 2024](29_references.md#source-885)), and no primary document opened for this chapter says whether a pump outside that point counts anywhere.

Warmer coolant may save cooling electricity: an NVIDIA engineer says chillers might be needed for about 1 per cent of the year in some climates ([852, Parker, 2026](29_references.md#source-852)) (climate unstated), and Telia reports cooling savings ([1063, Telia Finland, 2024](29_references.md#source-1063)). No independent measurement of the net of saved cooling electricity and added pump electricity was found, so the sign of the net is not established.

## District heating networks and the documented cases

The table gives the cases the ledger could document, as of 2026-12-04. *Delivered* means a past-period figure reported by the operator or network company (Stockholm, Telia); *reported* means a past-period figure without a named operator source (Mäntsälä); *scheduled* means a start date given by the source, whose delivery was not verified; *planned* means a design value; *could* means a potential stated in an agreement or release. Almost every figure comes from an operator, a supplier or a municipality (E4); a few from a public body or the press. No peer-reviewed evaluation of measured delivery for Stockholm, Helsinki or Odense was found. Rjukan is a direct-use counterexample (aquaculture); the Val d'Europe page names no heat pump.

| Site (as of) | Scale | Status | Commercial model | Source, grade | Limitation |
|---|---|---|---|---|---|
| Stockholm, Open District Heating (2022) | 20 suppliers; over 100 GWh; 1.5 % of Exergi's customer demand | Delivered, per Exergi's account | Data centres finance heat pumps; Exergi finances the connection and the data centres repay it monthly over 15 years; Exergi pays about EUR 190,000 per MW of delivered heat per year | ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)), E4 (EU case study relaying Exergi's figures) | All suppliers, mainly data halls; heat basis not stated; Exergi's page gives 11,000 apartments, the case study 30,000 |
| Stockholm, Bahnhof Thule (design) | About 1.6 MW heat at about 68 °C from about 1.2 MW cooling; COP 3.0 | Design values | Bahnhof EUR 0.53 million; network owner EUR 0.26 million | ([1059, European Commission, n.d.](29_references.md#source-1059)), E3 | The stated values do not reconcile (1.6 MW at COP 3.0 implies 0.53 MW of electricity and 1.07 MW of source heat, not 1.2 MW); COP stated, not measured |
| Mäntsälä, Finland (2018) | 15 MW data centre; 20 GWh, 54 % of the town's heat | Reported on a Sitra page published 18 October 2019 (archived) | Not stated; heat price cut 11 % | ([1069, Sitra, 2019](29_references.md#source-1069)), E5 | Figures not attributed to a named operator or measurement; operator not named; other sources give 75 MW (not verified) |
| Helsinki, Telia (from spring 2023) | About 7,000 homes or offices; Telia says as much as 60 % of the heat can be reused (goal about 80 %) | Delivered, per operator (no MW or GWh) | Helen buys the heat; Telia reports lower electricity tax and cooling savings | ([1063, Telia Finland, 2024](29_references.md#source-1063)), E4; Helen's page: consumed by 14,000 two-room apartments, expected 28,000 ([1062, Helen, n.d.](29_references.md#source-1062)), E4 | Offices and homes mixed; no MW or GWh; the 60 % is a stated capability, not a measured share, with no boundary |
| Helsinki, Elisa (agreement 2022-08-10) | Up to 1,000 one-bedroom flats | Could | Not disclosed | ([1092, Helen, 2022](29_references.md#source-1092)), E4 | Upper bound; no delivery data |
| Helsinki, OnZero (agreement 2026-08-31) | More than 500,000 MWh a year, about 70,000 flats | Planned; recovery scheduled for 2027 | Not disclosed | ([1064, Helen, 2026](29_references.md#source-1064)), E4 | Potential output; no MW |
| Espoo and Kirkkonummi (Microsoft sites, Fortum) | Heat pumps (72 water-to-water units up to 180 MW heat; 40 air-to-water units), 200 MW electric boilers, 800 MWh storage, about EUR 225 million; about 40 % of 2 TWh expected | Plant started 2026-05-06; data-centre heat scheduled in phases from 2027 | Not disclosed | ([1060, Fortum, 2026](29_references.md#source-1060)), E4; ([1061, City of Espoo, 2024](29_references.md#source-1061)), E4 | The plant also holds boilers and air-to-water pumps, so it does not measure reuse; Espoo's and Fortum's 40 % refer to different areas |
| Kajaani, Finland | Heat pump plant over 30 MW (12 MW in 2026, 18 MW in 2027); over 80 % of regional demand expected | Planned; agreements with Borealis (reported 2025) and CSC (2026) | Not disclosed | ([1072, Caverion, n.d.](29_references.md#source-1072)), E3; ([1094, Datacenter-Forum, 2025](29_references.md#source-1094)) ([1095, CSC, 2026](29_references.md#source-1095)), E4 | Supplier release; covers all Kajaani data centres; start of first modules not verified |
| Hamina, Finland (Google) | 80 % of the network's annual heat demand expected from 2025 | Scheduled for 2025; operation not verified | Google supplies the heat free; the network pays a nominal EUR 1 plus VAT a year | ([1070, Google, 2024](29_references.md#source-1070)), E4 | No MW, GWh or homes |
| Odense, Denmark (Meta, Fjernvarme Fyn) | About 45 MW; 215,000 MWh (Ramboll), 100,000 MWh (Meta, 2018 projection), about 11,000 households (2025, press) | Operating; delivered MWh not verified | Fjernvarme Fyn invested DKK 400 million; heat offered free (advocacy source) | ([1065, Ramboll, n.d.](29_references.md#source-1065)) ([1066, Meta, 2018](29_references.md#source-1066)), E4; ([1075, TechRadar, 2026](29_references.md#source-1075)) ([1096, Bang & Bjerre Milling Eriksen, 2024](29_references.md#source-1096)), E5 | Three conflicting counts; Ramboll's page is in the future tense |
| Hattersheim, Germany (2024) | Over 600 households; about 5 GWh a year; heat lifted from about 30 to 70 to 75 °C | Heat pumps scheduled for end 2024; delivery not verified | Not stated | ([1067, Mainova AG, 2024](29_references.md#source-1067)), E4 | No pump MW or COP; gas CHP kept for peaks |
| Frankfurt, Westville (2021) | About 1,300 apartments; about 4 GWh a year; at least 60 % of heat | Supply scheduled from early 2023; delivery not verified | Not stated | ([1093, Zeitung für kommunale Wirtschaft, 2021](29_references.md#source-1093)), E4 | Trade press |
| Tallaght, Dublin (AWS) | County Hall, library, innovation centre and TU Dublin; 133 apartments to connect in early 2025; over 1,500 t a year carbon-emissions reduction estimated for the first phase | Opened (date not on page) | AWS supplies the heat at no cost | ([1068, South Dublin County Council, n.d.](29_references.md#source-1068)), E4 | Reduction is an estimate for the first phase, stated as carbon emissions; no MW or MWh; who pays the pump electricity is not stated |
| Val d'Europe, France | 7.8 MW at 48 to 55 °C; 90 % of future demand of connected buildings | Planned | Not stated | ([1097, European Commission, 2023](29_references.md#source-1097)), E3 | The page names no heat pump; network status not stated (it says both "will be constructed" and "operating") |
| Rjukan, Norway (Green Mountain) | Tested at up to 1.75 MW; phase two aimed at 8 MW | Operating since autumn 2025, per press release | Not disclosed | ([1073, Green Mountain, 2026](29_references.md#source-1073)), E4 | A trout farm, not district heating |

### Reading the table

Two cases carry delivered figures from an operator or network company: Stockholm Exergi's Open District Heating recovered over 100 GWh in 2022 and covered 1.5 per cent of the company's customer demand ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)), about 0.2 per cent of the 49.7 TWh of district heat used in Sweden in 2024 ([1082, Energiföretagen Sverige, 2025](29_references.md#source-1082)) (the chapter's arithmetic, mixing years); Telia reports about 7,000 homes or offices since 2023 without MW or GWh ([1063, Telia Finland, 2024](29_references.md#source-1063)). Mäntsälä's 20 GWh, 54 per cent of a town's heat, is reported on a Sitra page published in October 2019 without a named source ([1069, Sitra, 2019](29_references.md#source-1069)). Almost everything else is scheduled, planned or "could". Odense shows the counting problem: 215,000 MWh and more than 12,000 homes on Ramboll's page, which says the plant "will recover" that energy ([1065, Ramboll, n.d.](29_references.md#source-1065)); 100,000 MWh and about 6,900 homes in Meta's 2018 projection ([1066, Meta, 2018](29_references.md#source-1066)); about 11,000 households confirmed by Fjernvarme Fyn in 2025, according to the press ([1075, TechRadar, 2026](29_references.md#source-1075)). No metered delivery was found.

A plant is not a measure of reuse. Fortum's plants can produce 180 MW of heat from their water-to-water pumps but also hold 200 MW of electric boilers ([1060, Fortum, 2026](29_references.md#source-1060)). Data-centre heat to them is scheduled in phases from 2027, which is *expected* on the basis of the operator's release; no delay was found and Microsoft's own schedule was not verified. The same label applies to the LUMI AI Factory heat in Kajaani from the second half of 2027 ([1095, CSC, 2026](29_references.md#source-1095)) and to the OnZero recovery in 2027 ([1064, Helen, 2026](29_references.md#source-1064)).

## Economics, seasonality and distance

**Who pays whom.** The data centre pays for the heat pump and its own exchangers, the network lays the connection and pipes, and the network pays the data centre for the heat, or does not. Who bears the connection varies: in Stockholm Exergi finances it and the data centres repay it over fifteen years, and under 37 c § of the Swedish act the requester pays the connection investment. Exergi pays about EUR 190,000 a year per MW delivered ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)); its own page gives about SEK 2 million, depending on outdoor temperature, and invites contact for details ([1058, Stockholm Exergi, n.d.](29_references.md#source-1058)). The EUR 24 to 29 per MWh used below is the chapter's assumption, not a published price: it divides that capacity payment (one relayed figure, E4, basis not stated) by assumed hours, 8,000 giving about EUR 24 and the 6,541 equivalent hours of the worked example about EUR 29 (derived). The regulated route words the price differently: under 37 d § the compensation "shall correspond to the district heating company's benefit from the heat" ([1083, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1083)), and no Swedish price under it was found. The Finnish model's Espoo buy-in price, EUR 14.3 to 50 per MWh by outdoor temperature, averages about EUR 25 (derived) ([1077, Hyvönen et al., 2024](29_references.md#source-1077)). Helen offers two models: the data centre sells surplus heat that meets Helen's requirements, or Helen builds a recovery system that cools the property and receives the heat "in return", with no price stated ([1062, Helen, n.d.](29_references.md#source-1062)). At Hamina and Tallaght the heat is given away, and no source states what the data centre gains in return.

**The ratio.** Per MWh of heat the pump uses 1/COP MWh of electricity, so the operation breaks even when the electricity price equals the heat price times the COP: EUR 24 × 4.5 = EUR 108 per MWh. The Finnish model shows how fast the ratio moves: the 25 MW data centre earned EUR 2.39 million a year at 2019 prices and lost EUR 3.85 million at 2022 prices on unchanged revenue, because pump electricity cost about EUR 49 and then EUR 161 per MWh (derived; one model; investment excluded) ([1077, Hyvönen et al., 2024](29_references.md#source-1077)).

**Contract length.** The Swedish regulated access agreement runs ten years (37 c §) ([1083, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1083)), the Stockholm connection is repaid over fifteen ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)), and the pump has an assumed life of 25 years ([1078, Danish Energy Agency, 2026](29_references.md#source-1078)). A long-lived interface is attached to accelerators kept for about five to six years.

**Seasonality.** The Commission's report says "the seasonality of demand remains a major barrier for high heat reuse rates" ([977, European Commission, 2026](29_references.md#source-977)), and a technical report prepared for DG Energy adds that for data centres above 10 MW only small parts of the heat are likely to be reused for lack of offtakers ([1081, European Commission, 2025](29_references.md#source-1081)). No source opened gives a monthly profile of heat absorbed by a network, so the worked example assumes one.

**Distance.** B E T Consulting studied eleven planned data centres in the Rhenish lignite region, about 2 GW of connected load. At the 20 per cent reuse quota the heat is 4.3 TWh a year, a potential that "cannot by far be exhausted" by the networks of 2045 (E5, planned facilities and model assumptions; the study's shares for its two variants have no clear denominator and are not used). For a 150 MW data centre 20 km from a network the study finds heat cost comparable to other green heat only with federal grants, an essential precondition ([1080, B E T Consulting GmbH, 2026](29_references.md#source-1080)). A DENEFF survey of 100 parties, reported in February 2024, found that 31 per cent had put data-centre waste-heat projects on hold, and that 56 per cent named lack of demand, 53 per cent technical challenges and 52 per cent economic viability as obstacles at some stage ([1071, Clean Energy Wire, 2024](29_references.md#source-1071)) (multi-answer; sampling not stated).

## The counter-position at its best

The strongest opposing view is that heat reuse is a marketing device with little system effect. It has five legs.

**Scale.** The Commission's report of 21 September 2026 puts the heat reused in 2024 at about 1.8 per cent of the heat generated, from 67 data centres, and notes that some computed values "seemed unrealistically high" and that Member States with known projects reported none ([977, European Commission, 2026](29_references.md#source-977)); a technical report for DG Energy gives about 1.9 per cent, 23.5 per cent among the data centres that reuse, and size-class averages of 0.10 to 0.26 (0.20 to 0.26 above 1 MW), on few data points ([1081, European Commission, 2025](29_references.md#source-1081)). A ministerial answer reported in 2022 put data-centre surplus heat at under 1 per cent of Danish district heating ([1074, Ingeniøren, 2022](29_references.md#source-1074)) (E5; headline and lead only). The Swedish scheme with a reported figure covers 1.5 per cent of one company's demand, and Sweden's regulator found the statutory access right unused ([1087, Energimarknadsinspektionen, 2025](29_references.md#source-1087)). Ei's finding concerns mainly industrial heat and does not show whether the law constrains data-centre heat.

**Additionality.** The saving depends on what the displaced plant would have burned and where the added electricity comes from. The chapter's own inference, with no new numbers: let f_heat be the primary-energy or emission factor of the displaced heat per MWh of heat and f_elec that of the added electricity. Each MWh of heat costs 1/COP MWh of electricity, so reuse saves where f_heat > f_elec / COP, at COP 4.5 where f_heat > 0.22 × f_elec; it fails only where the displaced heat is cleaner than about a fifth of the marginal electricity. If the displaced heat is already low-carbon the advertised avoided emissions may be small, and the Stockholm case study's figure of about 50 g CO2e per kWh has no stated basis ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)). No ledger row gives the plant mix or the marginal source, so the chapter cannot close the inequality.

**The operator's thin margin.** In the worked example the undiscounted payback at EUR 50 per MWh of electricity is about 13.5 years at the EUR 24 heat price and 9.7 at EUR 29, before the connection and exchangers, against a contract of ten to fifteen years and accelerators kept for about five to six years. At the 2022 price of EUR 161 the margin is negative at both heat prices (EUR −1.58 and −0.91 million), so there is no payback at either. Google at Hamina and AWS at Tallaght give the heat away, and no source states what they gain.

**Alternatives and the added connection.** A network has other ways to make heat: Fortum's Espoo plant holds 200 MW of electric boilers and 40 air-to-water pumps beside its data-centre pumps ([1060, Fortum, 2026](29_references.md#source-1060)). No source gives their cost, so the chapter cannot say that data-centre heat is cheaper. The example's pump also adds 4.57 MW to the site's connection, which in a constrained area competes with the load itself (Chapter 17).

**The physics.** The heat is low-grade, a pump is needed, and the network's saving is bought with electricity: 4.5 MWh of heat per MWh of electricity at the worked example's COP. The chapter concedes the point and answers it only through the inequality above, which says when the trade still saves. The Commission's statement that reusing around half of the waste heat from data centres in Europe corresponds to the heating demand of four million households ([954, European Commission, 2026](29_references.md#source-954)) is conditional on a future state, and its basis could not be traced; the chapter labels it *speculation* for that reason, not because the Commission is thought wrong.

**Concessions.** Reuse is small, most large figures are potentials, the data are poor, the physics, additionality and alternatives legs are not answered by evidence, and the operator's margin is thin and price-fragile. No peer-reviewed author examined argues the marketing-device position; the chapter built it from the evidence above.

**What the record shows.** The EU fleet figure of about 2 per cent is consistent with both T4 and the marketing-device view and does not discriminate between them. No source examined shows that reuse makes a data centre cheaper to power at the meter.

## The Energy Efficiency Directive and the rating scheme

Directive (EU) 2023/1791 on energy efficiency (the recast Energy Efficiency Directive, EED) deals with data centres in Articles 12 and 26. This describes what the instruments say and what follows for an organisation that builds or buys capacity; it is not legal advice. The text was read in the Publications Office's consolidated version of 2026-08-05; the paragraphs compared with the original (12(1), (4) and (5), 26(6), 26(7)(d) and 26(8)) are identical ([886, European Union, 2023](29_references.md#source-886)).

| Provision | What it says | Note |
|---|---|---|
| Article 12(1) | Member States require owners and operators of data centres with installed IT power of at least 500 kW to publish the Annex VII information each year from 15 May 2024, except trade secrets and confidential information | Annex VII(c): waste heat utilisation, water usage and renewable energy, based on EN 50600-4 until a delegated act applies |
| Article 12(4), (5) | Member States "shall encourage" operators of 1 MW or more to take into account the best practices of the Code of Conduct; the Commission to assess the data by 15 May 2025 | Report adopted as COM(2026) 500 final on 21 September 2026; a proposal on minimum performance standards is planned for Q2 2027 (*expected*, basis: the Commission's page), consultation until 14 December 2026 ([979, European Commission, 2026](29_references.md#source-979)) |
| Article 26(6) | Member States ensure that data centres with a total rated energy input exceeding 1 MW "utilise the waste heat or other waste heat recovery applications unless they can show that it is not technically or economically feasible in accordance with the assessment referred to in paragraph 7" | The addressee is the Member State. "Total rated energy input" is the Directive's term for the threshold and is not defined in it; it differs from Article 12's installed IT power. National texts word it differently: Denmark "total nominal energy input" (samlet nominel energitilførsel), the Swedish bill "installed power" (below) |
| Article 26(7)(d), Annex XI | A cost-benefit analysis where such a data centre is newly planned or substantially refurbished, covering technical feasibility, cost-efficiency and "local heat demand, including seasonal variation", connection to a district heating network, and cooling solutions that capture heat "at useful temperature level with minimal ancillary energy inputs" | Annex XI: at least heat exchangers, heat pumps and heat-to-power on site, and industry, agriculture and district heating off site; positive when discounted benefits exceed discounted costs. No price, return, temperature or minimum share |
| Article 26(8)(c), (10) | Under 26(8)(c) Member States may exempt from the analysis of paragraph 7 "data centres whose waste heat is or will be used in a district heating network or directly for space heating, domestic hot water preparation or other uses" in the building or group of buildings; they may set thresholds on available useful waste heat, demand or distance for exempting individual installations from paragraph 7(c) and (d). Under 26(10) they may exempt individual installations from options required by authorisation criteria whose benefits exceed their costs, for "imperative reasons of law, ownership or finance" | Exemptions under 26(8) are notified to the Commission; a decision under 26(10) goes to it with reasons within three months |
| Article 26(12) | Member States collect and publish data on the analyses: heat amounts and parameters, operating hours, location | No Member State publication was searched for |
| Article 26(1)(b) | From 1 January 2028 an efficient district heating system uses at least 50 % renewable energy, 50 % waste heat, 50 % renewable energy and waste heat together, 80 % high-efficiency cogenerated heat, or a combination in which renewable energy is at least 5 % and renewable, waste and high-efficiency cogenerated heat together are at least 50 %; criteria tighten in steps to 2050 | A criterion for what qualifies as efficient, not a duty to take data-centre heat |

On the chapter's reading the Directive makes feasibility the test and the sink the variable. A data centre that cannot show a sink, a temperature or a price has an easy case for infeasibility; one beside a network that wants its heat has a case for reuse, and may be exempted from the analysis once it supplies. The assessment (the artefact below) is needed early enough to design the cooling loop for it.

**Delegated Regulation (EU) 2024/1364** gives the reporting scheme. It applies to data centres with installed IT power of at least 500 kW, with reports due by 15 September 2024, 15 May 2025 and annually after that, and it is in force as of 2026-12-04 ([885, European Commission, 2024](29_references.md#source-885)). In the first period operators could omit some indicators "for technical reasons" (Article 3(2)), so the 2024 data are incomplete.

**The rating scheme: status unresolved.** On 21 September 2026 the Commission adopted a delegated regulation on a common rating scheme, C(2026) 3472 final, and sent it to the Parliament and the Council ([1057, European Commission, 2026](29_references.md#source-1057)). The Commission's page and one law-firm note call it proposed and subject to a two-month scrutiny period; another note says adopted. No Official Journal publication, objection or entry into force was found, and the chapter treats it as not yet law. If it takes effect as transmitted, labels are due by 15 August 2027 (Article 3(1)) (*expected*, basis: the transmitted text, subject to scrutiny and publication). The label rests on PUE and WUE classes A to G only, with PUE class A at 1.15 or less and G above 1.9 (Annex I). Waste heat appears only as a "waste heat reuse ready" flag, meaning designed or retrofitted to capture and provide heat to external users at the boundary, reported "regardless of the value of E_REUSE"; there is no ERF class. On the chapter's reading a facility could earn class A for PUE and reuse nothing.

## Sweden, Denmark, Finland and Germany

This section describes national law as of 2026-12-04. Sweden's law is meant where "Swedish" is written. English renderings of Swedish, Danish, Finnish and German text are the chapter's own and are not official translations.

### Sweden

| Instrument and section | Content | Status |
|---|---|---|
| Fjärrvärmelag (2008:263), 37 § | The district heating company must negotiate access with anyone who wants to sell heat to the network or use the pipes, try to agree, and state its reasons if access is refused ([1083, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1083)) | In the Riksdag's text as read on 2026-12-04, which is current only to SFS 2022:334; later amendments were not searched |
| 2 § and 37 a § | Regulated access applies only to "prima värme på framledningen": heat that at the connection point can be fed into the supply line "without additional heat energy or pump energy having to be supplied"; only for a plant not already or earlier connected; the company may refuse if it shows a risk of harm | As above (Lag 2014:444) |
| 37 b to 37 d §§ | Written proposal on reasonable terms; ten-year agreement; the requester pays the connection investment; the company receives heat in reasonable amounts and pays compensation that "shall correspond to the district heating company's benefit from the heat"; the supervisory authority decides disputes | As above (Lag 2014:444) |
| Lag (2025:570) | Owners or managers of data centres with installed IT power of at least 500 kW report energy performance annually to the Article 12 database (3 §); exceptions for secrecy (3 §) and for security, defence and civil-protection data centres (4 §) ([1084, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1084)) | In force from 1 July 2025; first reports due 15 May 2026 ([973, Swedish Energy Agency (Energimyndigheten), 2026](29_references.md#source-973)) |
| Prop. 2026/27:20, proposed changes to the act on certain cost-benefit analyses (2014:268) | Cost-benefit analysis when a data centre above 1 MW installed power is planned or substantially upgraded; a new 4 a § in that act obliging a data centre of more than 1 MW installed power to "use waste heat or take measures to ensure recovery of waste heat" if the analysis shows it technically and economically feasible; the bill does not mention 37 to 37 d §§ of the district heating act ([1085, Regeringen, 2026](29_references.md#source-1085)) | Proposal of 2026-11-19, proposed in force 1 April 2027; not adopted |
| Lag (1994:1776) om skatt på energi, 11 kap. 3 § | General rate 36.0 öre per kWh for 2026, recalculated from 2027 ([909, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-909)) | As amended by Lag (2025:1357) |

**The chapter's readings of the district heating act.** A data centre that sells heat into a network is, on the text, a seller of heat to the network company and not itself a district heating company; no source states this for data centres. Heat at liquid-cooling temperature that needs a heat pump to reach the supply line is, on the chapter's reading, not prima värme, because the pump supplies additional heat energy (the statute's "pumpenergi" is read as pumping energy, not as a heat pump's electricity), so the seller has the negotiated route of 37 § and not the regulated one. In January 2025 Ei reported that the regulated access "is not used" (own translation) and saw no reason to change the legislation ([1087, Energimarknadsinspektionen, 2025](29_references.md#source-1087)). The report concerns mainly industrial heat: Swedish district heating took about 4.5 TWh of third-party waste heat in 2023, the main barriers are low temperature and weak supplier interest, and data centres "may become" important future sources. Industry statistics give 4,748 GWh of recovered industrial waste heat in 2024, 8.0 per cent of the energy supplied ([1082, Energiföretagen Sverige, 2025](29_references.md#source-1082)). No Swedish source examined quantifies data-centre heat delivered to a network.

**Status of a Swedish reuse duty.** No Swedish reuse duty was found in force. The search covered the Fjärrvärmelag, Lag 2025:570, the Energy Tax Act and Prop. 2026/27:20; it did not cover Lag 2014:268 in force, the Environmental Code or SFS amendments of 2023 to 2026. On the threshold the bill departs from the Directive's wording in one clause: it says "installed power", which it defines as the maximum energy that can flow through the installation, a theoretical maximum measured at the electricity delivery boundary, and it records that a Commission recommendation of 2 September 2024 reads total rated energy input as a capacity, the annual total energy input divided by equivalent load hours. That is second-hand: searches on 2026-12-05 found no copy of the recommendation, so the reading is given as the bill describes it. A facility near the threshold can fall on either side of 1 MW depending on which reading its Member State adopts. The bill would implement Article 26(6) narrowly: the government reads it as applying only to data centres that are new or substantially upgraded and have done the analysis, records that the recommendation reads it more broadly, and notes the "large administrative and financial burden" of the broader reading for existing ones ([1085, Regeringen, 2026](29_references.md#source-1085)). Entry into force on 1 April 2027 is *expected* only if the Riksdag adopts the bill as submitted; no decision was found.

**Tax.** Sweden abolished its energy tax reduction for data halls, including the refund of tax on electricity used to supply heat or cooling to a data hall, from 1 July 2023 ([1086, Skatteverket, 2022](29_references.md#source-1086)), and Finland moved data-hall electricity to its general class on 1 July 2026 while pumps and boilers that feed district heating stay in the low class ([1090, Verohallinto, 2026](29_references.md#source-1090)).

### Denmark and Germany

| Member State | Instrument | Content | Status |
|---|---|---|---|
| Denmark | Energistyrelsen Order no. 1167 of 2 October 2025 ([1089, Energistyrelsen, 2025](29_references.md#source-1089)) | Cost-benefit analysis for data centres above 1 MW total nominal energy input (the Directive's "total rated energy input") when built or substantially renovated; § 6: they "shall use surplus heat or other forms of recovery of surplus heat" unless the analysis shows it is not feasible; exemption where heat is or will be used in a network or on site | In force 11 October 2025 |
| Denmark | Act no. 738 of 20 June 2025, as listed in the consolidated Heat Supply Act ([1088, Klima- & Energi- og Forsyningsministeriet / Energistyrelsen, 2026](29_references.md#source-1088)) | Repealed the price cap on surplus heat | In force 1 July 2025 |
| Germany | EnEfG § 11(1) ([946, Bundesrepublik Deutschland, 2023](29_references.md#source-946)) | Existing data centres (operational before 1 July 2026): energy consumption effectiveness at most 1.5 from 1 July 2027 and 1.3 from 1 July 2030 | In force; text as published on 2026-12-04 |
| Germany | EnEfG § 11(2) | Data centres starting operation from 1 July 2026: at most 1.2 and a reuse share to EN 50600-4-6 of at least 10 %; planned 15 % for centres starting operation from 1 July 2027 and 20 % from 1 July 2028; annual averages within two years of commissioning | In force |
| Germany | EnEfG § 11(3) | The reuse requirement lapses if the share falls for reasons outside the operator's responsibility, if a written agreement with a nearby municipality or network operator states a concrete intention to build the networks within ten years, with an investment plan, or if a nearby network operator does not accept within six months an offer of reused energy at cost of production although the operator has the infrastructure ready | In force |
| Germany | Government bill, Drucksache 21/8027 (Bundestag notice of 2026-09-17) ([1091, Deutscher Bundestag, 2026](29_references.md#source-1091)) ([1032, CMS Hasche Sigle, 2026](29_references.md#source-1032)) | New data centres to get four instead of two years; per a law firm's summary of the cabinet draft, PUE limits for existing data centres rise to 1.6 and 1.4, internal use counts as reuse, and an exemption applies where no reasonable connection exists | Bill, not enacted as far as the chapter could show |

Denmark has in force what Sweden has proposed, in the wording of the Directive. Among the four countries examined Germany goes furthest, with numeric shares, and § 11(3) releases the operator when the network does not take the offer. The statute's term "Energieverbrauchseffektivität" is read here as PUE by reference to the standard, which was not opened.

## Worked example: the heat of a stated facility against the demand of a stated network

*Illustrative. Every input is cited or marked as an assumption. The arithmetic is reproduced by the script in Appendix A.*

| Input | Value | Basis |
|---|---|---|
| IT load | 20 MW average over 8,760 h | Assumption |
| PUE | 1.2, so average facility input 24 MW, 210.2 GWh a year | Assumption; the German limit for new data centres, § 11(2) ([946, Bundesrepublik Deutschland, 2023](29_references.md#source-946)) |
| Liquid capture | 80 % of IT heat, 16 MW; the rest leaves as air | Assumption; Lenovo's middle tier gives 80 to 85 % without a rear-door exchanger ([1076, Ziegler et al., 2024](29_references.md#source-1076)) |
| Loop return | 40 °C | Assumption; above the 27 to 32 °C supply of that tier; no verified return temperature |
| Heat pump | Lift to 70 °C, COP 4.5 | 70 °C is the Danish average supply ([1079, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1079)); COP rounded down from the catalogue's 4.52 ([1078, Danish Energy Agency, 2026](29_references.md#source-1078)) |
| Network | 300 GWh a year; a smaller one of 100 GWh | Assumption |
| Seasonal shares of demand | Winter, November to March (151 days, 3,624 h) 60 %; shoulder, April, May, September, October (122 days, 2,928 h) 28 %; summer, June to August (92 days, 2,208 h) 12 % | Assumption; no source gives a monthly profile |
| Acceptance cap | Half the network's period-average demand | Assumption standing for other plants, must-run units and security of supply; diurnal variation would lower the take |
| Heat price | EUR 24 per MWh; EUR 29 as the second reading | Derived from Stockholm's EUR 190,000 per MW ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897)): 8,000 h (assumed) gives 24; the example's 6,541 equivalent hours (134.6 GWh over 20.57 MW) give 29 |
| Electricity price | About EUR 50 and EUR 161 per MWh, all-in | The 2019 and 2022 values of the Finnish model ([1077, Hyvönen et al., 2024](29_references.md#source-1077)) |
| Heat pump capital cost | EUR 1.14 million per MW of heat | 0.95 plus 0.19 for piping ([1078, Danish Energy Agency, 2026](29_references.md#source-1078)); excludes connection and exchangers |

**The heat.** The pump delivers Q = 16 × 4.5 / 3.5 = 20.57 MW at 70 °C using W = 20.57 / 4.5 = 4.57 MW of electricity, 22 per cent of the delivered heat. Over a year it could deliver 180.2 GWh with 40.0 GWh of electricity. Heat taken in a period is the smaller of the 20.57 MW offered and half the network's average demand in that period.

| Period | Hours | Demand, 300 GWh network (GWh) | Average demand (MW) | Cap at 50 % (MW) | Heat taken (MW) | Heat taken (GWh) |
|---|---|---|---|---|---|---|
| Winter | 3,624 | 180.0 | 49.7 | 24.8 | 20.57 | 74.6 |
| Shoulder | 2,928 | 84.0 | 28.7 | 14.3 | 14.34 | 42.0 |
| Summer | 2,208 | 36.0 | 16.3 | 8.2 | 8.15 | 18.0 |
| Year | 8,760 | 300.0 | | | | 134.6 |

The 300 GWh network takes 134.6 GWh, 75 per cent of what the pump could deliver; the rest leaves through the cooling plant the hall would have used anyway. Summer is the limit. The 100 GWh network takes 50.0 GWh, 28 per cent; a district with no network takes nothing. These percentages follow from the assumed network sizes, shares and cap. They show the mechanism and are not evidence for T4.

**What the district gains.** The pump uses 134.6 / 4.5 = 29.9 GWh of electricity and takes 104.7 GWh from the hall's loop. The network produces 134.6 GWh less heat in its own plants and the district uses 29.9 GWh more electricity: 4.5 MWh of heat for each MWh of electricity. Whether that saves primary energy or emissions depends on the inequality in the counter-position section, whose factors the evidence does not supply, so it is not computed.

**What the facility does not show.** The example holds the hall's electricity at 210.2 GWh with or without the network; that is an assumption, not a finding. A pump behind the meter adds 29.9 GWh a year, 14 per cent of the hall's energy, and 4.57 MW, about 19 per cent of the 24 MW average facility input (derived). The non-IT overhead at PUE 1.2 is 4 MW, 35.0 GWh a year, so a cooling-side saving would have to be 85 per cent of the whole overhead to offset the pump (arithmetic with assumed inputs). Where the pump shares the connection, reuse adds to the demand on the layer that may be binding.

**What the metrics say.**

| Pump placement | E_DC (GWh) | Reused energy (GWh) | PUE | ERF | ERE |
|---|---|---|---|---|---|
| Outside the boundary | 210.2 | 104.7 (heat at the evaporator) | 1.20 | 0.50 | 0.60 |
| Inside the boundary | 240.1 | 134.6 (heat delivered) | 1.37 | 0.56 | 0.60 |

The placement moves PUE from 1.20 to 1.37 and ERF from 0.50 to 0.56 and leaves ERE at 0.60, because ERE nets the reuse against total energy and the pump's electricity enters both terms (the chapter's arithmetic from PUE = E_DC / E_IT, ERF = E_REUSE / E_DC and ERE = (1 − ERF) × PUE ([1053, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1053)) ([1055, Ray, 2010](29_references.md#source-1055)) ([885, European Commission, 2024](29_references.md#source-885))). An operator who reports PUE and ERF must say where the pump sits. In the same unit, ERF (the report takes the heat generated as total energy consumption), the first EU period gives 0.235 among the data centres that reuse and size-class averages of 0.10 to 0.26 (0.20 to 0.26 above 1 MW) ([1081, European Commission, 2025](29_references.md#source-1081)), well below this best case of 0.50 to 0.56; the fleet figure of 0.019 includes sites that report no reuse.

**What it costs and earns.**

| Item (300 GWh network) | Electricity at EUR 50 per MWh | Electricity at EUR 161 per MWh |
|---|---|---|
| Revenue, 134.6 GWh at EUR 24 | EUR 3.23 million | EUR 3.23 million |
| Pump electricity, 29.9 GWh | EUR 1.50 million | EUR 4.81 million |
| Operating margin | EUR 1.73 million | EUR −1.58 million |

Break-even is EUR 24 × 4.5 = EUR 108 per MWh of electricity at the 8,000-hour heat price. At the second reading, EUR 29 per MWh (revenue EUR 3.90 million, about the EUR 3.91 million of a capacity payment on 20.57 MW), break-even is EUR 131, the margin is EUR 2.41 million at EUR 50 electricity and EUR −0.91 million at EUR 161. The pump costs 1.14 × 20.57 = EUR 23.5 million before the connection and exchangers; the undiscounted payback at EUR 50 is about 13.5 years at EUR 24 and 9.7 at EUR 29, and at EUR 161 there is none (all figures are computed on unrounded values; the rounded table entries give 6,543 hours and paybacks of 13.6 and 9.75). For the 100 GWh network the margin at EUR 50 and EUR 24 is EUR 0.64 million. Grid charges, taxes and saved cooling energy are omitted.

**Sensitivities.** A COP of 3.7, the Finnish annual value, raises the electricity to 27 per cent of the delivered heat and lowers the break-even to about EUR 89 per MWh. An acceptance cap of 30 per cent cuts the heat taken to 90.0 GWh. Summer shares of 8 or 16 per cent give 128.6 or 140.6 GWh. At the Espoo buy-in range of EUR 14.3 and 50 per MWh the break-even electricity price becomes EUR 64 and EUR 225, and the margin at EUR 50 electricity EUR 0.43 million and EUR 5.23 million. A warmer return would raise the COP (5.33 at a 40 K lift in the catalogue); the loop temperature is the unverified input.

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
  liquid_capture_share: 0.80  # assumption; Lenovo middle tier 0.80-0.85 (source 1076)
  loop_return_c: 40           # assumption; no verified return temperature
heat_pump:
  cop: 4.5                    # assumption; catalogue 4.52 at 70 C (source 1078)
  supply_c: 70                # Danish average supply (source 1079)
  capex_meur_per_mw: 1.14     # 0.95 plus 0.19 piping (source 1078), excl. connection
network:
  demand_gwh_per_year: 300    # assumption
  season_shares: {winter: 0.60, shoulder: 0.28, summer: 0.12}  # assumption
  acceptance_cap_share: 0.50  # assumption, of period-average demand
prices:
  heat_eur_per_mwh: [14.3, 24, 29, 50]  # 24 and 29 derived from source 897 (8,000 h; 6,541 h); range from source 1077
  electricity_eur_per_mwh: [50, 161]   # 2019 and 2022 Finnish values, source 1077
results:
  heat_delivered_mw: 20.57
  heat_taken_gwh: 134.6
  heat_pump_electricity_gwh: 29.9
  connection_added_mw: 4.57
  facility_electricity_gwh: 210.2   # held by assumption
  erf_outside: 0.50
  ere: 0.60
  breakeven_electricity_eur_per_mwh: 108   # at heat price 24; 131 at 29
checks:
  - "ERF and PUE reported with the heat pump boundary stated"
  - "Article 26(7)(d) analysis covers seasonal variation and heat pumps"
  - "Contract term compared with the accounting life of the accelerators (five to six years)"
review_trigger:
  - "electricity or heat price moves so that break-even is crossed"
  - "rack generation changes loop return temperature by more than 5 K"
```

### Practical guide: assessing a heat-reuse option before committing

**Purpose.** To decide, before the cooling loop is specified, whether a sink exists that justifies designing for reuse, and to fix the metrics boundary before the first report.

**Roles.** The facility owner (accountable); the network company's planning contact; the cooling and power architect (Chapters 16 and 17); the finance lead; the person who reports under Article 12 (Chapter 22).

**Steps.**

1. Find the nearest network that could take the heat, with its temperatures by season, yearly demand, summer minimum and distance. If none lies within a distance a pipeline can justify, record "no sink" and stop.
2. Obtain the network company's buying terms in writing: the price formula, the share of demand it will accept, the contract term and who finances the connection. In Sweden request negotiation under 37 § of the district heating act and ask for the reasons if access is declined.
3. Ask the vendor for the return temperature at the rack load; treat a supply limit as a limit.
4. Compute the lift, the COP and the electricity share (1 / COP), and ask the pump supplier for an annual value.
5. Run the seasonal calculation of the worked example with the network's profile and acceptance cap.
6. Compute the break-even electricity price (heat price times COP) and the connection capacity the pump adds, and compare them with the contracted electricity price and the available connection at an optimistic and a stress price.
7. State the boundary of the pump in the reporting record before the first report, and its effect on PUE, ERF and ERE.
8. Compare the contract term and pump life with the accounting life of the accelerators and the vendor's yearly cadence (T3), and name the return temperature the next generation must reach.
9. Where the facility exceeds 1 MW of total rated energy input and is new or substantially refurbished, file the record as the basis of the Article 26(7)(d) analysis or its national equivalent.

**Defaults, to be adapted to the contract and risk appetite.** Stress electricity price at least the highest of the last five years; review yearly and at each rack generation; no capital before the buying terms are signed.

**Definition of done.** The record is in version control, every input is cited or marked as an assumption, the pump boundary, break-even price and added connection capacity are stated, and the network company has confirmed the terms or the record says "no sink".

## What the evidence supports for T4

This section is the book's own conclusion. T4 is read as three statements, with the two departures from the thesis wording stated at the start: the chapter tests only the heat a district's plants must produce, not "net energy use", and the third statement is "not shown to lower" where the thesis says "does not lower", a weaker claim. Each statement gets one word from the book's set (supported, consistent, open, not tested).

**Sink: consistent, not tested.** Every figure reported as delivered comes from a place with a network, a selection effect. Where there is no network the evidence is a survey of paused projects, a study in which supply exceeds the reachable sinks, and an EU figure of about 2 per cent that fits T4 and its opponents alike. The example is not a test. "Asset" holds for the network; for the operator it is marginal (undiscounted payback of about 9.7 to 13.5 years at EUR 50 electricity, a loss at EUR 161 at both heat prices, nothing where the heat is given away).

**Reduced plant heat: consistent.** One delivered case, Stockholm: an EU case study relaying Exergi's figures (E4) of over 100 GWh in 2022 and 1.5 per cent of customer demand, with no metered data and no check that the delivered heat displaced plant output. The example's 134.6 GWh of displaced plant heat for 29.9 GWh of electricity is arithmetic on assumed inputs and is not counted as support. "Supported" would need a metered case in which the network's own production fell. Primary energy and emissions, which "net energy use" would need, are open: the district uses 29.9 GWh more electricity in the example, and the net depends on f_heat > f_elec / COP, whose factors are not in the evidence.

**The data centre's own demand: open, not tested.** No source examined shows a reduction. The pump's added electricity is supported (22 to 27 per cent of the delivered heat). A cooling-side saving is plausible and unmeasured. In the example, with assumed inputs, the non-IT overhead at PUE 1.2 is 35.0 GWh against 29.9 GWh of pump electricity, so a saving would have to be 85 per cent of the whole overhead to offset it; that is arithmetic, not a measurement.

**Overall: T4 as stated is open.** The sink and reduced-plant-heat statements are consistent with the evidence, the own-demand statement is not tested, and net energy use stays open until the inequality is closed.

**T3: consistent in the contract-length sense, not tested.** Contracts of ten to fifteen years and pumps with 25-year lives are slower than accelerators kept for about five to six years, which is consistent with the slow side of T3. The chapter tests neither the vendors' cadence nor the claim that the site and the power are decided before the chip.

**Chapter 25's figures.** The heat figures that Chapter 25 carries forward (an operating margin of about EUR 85,000 a year against EUR 143,000 to 210,000 of capital recovery for the pump) rest on assumptions: a stated 1.2 MW hall, an assumed network of 120 GWh, a COP of 4.5, a 40 °C return and heat prices of EUR 24 and 29 per MWh derived from one Stockholm payment. They illustrate the mechanism and are not evidence for or against T4.

**What would show T4 wrong.** Reuse at scale documented outside areas with a heat network, for example a later EU reporting period in which Member States with little district heating report high ERF; a metered facility in which saved cooling energy exceeds the pump electricity within one meter boundary; or heat from liquid-cooled halls taken without a pump at network scale. None was found as of 2026-12-04.

**What is expected.** Labels from 2027 (*expected*, basis: C(2026) 3472 as transmitted); a Commission proposal on minimum performance standards in the second quarter of 2027 (*expected*, basis: its consultation); Sweden's duty from 1 April 2027 (*expected* only if adopted); data-centre heat to Helsinki and Espoo networks from 2027 (*expected*, operator releases). That the next rack generation changes return temperatures enough to alter any of this is *speculation*.

### Across the usage modes

The heat a facility offers follows its electrical load, and the load follows the work. The reading is the book's, drawn from the first law of thermodynamics and not from a source on each mode.

| Usage mode | Load the mode implies | Effect on the heat offered |
|---|---|---|
| **Mode 0 Ambient AI** | Many small, mostly interactive requests | Output follows the daily cycle of use |
| **Mode 1 Conversational assistants** | Interactive inference with daytime peaks | Day-shaped output; a facility's weekday peak and a network's winter peaks need not coincide |
| **Mode 2 Embedded workplace assistants** | Inference tied to office hours | As Mode 1, with a weekly rhythm |
| **Mode 3 Agentic work tools** | Longer, bursty sessions | Less predictable, so less can be contracted with confidence |
| **Mode 4 Built AI applications** | Production serving with steady traffic | A flatter base load |
| **Mode 5 Autonomous production agents** | Continuous, queue-driven work | Flat output; the mismatch is with the network's seasonal demand, not the facility's load |

A training load (W1 Train) could be moved towards the hours in which a network needs heat; that is *speculation*, on the basis of the first law and the assumption that training can be rescheduled, and Chapter 18 treats flexibility. The seasonal mismatch lies on the demand side and does not change with the mode.

### Nordvik Region and Hansa Mutual

*Illustrative. Facts follow `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region.** Nordvik has no data centre of its own and runs most workloads on a regional shared-services platform and a public cloud contract. A district heating network run by a municipal company lies within reach of its candidate site; the distance and temperature are set in Chapter 25 and not here. Before choosing the site Nordvik asks the municipal company for its buying terms and seasonal profile and records them in the assessment above. Chapter 25's first phase is 1.2 MW of IT load at a PUE of 1.5. Taking 1.8 MW as its rated input is an assumed reading: IT load times PUE is an average, not a rating, Chapter 25 states no rating, and the Swedish bill's "installed power" would be read at the delivery boundary, where Chapter 25's 3 MW reservation is the nearer figure. On the 1.8 MW reading, and on a 3 MW boundary reading, the facility exceeds 1 MW and would face the analysis of Article 26(7)(d) and, only if the bill is adopted (*expected* on that condition), Proposition 2026/27:20; on a capacity reading it may not. With 500 kW or more of IT power it reports under Lag (2025:570). The district heating act gives a right to negotiation (37 §); on the chapter's reading the regulated route of 37 a § is likely closed to heat that needs a pump, so the negotiated price is the one that matters. Nordvik is a public authority, so buying terms and contract length are also procurement questions, and the result may be "no sink at a price".

**Hansa Mutual.** Hansa's fixed-size inference estate sits in colocation space in Germany. The requirements of § 11 of the EnEfG address the operator, but they shape what Hansa can buy: 1.5 from 1 July 2027 and 1.3 from 1 July 2030 for a facility operational before 1 July 2026, and for a data centre starting operation from 1 July 2026 1.2 and a reuse share of at least 10 per cent (15 per cent for centres starting from 1 July 2027 and 20 per cent from 1 July 2028), unless an exemption of § 11(3) applies; the pending bill would change the figures (*expected* only if enacted; its stage was not checked). Hansa's colocation contract should ask for the operator's annual PUE and ERF with the pump boundary stated, its reuse arrangement or exemption, and a clause on loop-temperature changes when Hansa's racks change generation. The Article 12(3) database is public only in aggregate.

## Summary

On the evidence of 2026-12-04, which is thin, T4 as stated is open. That heat is an asset only where there is a sink is consistent with the cases and not tested by them, and the asset accrues mainly to the network. That reuse reduces the heat a district's plants must produce is consistent, on one delivered case (Stockholm, E4, no metered data, displacement of plant output unchecked); Mäntsälä is reported on a 2019 Sitra page, and nearly every other large figure is scheduled, planned or a potential. That reuse lowers the data centre's own electricity demand is not shown, and is open and not tested; "net energy use" in the thesis stays open until the primary-energy inequality is closed. Reported European reuse of about 2 per cent fits T4 and its opponents alike. The counter-position, that reuse is a marketing device, is right about scale, cannot be answered on additionality, physics or the network's alternatives without a displaced-plant mix, a marginal electricity source and costs, and is not shown right on system effect either.

Heat entering a network at 70 °C or above needs a heat pump, which adds about 22 to 27 per cent of the delivered heat as electricity at the meter; whether a cooling-side saving offsets it is unmeasured. Where the pump sits decides what PUE and ERF report, ERE does not change with it, and none of the three reports joules per token. The economics turn on the ratio of heat price to electricity price.

The rules point the same way. The Directive makes feasibility the test; Denmark has the duty in force, Germany sets reuse shares that lapse where no network accepts the heat, and Sweden has a reporting duty and a proposal. The rating scheme, if it takes effect as transmitted, will grade PUE and WUE and flag readiness, which is not reuse. For the red thread, reuse concerns **L4 Facility** and **L5 Energy** and the **binding constraint**, and it touches T3, which is consistent in the contract-length sense (contracts and plant outlast the accelerators' accounting life) and not tested otherwise. Chapter 20 turns from the building and its energy to the supply chain that delivers the chips for it.

## Sources

1. **ISO/IEC (2026).** *Information technology: Data centres key performance indicators, Part 2: Power usage effectiveness (PUE)* (ISO/IEC 30134-2:2026). ([1048, ISO/IEC, 2026](29_references.md#source-1048))
2. **ISO/IEC (2022).** *Part 9: Water usage effectiveness (WUE)* (ISO/IEC 30134-9:2022). ([862, ISO/IEC, 2022](29_references.md#source-862))
3. **ISO/IEC (2022).** *Part 8: Carbon usage effectiveness (CUE)* (ISO/IEC 30134-8:2022). ([1049, ISO/IEC, 2022](29_references.md#source-1049))
4. **ISO/IEC (2017).** *Part 5: IT Equipment Utilization for servers (ITEUsv)* (ISO/IEC 30134-5:2017). ([1050, ISO/IEC, 2017](29_references.md#source-1050))
5. **ISO/IEC (2017).** *Part 4: IT Equipment Energy Efficiency for servers (ITEEsv)* (ISO/IEC 30134-4:2017). ([1051, ISO/IEC, 2017](29_references.md#source-1051))
6. **CENELEC (2020).** *Part 4-6: Energy Reuse Factor* (EN 50600-4-6:2020). ([1052, CENELEC, 2020](29_references.md#source-1052))
7. **US EPA ENERGY STAR, US DOE, The Green Grid and others (2011).** *Recommendations for Measuring and Reporting Overall Data Center Efficiency, Version 2.* ([1053, U.S. Environmental Protection Agency ENERGY STAR et al., 2011](29_references.md#source-1053))
8. **Data Center Knowledge (2012).** *Green Grid Harmonizes Metrics on Green Energy.* ([1054, Data Center Knowledge, 2012](29_references.md#source-1054))
9. **Ray, P. P. (2010).** *The green grid saga: a green initiative to data centers: a review.* ([1055, Ray, 2010](29_references.md#source-1055))
10. **Patterson, M. K. et al. (2013).** *TUE, a new energy-efficiency metric applied at ORNL's Jaguar.* ([1056, Patterson et al., 2013](29_references.md#source-1056))
11. **Uptime Institute (2026).** *Global Data Center Survey 2026.* ([835, Uptime Institute, 2026](29_references.md#source-835))
12. **European Parliament and Council (2023).** *Directive (EU) 2023/1791 on energy efficiency (recast).* ([886, European Union, 2023](29_references.md#source-886))
13. **European Commission (2024).** *Delegated Regulation (EU) 2024/1364.* ([885, European Commission, 2024](29_references.md#source-885))
14. **European Commission (2026).** *Report on the energy efficiency of data centres in the EU, COM(2026) 500 final.* ([977, European Commission, 2026](29_references.md#source-977))
15. **European Commission (2026).** *Delegated Regulation on a common Union rating scheme for data centres, C(2026) 3472 final.* ([1057, European Commission, 2026](29_references.md#source-1057))
16. **European Commission, DG Energy (2026).** *Energy performance of data centres.* ([979, European Commission, 2026](29_references.md#source-979))
17. **Stockholm Exergi.** *Heat recovery.* ([1058, Stockholm Exergi, n.d.](29_references.md#source-1058))
18. **Covenant of Mayors for Climate and Energy (2023).** *Värmeåtervinning från datahallar: Stockholm, Sverige.* ([897, EU Covenant of Mayors for Climate and Energy, 2023](29_references.md#source-897))
19. **European Commission, Smart Cities Marketplace.** *Open District Heating in Stockholm, Sweden.* ([1059, European Commission, n.d.](29_references.md#source-1059))
20. **Fortum (2026).** *Fortum has started heat production at two large data centre sites in Finland.* ([1060, Fortum, 2026](29_references.md#source-1060))
21. **City of Espoo (2024).** *Using waste heat from a new data center to cover 40% of Espoo's district heating needs.* ([1061, City of Espoo, 2024](29_references.md#source-1061))
22. **Helen.** *Heat recovery service for data centers.* ([1062, Helen, n.d.](29_references.md#source-1062))
23. **Telia Finland (2024).** *Telia Helsinki Data Center serves as a radiator for thousands of homes.* ([1063, Telia Finland, 2024](29_references.md#source-1063))
24. **Helen (2026).** *Helen to Use Waste Heat from New Data Centre in Helsinki's District Heating Network.* ([1064, Helen, 2026](29_references.md#source-1064))
25. **Ramboll.** *Meta: surplus heat to district heating.* ([1065, Ramboll, n.d.](29_references.md#source-1065))
26. **Meta (2018).** *This data center will warm their hearts, or at least heat their homes.* ([1066, Meta, 2018](29_references.md#source-1066))
27. **Mainova AG (2024).** *Klimafreundliche Abwärme aus Rechenzentrum heizt künftig über 600 Haushalte in Hattersheim.* ([1067, Mainova AG, 2024](29_references.md#source-1067))
28. **South Dublin County Council.** *Tallaght District Heating Network and Energy Centre officially opened.* ([1068, South Dublin County Council, n.d.](29_references.md#source-1068))
29. **Sitra (2019).** *District heating from data centre waste heat, Mäntsälä.* ([1069, Sitra, 2019](29_references.md#source-1069))
30. **Google (2024).** *Our first offsite heat recovery project lands in Finland.* ([1070, Google, 2024](29_references.md#source-1070))
31. **Clean Energy Wire (2024).** *Plans to use waste heat from German data centres on hold due to lack of demand, survey.* ([1071, Clean Energy Wire, 2024](29_references.md#source-1071))
32. **Caverion.** *Caverion to deliver a 30 MW heat pump plant in Kajaani, Finland.* ([1072, Caverion, n.d.](29_references.md#source-1072))
33. **Green Mountain (2026).** *Green Mountain and Hima Seafood launch groundbreaking heat reuse project.* ([1073, Green Mountain, 2026](29_references.md#source-1073))
34. **Ingeniøren (2022).** *Overskudsvarme: Datacentre bidrager med under en procent af fjernvarmen.* ([1074, Ingeniøren, 2022](29_references.md#source-1074))
35. **TechRadar (2026).** *Finally, some good usage: this Danish data center is providing heat to power thousands of household radiators.* ([1075, TechRadar, 2026](29_references.md#source-1075))
36. **Ziegler, M. et al. (2024).** *Lenovo Neptune Direct Water-Cooling Standards (LP2018).* ([1076, Ziegler et al., 2024](29_references.md#source-1076))
37. **Parker, J. (2026).** *Hotter Than a Hot Tub: The 45°C Breakthrough to Cool AI's Biggest Machines.* ([852, Parker, 2026](29_references.md#source-852))
38. **Hyvönen, J. et al. (2024).** *Potential of solar photovoltaics and waste heat utilization in cold climate data centers.* ([1077, Hyvönen et al., 2024](29_references.md#source-1077))
39. **Danish Energy Agency (2026).** *Technology Data for Industrial Process Heat.* ([1078, Danish Energy Agency, 2026](29_references.md#source-1078))
40. **Ramboll for the Danish Energy Agency (2023).** *How to create compliance in the district heating system when lowering the district heating grid temperature.* ([1079, Ramboll for the Danish Energy Agency, 2023](29_references.md#source-1079))
41. **B E T Consulting GmbH (2026).** *Abwärmenutzung aus Rechenzentren im Rheinischen Revier: Ergebnisbericht der Studie.* ([1080, B E T Consulting GmbH, 2026](29_references.md#source-1080))
42. **European Commission, DG Energy (2025).** *Assessment of the energy performance and sustainability of data centres in EU: First technical report.* ([1081, European Commission, 2025](29_references.md#source-1081))
43. **Energiföretagen Sverige (2025).** *Energiåret 2024.* ([1082, Energiföretagen Sverige, 2025](29_references.md#source-1082))
44. **Sveriges riksdag (2026).** *Fjärrvärmelag (2008:263).* ([1083, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1083))
45. **Sveriges riksdag (2026).** *Lag (2025:570) om offentliggörande av information om datacenters energiprestanda.* ([1084, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1084))
46. **Regeringen (2026).** *Energieffektivitet i företag och i fjärrvärme- och fjärrkylesektorn, Proposition 2026/27:20.* ([1085, Regeringen, 2026](29_references.md#source-1085))
47. **Sveriges riksdag (2026).** *Lag (1994:1776) om skatt på energi.* ([909, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-909))
48. **Skatteverket (2022).** *Slopad skattenedsättning för datorhallar.* ([1086, Skatteverket, 2022](29_references.md#source-1086))
49. **Energimyndigheten (2026).** *Data centre energy performance reporting.* ([973, Swedish Energy Agency (Energimyndigheten), 2026](29_references.md#source-973))
50. **Energimarknadsinspektionen (2025).** *Informationsåtgärder för kundskydd och analys av tredjepartstillträde på fjärrvärmemarknaden, Ei R2025:05.* ([1087, Energimarknadsinspektionen, 2025](29_references.md#source-1087))
51. **Klima-, Energi- og Forsyningsministeriet (2026).** *Bekendtgørelse af lov om varmeforsyning.* ([1088, Klima- & Energi- og Forsyningsministeriet / Energistyrelsen, 2026](29_references.md#source-1088))
52. **Energistyrelsen (2025).** *Bekendtgørelse nr. 1167 om cost-benefit-analyser for industrianlæg, servicefaciliteter og datacentre.* ([1089, Energistyrelsen, 2025](29_references.md#source-1089))
53. **Verohallinto (2026).** *Sähkövero.* ([1090, Verohallinto, 2026](29_references.md#source-1090))
54. **Bundesministerium der Justiz und für Verbraucherschutz (2026).** *Energieeffizienzgesetz, § 11 Klimaneutrale Rechenzentren.* ([946, Bundesrepublik Deutschland, 2023](29_references.md#source-946))
55. **Deutscher Bundestag (2026).** *Gesetz zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie, Drucksache 21/8027.* ([1091, Deutscher Bundestag, 2026](29_references.md#source-1091))
56. **CMS Deutschland (2026).** *EnEfG-Novelle bringt Entlastung für Rechenzentren.* ([1032, CMS Hasche Sigle, 2026](29_references.md#source-1032))
57. **European Commission (2026).** *Making data centres energy efficient thanks to a new EU rating system.* ([954, European Commission, 2026](29_references.md#source-954))
58. **Helen (2022).** *Helen and Elisa to heat homes in Helsinki with waste heat from a data centre.* ([1092, Helen, 2022](29_references.md#source-1092))
59. **Zeitung für kommunale Wirtschaft (2021).** *Abwärme aus Rechenzentren versorgt Frankfurter Wohnquartier Westville.* ([1093, Zeitung für kommunale Wirtschaft, 2021](29_references.md#source-1093))
60. **Datacenter-Forum (2025).** *Borealis and Loiste sign waste heat reuse agreement in Kajaani, Finland.* ([1094, Datacenter-Forum, 2025](29_references.md#source-1094))
61. **CSC (2026).** *CSC and Loiste advance utilisation of data center waste heat in Kajaani, Finland.* ([1095, CSC, 2026](29_references.md#source-1095))
62. **Bang, U. and Bjerre Milling Eriksen, K. (2024).** *Dansk Erhverv og Synergi: Overskudsvarme er en lavthængende frugt for den grønne omstilling.* ([1096, Bang & Bjerre Milling Eriksen, 2024](29_references.md#source-1096))
63. **European Commission, Smart Cities Marketplace (2023).** *Excess heat from a datacentre in Val d'Europe, France.* ([1097, European Commission, 2023](29_references.md#source-1097))
64. **NVIDIA (2025).** *GTC 2025 - Announcements and Live Updates (keynote summary).* ([965, NVIDIA, 2025](29_references.md#source-965))
65. **CoreWeave Inc (2026).** *Annual Report on Form 10-K for the fiscal year ended 31 December 2025.* ([956, CoreWeave Inc, 2026](29_references.md#source-956))
