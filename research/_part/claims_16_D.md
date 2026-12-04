# Claims ledger 16-D: Nordic climate and its limits, European cases and rules for power and cooling (Chapter 16, Europe-first). Retrieved 2026-12-04. Sources 1666 to 1687.

### C16-D-01
- **Claim:** At SMHI station Stockholm-Observatoriekullen A (59.34 N, 18.05 E, 43 m), counting hourly air-temperature values (UTC) per calendar year 2015 to 2025, the hours above 20 °C ranged from 390 (2015) to 1,220 (2018); above 25 °C from 20 (2017) to 383 (2018); above 30 °C was 0 in six of eleven years and at most 46 (2018). Hours above 15 °C ranged from 1,644 (2015) to 2,525 (2018). Hottest hour in the period: 34.0 °C (2022); coldest -15.9 °C (2016). So in every year at least 86 % of recorded hours were at or below 20 °C.
- **Source:** [1666] SMHI (2026), hourly corrected archive, station 98230
- **URL:** https://opendata-download-metobs.smhi.se/api/version/latest/parameter/1/station/98230/period/corrected-archive/data.csv
- **Retrieved:** 2026-12-04
- **Quote:** "Lufttemperatur;momentanvärde, 1 gång/tim;celsius" (file header; the counts are the researcher's own computation from the CSV, reproducible with a ten-line script; per-year >20 °C: 2015 390, 2016 659, 2017 405, 2018 1220, 2019 654, 2020 677, 2021 839, 2022 784, 2023 606, 2024 848, 2025 655; per-year >25 °C: 33, 58, 20, 383, 145, 169, 186, 183, 83, 92, 122; per-year >30 °C: 0, 0, 0, 46, 4, 6, 10, 20, 0, 0, 0)
- **Grade:** E1 (official measurement series under a published method; the thresholds and counting are mine)
- **Limitation:** Dry-bulb air temperature at one weather station, not the site; no humidity or wet-bulb; all quality flags (G, Y) were kept; each year holds 8,753 to 8,782 values, so counts are within about 0.3 % of true hours; 2025 is complete but the three most recent months of any archive are uncorrected. A city heat island or a coastal data-centre site will differ.
- **Status:** observed

### C16-D-02
- **Claim:** At SMHI station Luleå-Kallax Flygplats (65.54 N, 22.12 E, 20 m), 2015 to 2025: hours above 20 °C ranged from 58 (2017) to 538 (2018), 478 in 2025; above 25 °C from 0 to 137 (2025); above 30 °C was 0 in nine of eleven years, 3 in 2019 and 9 in 2025. Hottest hour 31.4 °C (2025); coldest -36.4 °C (2024). Hours above 15 °C: 805 (2017) to 1,746 (2024).
- **Source:** [1667] SMHI (2026), corrected archive, station 162860
- **URL:** https://opendata-download-metobs.smhi.se/api/version/latest/parameter/1/station/162860/period/corrected-archive/data.csv
- **Retrieved:** 2026-12-04
- **Quote:** "Lufttemperatur;momentanvärde, 1 gång/tim;celsius" (file header; own computation; per-year >20 °C: 65, 151, 58, 538, 157, 170, 339, 225, 249, 314, 478 for 2015 to 2025; >25 °C: 1, 0, 0, 85, 30, 15, 33, 18, 6, 0, 137)
- **Grade:** E1 (official series; own counting)
- **Limitation:** Airport station, dry-bulb only; 8,698 to 8,766 values per year (up to 0.7 % missing); the hot summers 2018 and 2025 show that the Nordic margin is not fixed: 2025 had 478 h above 20 °C against 58 h in 2017. Two summers do not make a trend; I make no climate-trend claim.
- **Status:** observed

### C16-D-03
- **Claim (derived):** For a data hall cooled by dry coolers, the design ambient is set by the hottest hours, not by the annual mean. At Stockholm the hottest hour of 2015 to 2025 was 34.0 °C (2022); at Luleå 31.4 °C (2025). With a coolant supply to the cold plates around 32 to 36 °C (C16-D-05, C16-D-12), a dry cooler needs approach temperature and heat-exchanger margin on top, so even Stockholm in an extreme hour is close to or above the supply temperature unless supplemented (JUPITER, LUMI: C16-D-05, C16-D-12).
- **Source:** [1666], [1667], [1671], [1674] (arithmetic by the researcher)
- **URL:** as C16-D-01, -02, -05, -12
- **Retrieved:** 2026-12-04
- **Quote:** n/a (derived; the approach temperature of a given dry cooler is a vendor figure that I did not find in a primary source; see Unverified)
- **Grade:** E1 inputs, derived inference
- **Limitation:** Writer must mark the inference as the book's own conclusion. No dry-cooler approach figure is verified here.
- **Status:** observed (inputs); inference

### C16-D-04
- **Claim:** CSC states that the average temperature in Kajaani (LUMI's site) was 3.6 °C in 2022, the highest measured temperature in 2023 was 26.2 °C, and "Free cooling available around a year".
- **Source:** [1671] Kerttula and Heiskanen (2024), CSC, slide "LUMI data center sustainability and metrics"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Average temperature in Kajaani in 2022 was 3.6°C and highest measured temperature 2023 was 26.2°C. Free cooling available around a year."
- **Grade:** E4 (operator slide, as of 13 March 2024)
- **Limitation:** Years differ between the two temperatures; no weather-station or method stated; no hours-above-threshold figure.
- **Status:** shipped (LUMI in operation since 2022)

### C16-D-05
- **Claim:** LUMI's heat-reuse loop: coolant returns from the HPC load at +44 °C and supplies at +32 °C; heat pumps lift the heat from +58 °C (inlet) to +80 °C (outlet) at the district-heating service demarcation point; an air-cooled dry-cooler path of about 10 MW serves as back-up; about 1 MW of the installation is air-cooled servers (storage, management).
- **Source:** [1671] Kerttula and Heiskanen (2024), slides "LUMI: Excess Heat Utilization Process Overview" and "District heating specifications"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "In addition of Direct Liquid Cooling there is approximately 1 MW of capacity for the air-cooled servers (e.g. storage and management servers)." and "Temperatures: Inlet to heat pumps 58°C, Outlet 80°C" (the +31/+32 °C, +43/+44 °C and "DRY AIR COOLING FOR BACK UP ~ 10 MW" labels are read from the process diagram text layer)
- **Grade:** E4
- **Limitation:** Diagram labels, not a measurement series; which flow carries which label is my reading of a text-layer extraction, so the writer should quote only the 58/80 °C and the 1 MW statements verbatim and treat the 32/44 °C pair as indicative.
- **Status:** shipped

### C16-D-06
- **Claim:** LUMI's own 2023 statistics: free-cooling PUE below 1.05; PUE with heat reuse 1.31; heat-reuse COP 4; ERE 0.52; ERF 0.57; annual heat production 26.7 GWh; electricity 100 % hydropower; about 6,000 t CO2 avoided (calculated against the district-heating plant average of 161 kg/MWh in 2022).
- **Source:** [1671] Kerttula and Heiskanen (2024), slide "LUMI data center statistics for 2023"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Free cooling PuE <1.05" ; "PuE with heat re-use 1.31" ; "Heat re-use COP 4" ; "Annual heat production 26,7 GWh"
- **Grade:** E4 (operator-reported, calendar year 2023, facility boundary at the data centre; boundary of PUE not defined on the slide)
- **Limitation:** Heat reuse raises PUE (1.31 against under 1.05) because the heat pumps consume electricity: the facility trades electricity for delivered heat, which the ERE/ERF figures capture. No independent audit.
- **Status:** shipped

### C16-D-07
- **Claim:** LUMI's waste heat is reused only about nine months a year, because demand in the district-heating network varies and the power plant has a minimum operating power.
- **Source:** [1671] Kerttula and Heiskanen (2024), slide "LUMI data center sustainability and metrics"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Waste heat is re-used for district heating ~9 months / year. Dependent on district heating network demand because power plant has minimum operating power."
- **Grade:** E4
- **Limitation:** Operator statement for 2023 to early 2024; a limit on the Nordic heat-reuse advantage: summer demand falls and the dry-cooler path must reject the heat.
- **Status:** shipped

### C16-D-08
- **Claim:** LUMI's plant: three individually controlled cooling modules started in 2,000 kW steps; each of three heat pumps provides 2,400 kW cooling and 3,000 kW heating; district-heating heat exchangers are two of 4,000 kW (to the power plant) and one of 2,500 kW (to a business-park network); the site has a 1,000 MW national-grid substation and 230 MW existing transformer capacity nearby.
- **Source:** [1671] Kerttula and Heiskanen (2024), slides "Home of LUMI", "LUMI cooling and heat reuse", "District heating specifications"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "2400kW cooling and 3000 kW of heating capacity/heat pump." ; "Two 4000kW heat exchangers" ; "One 2500kW heat exchanger"
- **Grade:** E4
- **Limitation:** Nameplate capacities; the slide shows a transient with about 8 to 9 MW of IT power in an HPL run and a delay between IT power and heat reaching the network.
- **Status:** shipped

### C16-D-09
- **Claim:** In May 2020, CSC and Loiste Lämpö announced that heat from the LUMI data centre in Kajaani would supply about 20 percent of the city's district heating; the press release mentions hot-water cooling and a planned start of the data centre at the beginning of 2021. The network sold 282 GWh of district heat in 2019. (Derived by me: LUMI's reported 26.7 GWh in 2023, C16-D-06, is about 9.5 % of 282 GWh; the years differ, so the figures are not like for like.)
- **Source:** [1672] CSC and Loiste Lämpö (2020)
- **URL:** https://www.lumi-supercomputer.eu/the-waste-energy-of-lumi-supercomputer-produces-20-percent-of-the-district-heat-of-kajaani-csc-and-loiste-lampo-have-signed-an-agreement/
- **Retrieved:** 2026-12-04
- **Quote:** "will account for about 20 percent of the district heating in Kajaani" ; "In 2019, a total of 282 GWh of district heat was sold to consumers"
- **Grade:** E4 (announcement of a plan; the 20 % is a projection, not a measured share)
- **Limitation:** Announced in 2020, not confirmed by a measured share; the 26.7 GWh reported for 2023 suggests a lower realised share (about 9.5 % of the 2019 sales figure). Do not cite 20 % as an outcome.
- **Status:** announced (20 %); shipped (26.7 GWh)

### C16-D-10
- **Claim:** Finnish energy taxation (from 2022) gives data centres above 0.5 MW IT power meeting efficiency requirements the lower tax class (EUR 6.30/MWh against EUR 22.53/MWh); requirements are calendar-year-average ERE below 0.90 (0.5 to 5 MW) or below 1.00 (5 to 10 MW), or PUE below 1.25, and from 2026 below 1.20.
- **Source:** [1671] Kerttula and Heiskanen (2024), slide "Drivers to implement heat re-use in Finland"
- **URL:** https://kamk.fi/wp-content/uploads/2024/08/CSC-LUMI-Hukkalammon-Hyodyntaminen-Hukkis-Seminaari-13-03-2024.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Energy taxation Class 2, 6,3 €/MWh" ; "Data center calendar year average PUE < 1.25" ; "From 2026 calendar year average PUE < 1.20"
- **Grade:** E4 (operator summary of a national tax rule; the Finnish statute was not opened)
- **Limitation:** Second-hand description of Finnish law; verify against the Finnish tax text before quoting as law.
- **Status:** in force (as described, 2024)

### C16-D-11
- **Claim:** JUPITER (Forschungszentrum Jülich) booster: direct liquid cooling with 36 °C in and 42 to 44 °C out, free cooling and heat reuse; datacentre cooling uses 14 free-cooling towers and one chiller; up to 30 m3/h of river (Rur) water is a worst-case top-up "only on very-hot summer days"; a 1 MW backup cold-water cooling is listed.
- **Source:** [1674] von St. Vieth (2025), JSC, HPC User Forum slides
- **URL:** https://www.hpcuserforum.com/wp-content/uploads/2025/10/Benedikt-von-St.-Vieth_Jupiter-State-Of-Matters_Oct-2025-HPC-UF.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Direct-Liquid-Cooling • 36°in, 42-44°out • free cooling • heat-reuse" ; "14 Free Cooling Towers, 1 Chiller" ; "Up to 30 cbm/h river water • !!!Worst-case!!! • Only on very-hot summer days"
- **Grade:** E4 (operator presentation, September to October 2025)
- **Limitation:** Slide text; the layout does not say whether "36° in" is the design or measured value. Jülich (about 50.9 N) is a central-European, not Nordic, climate: the case shows that warm-water liquid cooling lets free coolers carry nearly the whole year at a continental site. It also needs a water or chiller top-up for the hottest days.
- **Status:** shipped

### C16-D-12
- **Claim:** JUPITER booster power: 17 MW peak and 9 to 11 MW average, about 24,000 NVIDIA GPUs at 1 ExaFLOP/s HPL; the earlier JUWELS Booster (3,744 A100 GPUs) was 2.4 MW peak, 1.1 MW average. Campus supply is 2 x 60 to 80 MVA after upgrade of the 110/35 kV transformers; the data-centre power supply is 15 x 2.5 MVA.
- **Source:** [1674] von St. Vieth (2025)
- **URL:** https://www.hpcuserforum.com/wp-content/uploads/2025/10/Benedikt-von-St.-Vieth_Jupiter-State-Of-Matters_Oct-2025-HPC-UF.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "17 MW Peak, 9-11MW Average" ; "Power (Datacenter): 15*2,5MVA" ; "Upgrade of transformers 110 kV / 35 kV from 2 x 40 MVA to 2 x 60-80 MVA"
- **Grade:** E4
- **Limitation:** The slide says "~24000 NVIDIA H100 GPUs", whereas heise (C16-D-13) and the vendor say GH200 Grace Hopper superchips; treat the slide's chip name as a slip and cite GH200. Average-versus-peak is stated; no PUE for JUPITER was found.
- **Status:** shipped

### C16-D-13
- **Claim:** The JUPITER installation is a container data centre: 52 containers (16 combined into double containers), 125 racks in eight IT rooms of two containers each (up to 20 racks per double container), about 24,000 GH200 superchips; free coolers on the container roofs cool the water loop; "fairly warm water" can pass through a heat exchanger into the research centre's network (pipes laid, reuse planned at the time of writing); a 55 million euro AI expansion (module Jarvis) was agreed in early 2025.
- **Source:** [1675] Schöne (2025), heise online
- **URL:** https://www.heise.de/en/news/Juelich-supercomputer-Jupiter-starts-trial-operation-10340572.html
- **Retrieved:** 2026-12-04
- **Quote:** "There are still free coolers on the roofs of the containers to cool down the water-cooled computer modules." ; "This is possible because fairly warm water is used for cooling, which can be fed into the research center's network via a heat exchanger."
- **Grade:** E5 (specialist press, 4 April 2025, trial operation)
- **Limitation:** Press report before acceptance; heat reuse is described as intended ("The energy should be reused"), not as achieved. No measured heat-reuse figure found.
- **Status:** shipped (system); heat reuse expected

### C16-D-14
- **Claim:** The EuroHPC Joint Undertaking describes JUPITER as using a "highly efficient warm water-cooling system", designed to use waste heat to heat buildings and integrated into the Jülich campus heating network; the Green500 list of 17 November 2025 credits the JUPITER Booster with more than 63 thousand million operations per watt and LUMI (38th) with over 53 billion; LUMI also "channels waste heat into the local district heating network".
- **Source:** [1673] EuroHPC JU (2025)
- **URL:** https://www.eurohpc-ju.europa.eu/jupiter-officially-propels-europe-exascale-era-2025-11-17_en
- **Retrieved:** 2026-12-04
- **Quote:** "highly efficient warm water-cooling system" ; "JUPITER is the most energy-efficient exascale system worldwide."
- **Grade:** E4 (public funder's news item; the underlying ranking is the Green500 list, which was not opened)
- **Limitation:** System-level efficiency (HPL operations per watt on the benchmark run), not facility efficiency; the quoted "63 thousand millions" is a literal rendering of 63 billion in the EuroHPC text.
- **Status:** shipped

### C16-D-15
- **Claim:** Green Mountain (Norway) cools its SVG-Rennesøy hall with fjord water at a constant 8 °C below 75 m depth, drawn by gravity from 100 m through a titanium heat exchanger in a closed loop; it states a design PUE of 1.2 or below, "often" values near 1.10, and a cooling solution supporting 2 to 6 kW/m2 as standard and up to 40 kW/m2 as high density; other sites use indirect adiabatic and evaporative air cooling.
- **Source:** [1676] Green Mountain (2026), Cooling
- **URL:** https://greenmountain.no/power-and-cooling/
- **Retrieved:** 2026-12-04
- **Quote:** "we have designed the facility to achieve a PUE of 1,2 or below. We often obtain PUE values close to 1.10." ; "can support standard power densities from 2-6 kW/m2, as well as high-density solutions up to 40kW/m2"
- **Grade:** E4 (operator marketing page)
- **Limitation:** Power density per floor area, not per rack (no kW-per-rack figure was found); PUE is a design target and "often" an unspecified period; the chilled-water loop at 8 °C is cold-water free cooling, which is not the same as warm-water direct liquid cooling; the page says nothing on the supply temperature needed by liquid-cooled GPU racks.
- **Status:** shipped

### C16-D-16
- **Claim:** Google's Hamina (Finland) site uses seawater from the Bay of Finland in its cooling system and, from 2025, an offsite heat-recovery project with the utility Haminan Energia; Google said the recovered heat would be provided free of charge and would represent 80 % of the annual heat demand of the local district-heating network, according to Haminan Energia.
- **Source:** [1678] Townsend (2024), Google; [1677] Google (2026), Hamina page
- **URL:** https://blog.google/around-the-globe/google-europe/our-first-offsite-heat-recovery-project-lands-in-finland/ ; https://www.datacenters.google/locations/hamina-finland
- **Retrieved:** 2026-12-04
- **Quote:** "It will represent 80% of the annual heat demand of the local district heating network according to Haminan Energia." ; "Using a cooling system with seawater from the Bay of Finland and a new offsite heat recovery facility"
- **Grade:** E4 (operator announcement, 20 May 2024)
- **Limitation:** Forward-looking at the time ("Starting next year"); I did not find a measured delivered-heat figure for 2025 or 2026. Site page still says "expected to achieve an estimated 80 %".
- **Status:** announced (80 %); site shipped since 2011

### C16-D-17
- **Claim:** Google reports a fleet-wide 2025 average PUE of 1.09, as a trailing-twelve-month figure including "all sources of overhead" across large-scale data centres in stable operation; its campus table lists Hamina at 1.09 to 1.10 in recent quarters (quarterly and trailing-twelve-month values), and Dublin 1.08, St. Ghislain 1.08 to 1.09, Eemshaven 1.07 to 1.08, Fredericia 1.06 to 1.07 in the same table.
- **Source:** [1679] Google (2026), efficiency page
- **URL:** https://www.datacenters.google/efficiency
- **Retrieved:** 2026-12-04
- **Quote:** "In 2025, the average annual power usage effectiveness for our global fleet of data centers was 1.09."
- **Grade:** E4 (operator-reported, boundary: large-scale data centres in stable operation, trailing twelve months)
- **Limitation:** Operator definition of boundary, no audit; PUE says nothing about water or about liquid-cooled AI halls. A Hamina PUE of about 1.1 is close to the fleet average, so the Nordic site does not show a lower PUE than temperate sites (Dublin, Eemshaven, Fredericia) in the same table: a point against "the climate is decisive".
- **Status:** shipped

### C16-D-18
- **Claim:** Meta states that the "cool, dry climate in Lulea, Sweden allows Facebook to use outside air to cool the tens of thousands of servers on campus" (2015 caption). Meta's December 2025 water post states that its typical data-centre design uses "a direct-to-chip liquid, closed-loop cooling system with dry coolers", with no operational water use in the cooling system.
- **Source:** [1680] Meta (2015); [1681] Meta (2025)
- **URL:** https://about.fb.com/media-gallery/data-centers-2/lulea-fb-data-center-cooling-fans-2 ; https://about.fb.com/news/2025/12/advancing-water-stewardship/
- **Retrieved:** 2026-12-04
- **Quote:** "The cool, dry climate in Lulea, Sweden allows Facebook to use outside air to cool the tens of thousands of servers on campus." ; "our typical data center design utilizes a direct-to-chip liquid, closed-loop cooling system with dry coolers"
- **Grade:** E4
- **Limitation:** 2015 caption is qualitative (no PUE in a primary source; third-party figures of 1.07 to 1.09 were not verified); the 2025 statement is fleet-wide design practice, not Luleå. The pair shows direction (outside-air halls for air-cooled servers, closed-loop dry-cooler liquid design for the current typical design), not a Luleå measurement.
- **Status:** shipped

### C16-D-19
- **Claim:** Stockholm's Open District Heating: with 20 suppliers it recovered over 100 GWh in 2022 (about 30,000 modern apartments, saving about 50 g CO2e per kWh), supplying 1.5 % of Stockholm Exergi's customer demand; data-centre operators fund the heat pumps, Stockholm Exergi funds the connection infrastructure (repaid monthly by the data centres over 15 years) and pays about EUR 190,000 per year per MW of heat delivered.
- **Source:** [1684] EU Covenant of Mayors (2023), Stockholm case study (in Swedish)
- **URL:** https://eu-mayors.ec.europa.eu/sites/default/files/2023-10/2023_CoMo_CaseStudy_Stockholm_SE.pdf
- **Retrieved:** 2026-12-04
- **Quote:** [translated] "Med 20 leverantörer återvann Öppen Fjärrvärme över 100 GWh under 2022" (With 20 suppliers, Open District Heating recovered over 100 GWh in 2022); "Nätet tillgodoser för närvarande 1,5 % av Stockholm Exergis kundbehov" (The network currently meets 1.5 % of Stockholm Exergi's customer demand); "Stockholm Exergi betalar cirka 190 000 EUR per år per MW levererad värme"
- **Grade:** E4 (programme case study published by the EU Covenant of Mayors; figures supplied by the city and Stockholm Exergi)
- **Limitation:** Open District Heating covers all industrial suppliers, not data centres alone; the 2022 figure is not Stockholm Data Parks only. Payment is a forecast-avoided-cost model; 190,000 EUR/MW/year is a nominal level. Two other figures that appear in the case study (30 data centres connected; 10 % of heat by 2035 as the Data Parks aim) were not verified against a primary Stockholm Data Parks page.
- **Status:** shipped (2022)

### C16-D-20
- **Claim:** The Covenant of Mayors article states that the model depends on existing district-heating infrastructure and that the elimination of a Swedish electricity tax break for data centres has reduced incentives for new data centres; initial investment costs are very high for both parties.
- **Source:** [1685] EU Covenant of Mayors (2023), news article
- **URL:** https://eu-mayors.ec.europa.eu/en/news/stockholm-sweden-heat-recovery-data-centres
- **Retrieved:** 2026-12-04
- **Quote:** "it is contingent on existing infrastructure, particularly a district heating network. However the recent elimination of a Swedish tax break on electricity for data centres has reduced the incentives for new centres to pen, and the initial investment costs for both parties are very high." (the word "pen" is as printed; read "open")
- **Grade:** E4
- **Limitation:** Statement as of 10 October 2023; the Swedish tax rules were not opened; the news article reproduces a typographical error.
- **Status:** as of 2023

### C16-D-21
- **Claim:** EcoDataCenter (Falun, Sweden) reports Europe's first liquid-cooled NVIDIA DGX GB200 deployment (for DeepL) and states that it reinforced flooring in main corridors and all halls to loads from 2,200 kg/m2 to 8,000 kg/m2 so that compact GB200 clusters can be installed.
- **Source:** [1686] EcoDataCenter (2026)
- **URL:** https://ecodatacenter.tech/gb200
- **Retrieved:** 2026-12-04
- **Quote:** "First liquid-cooled DGX GB200 deployment in Europe" ; "to accommodate loads from 2200 kg/m² to 8000 kg/m²"
- **Grade:** E4 (operator marketing page; "first" is an operator claim)
- **Limitation:** No kW-per-rack, PUE or supply temperature on the page; a third-party report of 190 kW and 385 kW racks at the site was not verified (see Unverified). Falun is the site that the press describes as using free air cooling October to April and summer cooling powered by surplus CHP steam; that older description was not verified in a primary source.
- **Status:** shipped

### C16-D-22
- **Claim:** CoreWeave states that an NVIDIA GB200 NVL72 rack consumes roughly 130 kW and that its current GB200 clusters will be 85 % liquid-cooled and 15 % air-cooled, air being kept for CPU servers and earlier GPU servers.
- **Source:** [1687] CoreWeave (2025)
- **URL:** https://coreweave.com/blog/why-you-need-liquid-cooling-for-ai-performance-at-scale
- **Retrieved:** 2026-12-04
- **Quote:** "NVIDIA's GB200 NVL72 rack consumes roughly 130 kW per rack" ; "CoreWeave's current implementation of the NVIDIA GB200 clusters will be 85% liquid-cooled and 15% air-cooled."
- **Grade:** E4 (operator, vendor-side description; not specific to a European site)
- **Limitation:** Not a measured value; the hardware fact belongs to the NVIDIA datasheet (other agents); here it supports the point that even a full-liquid design keeps an air-cooled fraction.
- **Status:** shipped

### C16-D-23
- **Claim:** Delegated Regulation (EU) 2024/1364 (14 March 2024; OJ 17.5.2024) sets the first phase of the Union data-centre rating scheme: operators of data centres with installed IT power demand of at least 500 kW report annually to the European database; the first reporting date was 15 September 2024, then 15 May 2025 and every year thereafter, covering the previous calendar year. Colocation operators may, for the first two reporting periods, estimate the share of computer-room floor area covered by KPIs 2(a) and 2(b) (server capacity and storage).
- **Source:** [1668] Delegated Regulation (EU) 2024/1364, Articles 1 and 3
- **URL:** https://publications.europa.eu/resource/celex/32024R1364 (read with `bookengine run fetch_eu_law get 32024R1364 --article 1` and `--article 3`)
- **Retrieved:** 2026-12-04
- **Quote:** "By 15 September 2024, then by 15 May 2025, and every year thereafter, reporting data centre operators shall communicate to the European database the information and key performance indicators set out in Annex I and Annex II"
- **Grade:** E2 (law)
- **Limitation:** Only the first phase; the rating scheme itself (a rating) is for later phases. Article 3(2) allows omission of several Annex II KPIs in the first period for technical reasons if explained.
- **Status:** in force

### C16-D-24
- **Claim:** Annex II of Delegated Regulation (EU) 2024/1364 requires, among other KPIs: total energy consumption E_DC (EN 50600-4-2); IT energy E_IT; total water input W_IN (EN 50600-4-9, WUE Category 2, else Category 1); potable water input; waste heat reused E_REUSE (EN 50600-4-6, measured at the data-centre boundary); average waste-heat temperature T_WH (fluid entering the heat exchanger at the computer-room boundary, averaged over the year); average setpoint IT-equipment intake air temperature T_IN; types of refrigerants in the cooling equipment (named as in Regulation (EU) No 517/2014); cooling degree days at the site with a base temperature of 21 degrees Celsius; and renewable energy by source. Annex I requires cooling-infrastructure redundancy level at room and rack level (N+1, 2N). Operators must keep records of measurement points and devices for at least 10 years.
- **Source:** [1668] Delegated Regulation (EU) 2024/1364, Annexes I and II
- **URL:** https://publications.europa.eu/resource/celex/32024R1364
- **Retrieved:** 2026-12-04
- **Quote:** "Average waste heat temperature (‘T WH ’, in degree Celsius) shall be measured as the temperature of the fluid used to cool the information and communication technology equipment in the data centre computer room, averaged over the year" ; "Cooling degree days (‘CDD’, in degree-days) ... with a base temperature of 21 degrees Celsius." ; "Average setpoint information technology equipment intake air temperature (‘T IN ’, in degree Celsius)"
- **Grade:** E2
- **Limitation:** Annex II names the refrigerant list by reference to Regulation (EU) No 517/2014, which Regulation (EU) 2024/573 repealed (C16-D-28); the regulation measures intake air temperature as a setpoint, which is an air-side concept, while liquid-cooled halls have a coolant supply temperature instead. It is a reporting duty, not a limit value.
- **Status:** in force

### C16-D-25
- **Claim:** Annex III of Delegated Regulation (EU) 2024/1364 defines the data-centre sustainability indicators: PUE = E_DC / E_IT; WUE = W_IN / E_IT (E_IT expressed in MWh); Energy Reuse Factor ERF = E_REUSE / E_DC; Renewable Energy Factor REF = E_RES-TOT / E_DC.
- **Source:** [1668] Delegated Regulation (EU) 2024/1364, Annex III
- **URL:** https://publications.europa.eu/resource/celex/32024R1364
- **Retrieved:** 2026-12-04
- **Quote:** "Water Usage Effectiveness (WUE) W IN , as defined in Annex III and E IT , as defined in Annex II but expressed in MWh, shall be used to calculate the WUE of a data centre: WUE = W IN /E IT" ; "ERF = E REUSE /E DC"
- **Grade:** E2
- **Limitation:** The text of Annex III as published reads "as defined in Annex III" for W_IN, an internal slip (W_IN is defined in Annex II); WUE is in m3 per MWh, which equals litres per kWh numerically, so it compares directly with EUDCA's 0.31 L/kWh (C16-D-32), though the boundary of water counted differs.
- **Status:** in force

### C16-D-26
- **Claim:** Energy Efficiency Directive (EU) 2023/1791, Article 12(1): by 15 May 2024 and every year thereafter Member States shall require owners and operators of data centres with installed IT power demand of at least 500 kW to make the Annex VII information publicly available (trade secrets excepted); Annex VII lists, among others, performance KPIs on "energy consumption, power utilisation, temperature set points, waste heat utilisation, water usage and use of renewable energy". Article 12(4): Member States shall encourage operators of 1 MW or more to take account of the European Code of Conduct on Data Centre Energy Efficiency. Article 12(5): by 15 May 2025 the Commission shall assess the data and report to Parliament and Council, where appropriate with proposals including minimum performance standards and the feasibility of net-zero data centres.
- **Source:** [1669] Directive (EU) 2023/1791, Article 12 and Annex VII
- **URL:** https://publications.europa.eu/resource/celex/32023L1791 (read with `bookengine run fetch_eu_law get 32023L1791 --article 12`)
- **Retrieved:** 2026-12-04
- **Quote:** "the performance, during the last full calendar year, of the data centre in accordance with key performance indicators about, inter alia, energy consumption, power utilisation, temperature set points, waste heat utilisation, water usage and use of renewable energy"
- **Grade:** E2
- **Limitation:** I did not verify whether the Commission's Article 12(5) report or any proposal for minimum performance standards has been issued as of December 2026 (see Unverified). The directive text is for public disclosure; the Delegated Regulation 2024/1364 gives the reporting detail and the European database.
- **Status:** in force

### C16-D-27
- **Claim:** Regulation (EU) 2024/573 on fluorinated greenhouse gases defines a chiller as "a single system whose primary function is to cool a heat transfer fluid (such as water, glycol, brine or CO2)"; Annex IV point 7 prohibits placing on the market, under Article 11(1), chillers containing F-gases as follows: HFCs with GWP 2,500 or more (from 1 January 2020); F-gases with GWP of 150 or more for chillers of rated capacity up to and including 12 kW (1 January 2027); any F-gases for chillers up to and including 12 kW (1 January 2032); F-gases "with a GWP of 750" for chillers above 12 kW (1 January 2027); each "except if required to meet safety requirements at the site of operation".
- **Source:** [1670] Regulation (EU) 2024/573, Article 2(44), Article 11(1) and Annex IV point 7
- **URL:** https://publications.europa.eu/resource/celex/32024R0573
- **Retrieved:** 2026-12-04
- **Quote:** "(d) fluorinated greenhouse gases with a GWP of 750 for chillers above 12 kW, except if required to meet safety requirements at the site of operation."
- **Grade:** E2
- **Limitation:** The retrieved Cellar text reads "with a GWP of 750" without "or more" in point 7(d) (the engine's text; the Official Journal text should be checked in the printed OJ before the writer quotes the threshold wording). The Regulation applies to chiller manufacturers and placing on the market, and to operators through Article 13 (use of equipment after the prohibition date: points 7(b), (c), (d) are among those named in Article 13(19)); it does not mention data centres. The effect on a data-centre cooling plant is the book's inference: dry coolers and water-side free cooling need no refrigerant, mechanical chillers do.
- **Status:** in force

### C16-D-28
- **Claim:** Regulation (EU) 2024/573 repealed Regulation (EU) No 517/2014, which Annex II of Delegated Regulation 2024/1364 cites for the names of refrigerants.
- **Source:** [1670] Regulation (EU) 2024/573 (title); [1668] Annex II point 1(m)
- **URL:** https://publications.europa.eu/resource/celex/32024R0573
- **Retrieved:** 2026-12-04
- **Quote:** "REGULATION (EU) 2024/573 ... on fluorinated greenhouse gases, amending Directive (EU) 2019/1937 and repealing Regulation (EU) No 517/2014"
- **Grade:** E2
- **Limitation:** The reference in Annex II remains as written; I did not check the Union rule on references to repealed acts (Article 35 or equivalent) and do not claim an effect.
- **Status:** in force

### C16-D-29
- **Claim:** Uptime Institute's Global Data Center Survey 2025 (April to May 2025; more than 800 owners and operators): the weighted average annual PUE was 1.54, "the sixth consecutive year" with virtually no change; facilities commissioned in about the last five years averaged 1.48; facilities of 20 MW and above averaged 1.44; and "Many new facilities in high latitudes in North America and Europe have PUEs of 1.3 or better", which 15 % of respondents report.
- **Source:** [1682] Donnellan and Judge (2025), Uptime Institute
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "Many new facilities in high latitudes in North America and Europe have PUEs of 1.3 or better. This year, 15% of respondents report their PUE in this range."
- **Grade:** E5 (analyst survey of operator-reported values; n=681 for the PUE figure)
- **Limitation:** Global sample; respondents self-report; the high-latitude statement is qualitative and not tied to a specific boundary. It fits the Nordic-advantage argument but is far weaker than a measurement. Uptime also says it expects the share of efficient facilities to grow "as higher temperature set points take effect, particularly with the increased adoption of liquid-cooled IT hardware".
- **Status:** observed (survey 2025)

### C16-D-30
- **Claim:** Uptime's 2025 survey on rack density: the average of respondents' modal rack densities was almost 9 kW (8.3 kW in 2024); excluding facilities with typical density of 30 kW or above, 7.5 kW (6.8 kW in 2024). More than 80 % of responding operators say their facility has no racks above 30 kW (about the same share as the year before); around one in eight has some racks in the 30 to 59 kW range; cabinets above 100 kW exist but are rare. HPC or AI becomes the main driver of densified racks only above 60 kW per rack.
- **Source:** [1682] Donnellan and Judge (2025), Uptime Institute
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "More than 80% of the operators responding to our survey say their facility has no racks above 30 kW" ; "it is only above 60 kW per rack that these computationally intense workloads take primacy over enterprise software as the main driver of densified infrastructure."
- **Grade:** E5 (analyst survey, global, n about 709 for the density figure)
- **Limitation:** Global, all facility types including enterprise; not Europe-only and not AI-inference-specific; shows that the typical installed base is air-cooled while AI racks are a minority of sites. This is the strongest primary-survey evidence for the counter-position that air cooling remains adequate for most of today's IT load; it is silent about the AI halls being built now.
- **Status:** observed (survey 2025)

### C16-D-31
- **Claim:** Uptime's survey notes that collection of water-usage data was the only sustainability metric to rise slightly, led by a 5 percentage point increase in Europe, "presumably motivated by the EU's Energy Efficiency Directive (EED), which requires reporting of water usage"; worldwide, collection of water-consumption data stands at 47 %; energy consumption and PUE are tracked by 84 % and 74 % of respondents.
- **Source:** [1682] Donnellan and Judge (2025)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "led by a 5 percentage point increase in Europe, presumably motivated by the EU’s Energy Efficiency Directive (EED), which requires reporting of water usage."
- **Grade:** E5
- **Limitation:** Analyst's inference about the cause ("presumably"); survey dates April to May 2025, one reporting cycle after the EED duty began.
- **Status:** observed

### C16-D-32
- **Claim:** EUDCA, State of European Data Centres 2026 (Pb7 Research; anonymous survey in October 2025 of 69 colocation and hyperscale decision makers whose organisations represent about 59 % of the European colocation market by installed IT power): in answer to "What type of cooling do you use for high power racks?" (multiple answers allowed), 83.0 % said air cooled, 47.1 % direct liquid cooling (including direct-to-chip), 5.6 % immersion and 5.5 % other. Typical PUE about 1.36 for colocation; the EED dataset average for Europe is about 1.40; average WUE about 0.31 L/kWh for colocation; at least 62 % of operators use some form of water-based cooling; European data-centre electricity use "just under 60 TWh".
- **Source:** [1683] EUDCA and Pb7 Research (2026), Figure 8 and executive text
- **URL:** https://www.eudca.org/documents/content/ZlZXb4bRSRefaEVqya2I_Aoea?download=0
- **Retrieved:** 2026-12-04
- **Quote:** "Figure 8. Question: What type of cooling do you use for high power racks? (Multiple answers allowed)" with values "Air cooled: 83.0%", "DLC: 47.1%", "Immersion cooling: 5.6%"; "typical PUE levels of around 1.36 for colocation"
- **Grade:** E5 (industry association survey, N=69, skewed to the high end of the market per the report; not a fraction of capacity)
- **Limitation:** Counts operators that use a technology, not the share of capacity or racks; multiple answers; "high power racks" is not defined; sample is members and cooperating national associations. 83 % air cooling is evidence for the counter-position (air-cooled high-power racks are still widespread) and 47 % DLC is evidence that liquid is already offered by nearly half the surveyed operators. The two are compatible.
- **Status:** observed (survey October 2025; published 2026)

### C16-D-33
- **Claim:** In the same EUDCA survey (Figure 7), the average power per "AI-rack" in respondents' data centres was: under 20 kW 40.3 %; 20 to 29 kW 17.0 %; 30 to 49 kW 8.5 %; 50 to 99 kW 19.1 %; 100 kW or more 14.8 % of respondents. The report states that earlier racks required "moderate-density racks, in the 8kW to 12kW range" while AI clusters "now demand extreme densities, frequently exceeding 30–80 kW per rack".
- **Source:** [1683] EUDCA and Pb7 Research (2026), Figure 7 and AI text
- **URL:** https://www.eudca.org/documents/content/ZlZXb4bRSRefaEVqya2I_Aoea?download=0
- **Retrieved:** 2026-12-04
- **Quote:** "AI clusters now demand extreme densities, frequently exceeding 30–80 kW per rack, with next-generation designs capable of supporting multi-kW processors." (text wraps across columns in the PDF; checked against the extracted text)
- **Grade:** E5 (survey, N=69, share of respondents, not of racks)
- **Limitation:** 57.3 % of respondents (derived: 40.3 + 17.0) report average AI-rack power below 30 kW, which is consistent with the air-cooling counter-position for much current colocation AI capacity; 33.9 % (19.1 + 14.8) report 50 kW or more. The "30 to 80 kW" statement is the report's narrative and not tied to a table.
- **Status:** observed

### C16-D-34
- **Claim:** Maximum kW per rack offered in standard European colocation contracts: no primary source found that states a market-wide maximum. Operator-level data found: Green Mountain quotes up to 40 kW/m2 (not per rack) at SVG-Rennesøy (C16-D-15); EUDCA reports the distribution above (C16-D-33).
- **Source:** [1676], [1683]
- **URL:** as C16-D-15 and C16-D-32
- **Retrieved:** 2026-12-04
- **Quote:** n/a
- **Grade:** n/a
- **Limitation:** See Unverified: colocation price lists and contract maxima (CBRE, JLL, Digital Realty, Equinix) were not located in an opened primary source. Search-engine summaries mention a UK guide placing the air-cooling limit around 30 kW per rack and a Polish article citing 30 to 50 kW; both are marketing or trade-press statements that I did not open and do not record as verified.
- **Status:** n/a

## Unverified

- **Dry-cooler approach temperature.** A figure for the temperature difference between coolant and ambient air at a dry cooler (typically a few kelvin to ten kelvin) was not found in a primary source (a manufacturer datasheet or the ASHRAE liquid-cooling guideline). Not recorded. Tried: searches combined with LUMI, JUPITER; the LUMI slides give the 32 and 44 °C loop and a 10 MW dry-air back-up but no approach figure.
- **Helsinki, Oslo, Copernicus.** Hourly temperature counts for Helsinki (Finnish Meteorological Institute), Oslo (Met Norway) and a Copernicus/ERA5 data set were not computed. Only SMHI data (Stockholm, Luleå) are done. The SMHI file for Stockholm and Luleå runs through autumn 2026; I used full calendar years 2015 to 2025. No humidity or wet-bulb figure is provided; wet-bulb matters for evaporative and adiabatic systems.
- **Humidity, legionella, winter issues.** No source was opened on legionella risk in cooling towers, humidity control or winter icing; not recorded.
- **Swedish and Nordic water-reporting duties.** I did not open any Swedish statute or Finnish and Norwegian rule on data-centre water reporting. The only verified reporting duty is the EU one (EED Article 12 and Delegated Regulation 2024/1364 Annex II, W_IN). `fetch_eu_law sfs` was not run.
- **EED Article 12(5) follow-up.** Whether the Commission has delivered the report due on 15 May 2025 or proposed minimum performance standards or a net-zero pathway for data centres by December 2026: not checked.
- **Stockholm Data Parks primary page.** No stockholmdataparks.com or Stockholm Exergi page was opened; the 30-data-centres and 10 %-by-2035 figures seen in search summaries are not recorded.
- **Hamina and Falun measured values.** No measured delivered heat for Hamina (2025/26) and no primary-source PUE or rack figure for EcoDataCenter or Green Mountain AI halls. Third-party reports of 1.15 seasonal PUE (Falun) and 190/385 kW racks were not verified; the SWEP and DCD pages returned 403 or empty text.
- **Uptime Cooling Systems Survey 2025 / UII Data Report 181.** The page "DLC adoption remains slow and steady" and the PDF returned 403 or 404 to automated clients. A figure of 22 % of operators using DLC circulated in a vendor page and in a mgrid.org article (19 %); neither could be traced to an opened Uptime text, so neither is recorded.
- **Colocation maxima per rack and liquid-cooled share of European capacity** (CBRE, JLL, Dutch Data Center Association): not found in an opened primary source.
- **JUPITER PUE and measured heat reuse:** none found. A PUE of 1.122 for a different Jülich system (Otus, arXiv 2512.07401) surfaced in a search summary but I did not open the paper.
- **Finnish tax rule** (C16-D-10) is recorded from a CSC slide, not from the statute.
- **Water-consumption figures for the Nordic cases** (fjord, seawater, river): none verified beyond Green Mountain's "no extra water usage" statement (closed loop; E4) and JUPITER's 30 m3/h worst case.

## Conflicts

- **JUPITER GPU type:** the JSC slide says H100; heise and the EuroHPC description (GH200 Superchips, per heise) say GH200. Use GH200 (the chip name is another agent's check against NVIDIA datasheets).
- **JUPITER power:** the JSC slide gives 9 to 11 MW average, 17 MW peak for the Booster; a search summary of an earlier EuroHPC page says about 11 MW average (not opened by me); I report only the slide.
- **LUMI heat share:** 20 % of Kajaani district heat (2020 announcement, C16-D-09) against 26.7 GWh in 2023 (C16-D-06), roughly 9.5 % of 2019 sales; the figures differ in year and basis, and the project's realised share is not stated by CSC in the sources opened.
- **Rack density, Uptime against EUDCA:** Uptime reports a global modal average of about 9 kW (7.5 kW excluding high-density outliers) and more than 80 % of operators with no rack above 30 kW; EUDCA's high-end-skewed European sample reports that 42.4 % of respondents average 30 kW or more per AI rack (8.5 + 19.1 + 14.8). These measure different things (all racks against AI racks; global against European colocation and hyperscale), not a contradiction.
- **PUE, Nordic against temperate:** Google's table shows Hamina (about 1.09 to 1.10) similar to Dublin, St. Ghislain and Eemshaven (1.07 to 1.09) and above Fredericia (1.06 to 1.07). Green Mountain and Uptime claim a cold-climate advantage. For hyperscale, with liquid or advanced air systems, the climate advantage in PUE is small; for smaller or older air-cooled halls the climate matters more (the EUDCA report says small, older facilities with no water-based cooling have higher PUE). I do not claim to resolve this.
