# Claims ledger, Chapter 16 (Power and cooling), assignment R16B: cooling technologies, coolant temperatures, water. Retrieved 2026-12-04. Source numbers 1621 to 1645.

Method note. "Opened" means the page or file was read in this session; for PDFs the text was extracted locally and the quoted line was read in the extract. Quotes marked [fetch summary] come from a WebFetch answer, not from raw page text, and must be re-checked against the live page by the fact-checker. Derived figures (my own arithmetic) are marked DERIVED and carry no source grade of their own.

## A. ASHRAE classes

### C16-B-01
- **Claim:** In the Fifth Edition of ASHRAE's Thermal Guidelines (2021) the liquid-cooling (W) classes are renamed with the upper facility-water temperature in the name: W17 (previously W1), W27 (W2), W32 (W3), W40 (new), W45 (W4), W+ (W5); all carry a lower limit of 2 °C.
- **Source:** [1621] ASHRAE TC 9.9 (2021), Emergence and Expansion of Liquid Cooling in Mainstream Data Centers
- **URL:** https://www.ashrae.org/File%20Library/Technical%20Resources/Bookstore/Emergence-and-Expansion-of-Liquid-Cooling-in-Mainstream-Data-Centers_WP.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "All classes will carry a lower temperature limit of 2°C (35.6°F). The classes are newly named as follows: W17 (previously W1), W27 (W2), W32 (W3), W40 (new), W45 (W4), and W+ (W5)."
- **Grade:** E2 (standards-body white paper that summarises the guideline; the class tables themselves are in the paid Fifth Edition, not opened)
- **Limitation:** The white paper reports the rename; it does not print the full class table. The numeric upper limit of W+ is not defined ("above 45 °C"). Check the class ranges against the Fifth Edition itself if the chapter prints a table.
- **Status:** in force (2021 edition)

### C16-B-02
- **Claim:** A server is only in a class if it delivers full performance over the whole class range: "operating within a particular environmental class requires full performance of the equipment over the entire environmental range of the specified class, based on nonfailure conditions" (Fifth Edition wording as quoted by TC 9.9).
- **Source:** [1621] ASHRAE TC 9.9 (2021)
- **URL:** same as C16-B-01
- **Retrieved:** 2026-12-04
- **Quote:** "operating within a particular environmental class requires full performance of the equipment over the entire environmental range of the specified class, based on nonfailure conditions."
- **Grade:** E2
- **Limitation:** Describes the rule; whether any given product complies is the vendor's claim (E3).
- **Status:** in force

### C16-B-03
- **Claim:** The Fifth Edition adds an air-cooled high-density class H1 with an allowable range of 15 to 25 °C and a recommended range of 18 to 22 °C, for equipment that cannot meet the A2 range when loaded.
- **Source:** [1621] ASHRAE TC 9.9 (2021)
- **URL:** same as C16-B-01
- **Retrieved:** 2026-12-04
- **Quote:** "a new H1 class is created for high density, air cooled IT equipment with an allowable range of 15°C to 25°C (59°F to 77°F)and a recommended range of 18°C to 22°C (64.4°F to 71.6°F)."
- **Grade:** E2
- **Limitation:** Secondary reports (not used) give a conflicting lower allowable bound (5 or 15 °C); this white paper says 15 °C. Humidity and dew-point limits not recorded.
- **Status:** in force

### C16-B-04
- **Claim:** The recommended air range for classes A1 to A4 is 18 to 27 °C and class A4 allows 5 to 45 °C air, as summarised in an OCP white paper authored by Meta, Rittal, Amphenol, nVent and Boyd. The same text defines W17 as facility water of 2 to 17 °C and W27 as 2 to 27 °C.
- **Source:** [1623] OCP (2023), Evaluating the Limits of Door Heat Exchanger Solutions Optimized for Open Rack V3
- **URL:** https://www.opencompute.org/documents/acs-door-hx-whitepaper-final-230419-pdf/
- **Retrieved:** 2026-12-04
- **Quote:** "Class A1-A4 Recommended (18°C-27°C air, -9—15°C max Dew Point, 60% RH)"; "Class A4 (5°C-45°C air, 24°C max Dew Point, 8%-90% RH)"; "W17 indicates a FWS temperature range of 2°C - 17°C, W27 corresponds to a range of 2°C - 27°C."
- **Grade:** E3 (industry white paper restating ASHRAE; not the ASHRAE text)
- **Limitation:** Secondary restatement. The A1, A2, A3 allowable ranges were NOT verified from a primary ASHRAE page (ashrae.org returned 403 to automated clients; the paid Fifth Edition reference card was not found). Do not print an A1 to A3 allowable table from this ledger.
- **Status:** in force

### C16-B-05
- **Claim:** TC 9.9 notes that A4 (45 °C air) support, once easy to obtain, has slipped back for hyper-dense platforms to A3 or A2, and that facility temperatures "may need to decrease" as socket power rises (300 to 400 W socket power makes 1U/2U air cooling difficult; case temperature limits are moving from 80 to 90 °C towards low 70s °C for CPUs with HBM).
- **Source:** [1621] ASHRAE TC 9.9 (2021)
- **URL:** same as C16-B-01
- **Retrieved:** 2026-12-04
- **Quote:** "Most cold plate solutions today can live easily on W32 water with case temperatures in the 80°C–90°C range. It won't be long before case temperature requirements drop into the low 70°C temperatures, especially for CPUs with high-bandwidth memory."
- **Grade:** E2 (expert-committee statement; a trend assertion, not a measurement)
- **Limitation:** 2021 statement about CPUs and 2021-era HBM parts; not a measurement of current accelerators. Written before 1 kW-class GPUs.
- **Status:** in force (statement of the committee, 2021)

## B. Physics inputs and flow per kW

### C16-B-06
- **Claim:** Pure water at 0.1 MPa and 310 K (36.85 °C): density 993.38 kg/m3 and specific heat Cp 4.1792 J/(g K); at 300 K 996.56 kg/m3 and 4.1806 J/(g K); at 330 K 984.79 kg/m3 and 4.1837 J/(g K).
- **Source:** [1643] NIST Chemistry WebBook, Isobaric Properties for Water
- **URL:** https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7732185&Type=IsoBar&Digits=5&P=0.1&THigh=330&TLow=290&TInc=10&RefState=DEF&TUnit=K&PUnit=MPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm
- **Retrieved:** 2026-12-04
- **Quote:** table row "310.00 | 0.10000 | 993.38 | ... | Cv 4.0876 | Cp 4.1792 | ... liquid" (columns Temperature K, Pressure MPa, Density kg/m3, Cp J/g*K)
- **Grade:** E2 (NIST Standard Reference Data)
- **Limitation:** Pure water. A technology cooling loop is usually a glycol mix (see C16-B-07).
- **Status:** in force

### C16-B-07
- **Claim:** An inhibited propylene-glycol heat-transfer fluid at 30 % by volume has, at 40 °C, a specific heat of 3.903 kJ/(kg K) and a density of 1019.56 kg/m3; at 40 % by volume the values are 3.768 kJ/(kg K) and 1026.49 kg/m3. The OCP document calls its glycol case "PG25" (25 % PG) but gives no cp/density; PG25 lies between water (4.18) and the 30 % row (3.90).
- **Source:** [1644] Dow (Form No. 180-01314-1019), DOWFROST Heat Transfer Fluid TDS
- **URL:** https://cdn.shopify.com/s/files/1/0299/3356/8138/files/DOWFROST_Inhibited_Food_Grade_Propylene_Glycol_Heat_Transfer_Fluid_Technical_Data_Sheet.pdf
- **Retrieved:** 2026-12-04
- **Quote:** table "Saturation Properties of DOWFROST Heat Transfer Fluid at 30% Propylene Glycol Concentration by Volume": "40 (104) 3.903 (0.933) 1019.56 (63.65)"
- **Grade:** E3 (manufacturer data sheet for one commercial product)
- **Limitation:** Dow publishes 30, 40 and 50 % tables, not 25 %. A 25 % value is an interpolation (cp roughly 3.95 to 4.0 kJ/(kg K), density about 1015 kg/m3, DERIVED, unverified). The file was fetched from a reseller's CDN, not dow.com; the date (October 2019) is read from the form number and is not printed as a date.
- **Status:** shipped (product data)

### C16-B-08
- **Claim:** OCP's liquid-cooling guidelines recommend a coolant temperature rise of 7.5 to 12 °C across the cold-plate loop, equal to 1.25 to 2.0 L/min per kW for PG25-based coolant, with a typical design target of 10 °C rise, 1.5 L/min per kW; a higher rise benefits PUE at a cooling-performance cost.
- **Source:** [1622] OCP OAI Cooling workstream (2023), OCP OAI System Liquid Cooling Guidelines
- **URL:** https://www.opencompute.org/documents/oai-system-liquid-cooling-guidelines-in-ocp-template-mar-3-2023-update-pdf
- **Retrieved:** 2026-12-04
- **Quote:** "it's recommended to keep the coolant temperature rise between 7.5°C and 12°C, which is equivalent to a flow rate / heat dissipation ratio of 1.25 LPM/kW~2.0 LPM/kW, based on the properties of PG25 based coolants. A typical design target is 10°C temperature rise, i.e. 1.5 LPM/kW."
- **Grade:** E2 (open-industry guideline by Meta, Microsoft, Intel and component makers; explicitly "not a specification")
- **Limitation:** Written for 8-OAM training servers (2023), not for rack-scale designs; hyperscaler contributors' best practice. The document says it "is not a specification".
- **Status:** in force (guideline, March 2023 update)

### C16-B-09
- **Claim:** DERIVED check of C16-B-08: for PG25 with cp about 3.95 kJ/(kg K) and density about 1.03 kg/L, 1 kW at a 10 K rise needs about 1.47 L/min; for pure water (C16-B-06) about 1.44 L/min. The OCP figure of 1.5 L/min per kW is consistent with both.
- **Source:** derived from [1643], [1644] and [1622]; not a source claim
- **URL:** n/a
- **Retrieved:** 2026-12-04
- **Quote:** n/a (arithmetic: Q = m_dot x cp x dT; 1000 W / (3950 J/kgK x 10 K) = 0.0253 kg/s = 1.52 kg/min = 1.47 L/min at 1.03 kg/L)
- **Grade:** none (calculation; inputs graded E2/E3)
- **Limitation:** PG25 cp is interpolated (C16-B-07). Use as the book's own worked example, labelled as such.
- **Status:** n/a

### C16-B-10
- **Claim:** OCP states that a typical operation range for one OAM cold plate is 1 to 2 L/min, i.e. 4 to 16 L/min per chassis, and groups hyperscaler coolant supply choices in three bands: 40 to 45 °C (high), 30 to 37 °C (medium) and 15 to 25 °C (low) secondary supply.
- **Source:** [1622] OCP (2023)
- **URL:** same as C16-B-08
- **Retrieved:** 2026-12-04
- **Quote:** "Group 1: High coolant temperature, 40 ~ 45 °C secondary supply ... Group 2: Medium coolant temperature, 30 ~ 37 °C secondary supply ... Group 3: Low coolant temperature, 15 ~ 25 °C secondary supply"
- **Grade:** E2
- **Limitation:** Describes what hyperscale users "in deployment or desire to have"; no deployment counts. The high band is tied to "lower cooling capability" and to liquid-to-air hybrids such as rear doors and sidecars.
- **Status:** in force (guideline)

## C. GB200 NVL72 and vendor reference designs

### C16-B-11
- **Claim:** At GTC 2024 the GB200 NVL72 rack was described as a 120 kW rack whose coolant enters at 25 °C at 2 L/s and leaves 20 K warmer; the vast majority of heat goes to direct-to-chip liquid, with low-power peripherals (NICs, storage) air-cooled by 40 mm fans.
- **Source:** [1625] Mann (2024), The Register
- **URL:** https://www.theregister.com/on-prem/2024/03/21/a-closer-look-at-nvidias-120kw-dgx-gb200-nvl72-rack-system/912087
- **Retrieved:** 2026-12-04
- **Quote:** "coolant enters the rack at 25C at two liters per second and exits 20 degrees warmer." [fetch summary]
- **Grade:** E5 (press report of a vendor presentation)
- **Limitation:** Press account of a keynote statement, not a datasheet. It conflicts with the vendor-integrator figures in C16-B-12 (see Conflicts). 2 L/s at 20 K is DERIVED to about 165 kW of water-equivalent capacity, above the 120 kW rack.
- **Status:** shipped (GB200 NVL72)

### C16-B-12
- **Claim:** A server maker's documentation for NVIDIA GB200 NVL72 gives a maximum liquid inlet of 45 °C, a maximum return of 65 °C and flow "up to" 130 L/min per rack; its stand-alone liquid-to-air rack unit removes 75 kW at 110 L/min with coolant 10 K above ambient, and for a 35 °C ambient the rack is split 17 kW air and 115 kW liquid at 130 L/min.
- **Source:** [1626] QCT (2025), QoolRack Stand-alone, Advanced Liquid Cooling for NVIDIA GB200 NVL72 Systems
- **URL:** https://blog.qct.io/wp-content/uploads/2025/04/QCT-Qoolrack-Stand-Alone_Advanced-Liquid-Cooling-for-NVIDIA-GB200-NVL72-Systems.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "The maximum liquid inlet temperature is 45° Celsius, while the maximum liquid return temperature is 65° Celsius. Additionally, the flow rate needed in this system goes up to 130 liters per minute (LPM) per rack."; "the air cooling requires 17 kW, and the liquid cooling requires 115 kW."
- **Grade:** E3 (OEM/ODM specification of a partner product, not NVIDIA's own document)
- **Limitation:** Integrator's statement about its own implementation; the 17/115 split sums to 132 kW (a power-shelf rating, see C16-B-13) and may be a design case, not a measured one. The page date is given only as "2025" (the upload path is 2025/04). Chips are liquid cooled; SSD, M.2 riser and NIC are air cooled by fans in the tray.
- **Status:** shipped

### C16-B-13
- **Claim:** DERIVED from C16-B-12: 115 kW liquid at 130 L/min implies a coolant rise of about 12.8 K for water and about 13.3 K for a 30 % PG mix; the liquid share is 115 of 132 kW, about 87 %.
- **Source:** derived from [1626], [1643], [1644]
- **URL:** n/a
- **Retrieved:** 2026-12-04
- **Quote:** n/a (dT = 115 000 W / (130/60 L/s x 0.9934 kg/L x 4179 J/kgK) = 12.8 K; with 1.0196 kg/L and 3903 J/kgK = 13.3 K)
- **Grade:** none (calculation)
- **Limitation:** Rise is far below the 20 K implied by 45 to 65 °C; the 130 L/min is a ceiling, not a design point at 115 kW. Use for the book's rack worked example with the stated assumptions.
- **Status:** n/a

### C16-B-14
- **Claim:** NVIDIA's DGX B200 user guide lists system power of 14.3 kW max, 1,550 CFM airflow, 48,794 BTU/hr heat output and an operating temperature of 10 to 35 °C (an air-cooled eight-GPU server).
- **Source:** [1642] NVIDIA (2025), Introduction to NVIDIA DGX B200 Systems
- **URL:** https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html
- **Retrieved:** 2026-12-04
- **Quote:** "14.3 kW max."; "1,550 CFM"; "48,794 BTU/hr"; "10°C to 35°C (50˚F to 95˚F)" [fetch summary]
- **Grade:** E3
- **Limitation:** Maximum, not typical. The page does not state "air-cooled" in the extract; the airflow and BTU lines support it. 48,794 BTU/hr is 14.3 kW, DERIVED check.
- **Status:** shipped

### C16-B-15
- **Claim:** NVIDIA's DGX H100 SuperPOD design guide lists the DGX H100 as air-cooled at 10.2 kW per system, 40.8 kW for four systems in a rack, requires "157 ft3/min per kilowatt", lists an operating range of 5 to 30 °C (ASHRAE recommended 18 to 27 °C, allowable up to 30 °C) and says "limitations in cooling capacity could constrain rack power density."
- **Source:** [1641] NVIDIA (2023), DGX SuperPOD Data Center Design (DGX H100)
- **URL:** https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/planning.html
- **Retrieved:** 2026-12-04
- **Quote:** "DGX H100 systems are optimally deployed at a rack density of four systems per rack."; "the design requires a minimum airflow of 157 ft 3/min (4.445 m3/min) per kilowatt." [fetch summary]
- **Grade:** E3
- **Limitation:** Vendor design guide, a counter-position datum: a 40 kW air-cooled rack is vendor-supported for this generation. 10.2 kW is a maximum, not typical. Table 2 and Table 1 values were read through a fetch summary.
- **Status:** shipped

### C16-B-16
- **Claim:** NVIDIA states that its next-generation ("Rubin") design supports coolant at up to 45 °C entering the chip (exiting about 55 °C), enabling chiller-less operation with dry coolers in suitable climates; it also claims that a 50 MW facility saves over USD 4 million a year in cooling energy and water costs, and that each degree of higher chiller plant temperature cuts cooling energy by about 4 %.
- **Source:** [1624] Parker (2026), NVIDIA Blog, 21 June 2026
- **URL:** https://blogs.nvidia.com/blog/liquid-cooling-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "the coolant entering a fully liquid-cooled chip at 45 degrees Celsius exits at roughly 55 degrees"; "chillers may turn on just a few days a year when the outside air temperature demands it." [fetch summary]
- **Grade:** E4 (vendor-reported; a marketing blog)
- **Limitation:** Vendor blog, no method; the savings figure has an unstated baseline and the platform is announced or expected, not shown shipped (check status against NVIDIA product pages before the chapter says "available"). Label as vendor claim.
- **Status:** announced (as of the 21 June 2026 post; verify before use)

### C16-B-17
- **Claim:** Supermicro states that its DLC-2 liquid cooling reaches "up to 98%" heat capture per server rack, allows inlet liquid up to 45 °C, has an in-rack CDU rated 250 kW per rack, and cuts data-centre power use by up to 40 % and TCO by up to 20 % against air cooling.
- **Source:** [1627] Super Micro Computer (2025), press release 14 May 2025
- **URL:** https://www.supermicro.com/en/pressreleases/supermicros-dlc-2-next-generation-direct-liquid-cooling-solutions-aims-reduce-data
- **Retrieved:** 2026-12-04
- **Quote:** "nearly full liquid-cooling heat capture coverage, at up to 98% per server rack"; "allow for an increase in the inlet liquid temperature at up to 45°C" [fetch summary]
- **Grade:** E4
- **Limitation:** Vendor-reported, "up to"; achieved by cold plates on memory, VRMs and other parts. Not independently measured; the 40 % and 20 % have an unstated air-cooled baseline.
- **Status:** announced/shipped (press release, May 2025; shipping status of every configuration not checked)

## D. Share of heat to liquid, rear doors, immersion, CDUs

### C16-B-18
- **Claim:** Vertiv's 2021 white paper says direct-to-chip cooling "typically" removes 70 to 75 % of the heat of the equipment in a rack, because cold plates cover CPUs, GPUs and memory but not power supplies and other parts, so a hybrid approach with air is needed.
- **Source:** [1628] Vertiv (2021), Understanding Data Center Liquid Cooling Options and Infrastructure Requirements
- **URL:** https://www.vertiv.com/globalassets/documents/white-papers/vertiv-liquid-cooling-wp-en-na-sl-70807-web_332687_0.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Typically, direct-to-chip cooling can remove 70-75% of the heat generated by the equipment in the rack, requiring a hybrid approach to cooling."
- **Grade:** E3 (vendor white paper, 2021)
- **Limitation:** 2021 server designs. Newer designs add cold plates on more components (C16-B-12 implies about 87 %; C16-B-17 claims up to 98 %). The 70 to 80 % figure sometimes quoted is therefore dated and design-specific. No independent measurement found in this session.
- **Status:** shipped (2021 designs)

### C16-B-19
- **Claim:** In an OCP door-heat-exchanger study, a rack of 30 kW IT load with 1,500 cfm air at 32 °C and 30 °C water in a hybrid design has total fan power of only 1.5 % of rack IT capacity; the paper also states that fan power at 10 to 20 % of server power is common for denser servers, and that an increase of server fan power from 2 % to 10 % equals an 8 % loss of UPS capacity.
- **Source:** [1623] OCP (2023), Door HX white paper
- **URL:** https://www.opencompute.org/documents/acs-door-hx-whitepaper-final-230419-pdf/
- **Retrieved:** 2026-12-04
- **Quote:** "a 30kW rack could be cooled with 1500cfm of air (@ 32°C) and 30°C water supply, resulting in a total fan power of only 1.5% of the rack IT capacity"; "enabling 30°C ambient air with 27°C facility water supply."
- **Grade:** E2 (open-industry paper with engineering analysis; authors from Meta and suppliers who sell the product)
- **Limitation:** Analytical model with stated assumptions (30 kW rack, 30 °C ambient, sea level), made by door-HX vendors; not a field measurement. The same paper cites Uptime's 2022 survey that typical rack power was still under 20 kW.
- **Status:** shipped (rear-door products); the paper is dated 2023

### C16-B-20
- **Claim:** TC 9.9 states that fan power in servers has fallen from as high as 20 % to as low as 2 % of server power in some cases, but that 10 to 20 % is not uncommon for some dense servers; in a 50 kW rack this is at least 5 kW.
- **Source:** [1621] ASHRAE TC 9.9 (2021)
- **URL:** same as C16-B-01
- **Retrieved:** 2026-12-04
- **Quote:** "might consider total cost of ownership (TCO) implications of 10% to 20% fan power inside the server. In a 50 kW rack, the fan power translates to be at least 5 kW."
- **Grade:** E2
- **Limitation:** Range, not a measurement of a named server.
- **Status:** in force (2021)

### C16-B-21
- **Claim:** Google reports that Project Deschutes, its single-phase CDU specification (compatible with water and PG25), is rated 2,000 kW thermal load with a 3 K approach temperature, 500 GPM secondary flow, 74 kW pump power, and that the specifications and qualification criteria have been released through OCP.
- **Source:** [1631] Kabbani (2025), Project Deschutes: A 2MW CDU
- **URL:** https://arpa-e.energy.gov/sites/default/files/2026-01/Day1_06b_Google_Kabbani.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Thermal load (kW) 2000"; "Approach temperature (°C) 3"; "Secondary flow (GPM) 500"; "Power consumption (kW) 74"
- **Grade:** E4 (operator-reported design specification, 4-page slide deck)
- **Limitation:** Specification of a design, not operating data; prototypes were demonstrated by vendors (Boyd, Coolermaster, Delta, Envicool, Nidec, nVent, Stulz, Vertiv) in November 2025; production availability not verified. 500 GPM at 2 MW is about 3.8 L/min per kW only if read against a 4 K rise; do not derive a design rise from the deck.
- **Status:** announced (specification released; production CDUs not verified)

### C16-B-22
- **Claim:** Immersion cooling is specified by OCP in Immersion Requirements Rev 2.10 (first published 20 May 2019, Rev 2.00 21 January 2022, amended 18 August 2023); it divides immersion into single-phase (circulating dielectric liquid, no phase change) and two-phase (evaporation and condensation), in enclosed chassis or open baths.
- **Source:** [1645] OCP (2023), Immersion Requirements Rev 2.10
- **URL:** https://www.opencompute.org/documents/ocp-acs-immersion-requirements-rev-2-1-pdf/
- **Retrieved:** 2026-12-04
- **Quote:** "Single-phase immersion uses a circulation method for the dielectric liquid across the IT equipment and a heat exchanging approach."; "Two-phase immersion uses an evaporation process to cool the IT equipment and transfer the heat."
- **Grade:** E2
- **Limitation:** Requirements document; says nothing about deployment volume. Authors include Promersion, Intel, Schneider Electric, Iceotope, Flex, TMGcore and Cargill, i.e. immersion suppliers.
- **Status:** in force (amended August 2023; later revisions not checked)

### C16-B-23
- **Claim:** In Uptime Institute's 2024 Cooling Systems Survey 22 % of respondents use some direct liquid cooling and 61 % do not but would consider it; among DLC users (n=94) 64 % use water-cooled cold plates, 30 % dielectric cold plates, 26 % single-phase full immersion, 13 % two-phase full immersion and 10 % partial immersion (multiple answers).
- **Source:** [1638] Uptime Institute (2024), 2024 Cooling Systems Survey: Direct Liquid Cooling Results
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2024.Cooling.Survey.Report.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "A total of 22% of respondents report their organization is making some use of DLC in their facilities. Three in five (61%) say they are not currently using DLC, but would consider doing so in the future."
- **Grade:** E1/E2 border: independent industry survey with a stated method (survey, n=964 overall; the DLC-use question n=453; the type question n=94); graded E2.
- **Limitation:** Self-reported, self-selected respondents, mostly enterprise and colocation, not hyperscale; small subsample for types (n=94). The survey is two years old as of December 2026; a 2025 Cooling Systems Survey exists (Uptime pages returned 403 and were not opened).
- **Status:** n/a (survey, May 2024)

### C16-B-24
- **Claim:** In the same survey, nearly half of DLC users have DLC on fewer than 10 % of their IT racks; the leading reasons to expand are the need to handle higher-density racks (76 %) and higher-powered servers (49 %); the main barriers are increased cost (41 %), reliability concerns (38 %), limited vendor choice (30 %), maintenance (29 %) and coolant leaks (27 %).
- **Source:** [1638] Uptime Institute (2024)
- **URL:** same as C16-B-23
- **Retrieved:** 2026-12-04
- **Quote:** "Nearly half of DLC users report that less than 10% of their organization's IT racks currently utilize DLC."; "Current need to handle higher-density IT racks 76%"; "Increased cost 41%"; "Reliability concerns 38%"
- **Grade:** E2
- **Limitation:** As C16-B-23; benefit and barrier questions have n=86.
- **Status:** n/a

### C16-B-25
- **Claim:** Asked at what rack density air cooling becomes so costly or inadequate that DLC becomes necessary (n=820), the largest group (29 %) said 20 to 29 kW, then 30 to 39 kW (19 %), 10 to 19 kW (14 %), 40 to 49 kW (10 %), 50 to 59 kW (7 %), 1 to 9 kW (6 %).
- **Source:** [1638] Uptime Institute (2024)
- **URL:** same as C16-B-23
- **Retrieved:** 2026-12-04
- **Quote:** "At what IT rack power density do you think air cooling is so costly (or unable to meet cooling requirements) that the use of direct liquid cooling becomes necessary? (n=820)"
- **Grade:** E2 (operator opinion survey)
- **Limitation:** An opinion, not a measurement; the 60 kW or more bucket was in the chart but its percentage was not legible in the extract (8 % read, unverified). Percentages are as read from a chart.
- **Status:** n/a

## E. Operator reports at scale

### C16-B-26
- **Claim:** Google states that it has deployed liquid cooling "at GigaWatt scale across more than 2000 TPU Pods in the past seven years" with fleet-wide CDU availability of about 99.999 % since 2020; the Hot Chips/ITherm 2025 deck puts the liquid-cooled fleet at about 1 GW of total deployed capacity by 2024.
- **Source:** [1629] Iyengar and Huffman (2025), Google Cloud Blog; [1630] Padilla (2025)
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit ; https://hc2025.hotchips.org/assets/program/tutorials/HC2025.T1DCRacks.S3.Padilla.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "we've deployed liquid cooling at GigaWatt scale across more than 2000 TPU Pods in the past seven years with remarkable uptime — consistently at about 99.999%." [fetch summary]; slide: "By 2024, Google's liquid cooled fleet had grown to ~1 GW total deployed fleet capacity" (read from PDF text)
- **Grade:** E4 (operator-reported, unaudited)
- **Limitation:** Self-reported; "GigaWatt scale" is a capacity figure (facility or IT power not stated); the uptime figure applies to the CDU, not to the TPU fleet. The blog date is 29 April 2025.
- **Status:** shipped (in operation since 2018 for TPU v3)

### C16-B-27
- **Claim:** Google reports that liquid cooling let it double chip density and quadruple the size of the liquid-cooled TPU v3 supercomputer compared with air-cooled TPU v2 (1,024 chips over 8 racks against 256 chips over 4 racks); TDP of the liquid-cooled TPU v3 was 1.6 times that of TPU v2, and pump power per chip was under 5 % of the fan power needed to cool commensurate TDPs with air.
- **Source:** [1630] Padilla (2025), Hot Chips 2025 / ITherm 2025
- **URL:** https://hc2025.hotchips.org/assets/program/tutorials/HC2025.T1DCRacks.S3.Padilla.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Pump power consumption per liquid cooled TPUv3 was less than 5% of the per chip fan power required for air cooling commensurate TDPs."
- **Grade:** E4
- **Limitation:** Operator comparison of two chip generations (TPU v2 against v3), not a controlled comparison of cooling methods; v3 is a 2018 product.
- **Status:** shipped (historic)

### C16-B-28
- **Claim:** Google gives the physical reason for liquid: water carries about 4,000 times more heat per unit volume than air for the same temperature change, and its thermal conductivity is about 30 times greater.
- **Source:** [1629] Iyengar and Huffman (2025)
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "Water can transport approximately 4000 times more heat per unit volume than air for a given temperature change, while the thermal conductivity of water is roughly 30 times greater than air." [fetch summary]
- **Grade:** E4 (statement by an operator; the physics itself can be checked against NIST, E2)
- **Limitation:** Volumetric heat capacity ratio: check against [1643] (water about 4.18 MJ/m3K against air about 1.2 kJ/m3K gives about 3,500; DERIVED, air property not sourced here).
- **Status:** n/a

### C16-B-29
- **Claim:** Microsoft says its dedicated liquid-cooling "sidekick" for Maia 100 was "the first use of direct-to-chip liquid cooling units in existing air-cooled datacenters", and that it open-sourced its liquid-to-air heat exchanger unit (HXU) designs through OCP at the 2024 Global Summit.
- **Source:** [1632] Microsoft (2024), Liquid cooling heat exchanger units infographic
- **URL:** https://datacenters.microsoft.com/wp-content/uploads/2025/04/Liquid_Cooling_Infographic_FINAL-3.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "The introduction of the dedicated liquid cooling "sidekick" for Microsoft's Maia 100 marked the first use of direct-to-chip (DTC) liquid cooling units in existing air-cooled datacenters." (read from PDF text)
- **Grade:** E4
- **Limitation:** Qualitative; no capacity, temperature or fleet count given. "First" is Microsoft's own wording and is not used by the book without that attribution. The PDF metadata shows creation December 2024.
- **Status:** shipped (Maia 100 sidekick; scale not stated)

### C16-B-30
- **Claim:** Microsoft reported in April 2021 that it was running two-phase immersion cooling in production at Quincy, Washington, with a fluid designed to boil at 122 °F (50 °C), and that two-phase immersion "reduced power consumption for any given server by 5% to 15%".
- **Source:** [1633] Roach (2021), Microsoft Source
- **URL:** https://news.microsoft.com/innovation-stories/datacenter-liquid-cooling/
- **Retrieved:** 2026-12-04
- **Quote:** "We are the first cloud provider that is running two-phase immersion cooling in a production environment" [fetch summary]
- **Grade:** E4
- **Limitation:** A 2021 report. I found no Microsoft statement in this session on whether immersion is still in production; a trade-press article (ServeTheHome, June 2023, E5, not recorded as a source) says Microsoft and Meta "have effectively halted two-phase immersion cooling research", which is the author's characterisation and is unverified. The 5 to 15 % is server power, not facility energy.
- **Status:** shipped (pilot/production tank, 2021); present status unverified

### C16-B-31
- **Claim:** In the HPE/LRZ test of a four-node Cray EX2500 (EX235A, MI250X) system under 100 % direct liquid cooling, raising the inlet temperature to the compute blades from 25 to 40 °C raised average HPL node power from 2,582 W to 2,651 W and lowered HPL performance by 1.4 % and efficiency by 4.0 %; HPCG efficiency fell 5.95 %. The authors give a cooling efficiency ratio of 12 for chiller-supported cold water (25 °C IT inlet) and 59 for chiller-less warm water (40 °C IT inlet).
- **Source:** [1640] Wilde, Ott, Guyan and Martin (2024), CUG 2024
- **URL:** https://cug.org/proceedings/cug2024_proceedings/includes/files/pres106s2.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "40 2651 140490 (-1.4%) 52.993 (-4.02%)" (HPL row, inlet 40 °C); "Chiller-less (Warm Water) (40℃ inlet IT) 59"; "Chiller supported (Cold Water) (20℃ facility cooling loop outlet – 25℃ inlet IT ) 12"
- **Grade:** E4 (measurement, but vendor and a user site co-authored; slide deck, four nodes, benchmark loads)
- **Limitation:** Four nodes at constant flow; HPL and HPCG only; the performance drop is larger between 35 and 40 °C. CER is heat removed per watt of cooling power at one site (LRZ), not a PUE. A clear measured cost of warm water, useful against claims that 45 °C is free.
- **Status:** shipped

### C16-B-32
- **Claim:** LUMI (HPE Cray EX, Kajaani, Finland) uses a 32 °C inlet for its DLC cabinet CDUs, free cooling with dry coolers of 10 MW total capacity "no water consumption", and heat pumps (3 units, 7.2 MW cooling, 9 MW heating); its cooling outlet is about 40 °C, which is below district-heating temperature, so heat pumps lift it; the heat pumps run mostly at 60 to 85 % partial load and have "required lot of maintenance and adjustment".
- **Source:** [1639] Robertsén (2024), Sustainability in HPC, a look at LUMI
- **URL:** https://www.bnl.gov/modsim/events/2024/files/talks/fredrik-robertsen.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "32°C inlet for DLC HPC cabinet CDUs"; "The problem is that our outlet temperature is around 40c, district heating is far above that"; "Heat pumps has required lot of maintenance and adjustment to get efficiency on reasonable level"
- **Grade:** E4 (operator presentation; no audit)
- **Limitation:** One operator slide deck, August 2024 (footer date 8/14/2024). The slide data on the heat-reuse share (ERF) was not read in detail. Cross-reference only; Chapter 19 develops reuse.
- **Status:** shipped

### C16-B-33
- **Claim:** The LUMI deck also states that real workloads draw about 40 to 60 % of HPL power on the GPU partition, and that heat pumps are difficult to run on HPC load swings (a buffer tank on the CDU outlet side is suggested).
- **Source:** [1639] Robertsén (2024)
- **URL:** same as C16-B-32
- **Retrieved:** 2026-12-04
- **Quote:** "Real workloads ~40..60% from HPL power usage on GPU partition"; "Heat pumps are difficult to operate on HPC load swings"
- **Grade:** E4
- **Limitation:** HPC (research) workload on one system; not an AI inference fleet.
- **Status:** shipped

## F. Water

### C16-B-34
- **Claim:** ISO/IEC 30134-9:2022 (edition 1.0, published 2022-03-24) specifies water usage effectiveness (WUE) as a KPI for the water consumption of a data centre during its use phase.
- **Source:** [1636] ISO/IEC (2022), ISO/IEC 30134-9:2022
- **URL:** https://webstore.iec.ch/en/publication/75152
- **Retrieved:** 2026-12-04
- **Quote:** "This document specifies water usage effectiveness (WUE) as a key performance indicator (KPI) for quantifying the water consumption of a data centre during the use phase of the data centre life cycle." [fetch summary]
- **Grade:** E2 (standard; only the abstract was read)
- **Limitation:** The standard's text (formula, boundaries, units) is paywalled and not opened. The Green Grid origin (White Paper 35, 2011: annual site water use in litres divided by IT equipment energy in kWh) was confirmed only through a search snippet, not an opened page, and is therefore not recorded as verified.
- **Status:** in force

### C16-B-35
- **Claim:** LBNL (December 2024) estimates that US data centres directly consumed about 66 billion litres of water in 2023 (21.2 billion in 2014), 84 % of it by hyperscale and colocation facilities and 12 % by internal data centres, with hyperscale consumption in 2028 expected between 60 and 124 billion litres; the indirect water footprint from electricity use is "nearly 800 billion liters" (4.52 L/kWh on 178 TWh).
- **Source:** [1635] Shehabi et al. (2024), 2024 United States Data Center Energy Usage Report, LBNL-2001637
- **URL:** https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "By 2023, hyperscale and colocation account for 84% of the 66-billion-liter total, while internal data centers fell to just 12%"; "The total indirect water footprint of U.S. data centers is nearly 800 billion liters"
- **Grade:** E2 (national-laboratory report to Congress; modelled estimates, not metering)
- **Limitation:** Modelled with assumptions about cooling system types; United States only. The PDF text I extracted carries a running header "EMBARGOED REPORT: DO NOT DISTRIBUTE" (a publication artefact; the report is published). A "2025 Update" of the report exists (energy.gov) and was not opened. Direct and indirect figures must not be added without stating that indirect water is consumed at power plants.
- **Status:** published (December 2024)

### C16-B-36
- **Claim:** In the same report the modelled average site WUE of US data centres stays "just over 0.36 L/kWh through 2023" and rises to 0.45 to 0.48 L/kWh after 2023; the report notes that low site WUE is not necessarily good, because evaporation-based cooling is generally more energy efficient than air-cooled chillers, which use no water but more energy; site WUE counts water at the facility, source WUE adds water for electricity generation.
- **Source:** [1635] Shehabi et al. (2024)
- **URL:** same as C16-B-35
- **Retrieved:** 2026-12-04
- **Quote:** "While air-cooled chillers use no water, they use more energy. There are two WUE metrics: site and source."; "average WUE, which stays just over 0.36 L/kWh through 2023"
- **Grade:** E2
- **Limitation:** Modelled fleet average, not measured per site; WUE denominator in the report's model should be checked against ISO/IEC 30134-9 (IT energy) before comparing with operator-reported WUE. The sentence about the rise after 2023 is partly truncated in the extract ("With increasing WUEs ... along with the increased water consumption of liquid-cooled systems.").
- **Status:** published

### C16-B-37
- **Claim:** Microsoft announced on 9 December 2024 a datacenter design that "consumes zero water for cooling" using chip-level (direct-to-chip) cooling in a closed loop, avoiding "more than 125 million liters of water per year per datacenter"; water is still used for administrative purposes (restrooms, kitchens); the design replaces evaporative systems with mechanical cooling, which "will increase our power usage effectiveness (PUE)" and gives "a nominal increase in our annual energy usage"; pilots at Phoenix, Arizona and Mt. Pleasant, Wisconsin in 2026, sites online in late 2027.
- **Source:** [1634] Solomon (2024), Microsoft Cloud Blog
- **URL:** https://microsoft.com/en-us/microsoft-cloud/blog/2024/12/09/sustainable-by-design-next-generation-datacenters-consume-zero-water-for-cooling
- **Retrieved:** 2026-12-04
- **Quote:** "will avoid the need for more than 125 million liters of water per year per datacenter"; "a nominal increase in our annual energy usage" [fetch summary]
- **Grade:** E4 (operator-reported design claim; E4 as the brief asks)
- **Limitation:** A design, not a measured outcome, and a pilot as of the post; "zero water" is for cooling only and excludes off-site water embedded in electricity; the 125 million litres is an avoided volume against an evaporative baseline of unstated size. Installation status as of December 2026 not checked.
- **Status:** announced (pilot 2026, online late 2027, per the post)

### C16-B-38
- **Claim:** Uptime's 2026 Global Data Center Survey finds that 53 % of operators collect water-usage data for sustainability purposes (47 % in 2025; n=593 in 2026), and that colocation providers record water usage at 71 %; Uptime attributes the rise to "growing public pressure and new legislation". The 2026 industry average PUE is 1.52 (n=644).
- **Source:** [1637] Uptime Institute (2026), Global Data Center Survey 2026
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "The increase in water consumption data collection is likely due to growing public pressure and new legislation"; "The 2026 industry average PUE is 1.52"
- **Grade:** E2 (industry survey with stated n)
- **Limitation:** Self-selected respondents; this survey reports whether water is tracked, not WUE values. No fleet-average WUE figure was found in this survey or in the other Uptime documents opened (see Unverified).
- **Status:** published (July 2026)

## G. Counter-position: air cooling remains adequate

### C16-B-39
- **Claim:** For the strongest case for air: Uptime's 2026 survey finds the average of operators' most common rack densities has only just passed 11 kW (7.8 kW without a few new high-density sites; 9 kW in 2025), that 4 to 5 kW remains the most common design density, and that most facilities still have no racks at 30 kW or more (76 % under 30 kW at the highest density deployed; 24 % have some racks at or above 30 kW, up from 19 % in 2025).
- **Source:** [1637] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "For the first time, the average of modal (most typical) rack densities surpassed 11 kW in our sample"; "The majority of facilities still do not have any racks at 30 kW or above in deployment."
- **Grade:** E2
- **Limitation:** Sample of enterprise, colocation and some cloud operators worldwide, not hyperscale AI clusters; counts facilities, not capacity or compute. About one in seven respondents reports 50 kW-plus racks, including some above 100 kW.
- **Status:** published (July 2026)

### C16-B-40
- **Claim:** Within the same survey, AI inference has risen to match AI training as a workload driving the highest-density racks (21 % of respondents each), while at densities under 50 kW enterprise applications such as databases and ERP dominate; Uptime also expects densities to track "Nvidia's product roadmaps" at the high end.
- **Source:** [1637] Uptime Institute (2026)
- **URL:** same as C16-B-39
- **Retrieved:** 2026-12-04
- **Quote:** "AI inference has risen to match AI training for the first time in this survey, with more than a fifth (21%) of respondents now reporting each as a workload driver for more powerful racks."
- **Grade:** E2
- **Limitation:** Counts respondents naming a driver, not workloads or MW; it supports both sides (inference does drive high-density racks).
- **Status:** published

### C16-B-41
- **Claim:** Evidence against air as adequate: TC 9.9 and Vertiv say that, as rack power passes 20 kW and socket power 300 to 400 W, air cooling "simply does not have the thermal transfer properties required" and "becomes untenable from an economic and sustainability perspective"; NVIDIA's DGX H100 guide limits air-cooled racks by cooling capacity; the rack-scale GB200 NVL72 is a liquid-cooled design (C16-B-11, C16-B-12).
- **Source:** [1628] Vertiv (2021); [1621] ASHRAE TC 9.9 (2021)
- **URL:** https://www.vertiv.com/globalassets/documents/white-papers/vertiv-liquid-cooling-wp-en-na-sl-70807-web_332687_0.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "As more high-power racks are deployed, air cooling becomes untenable from an economic and sustainability perspective."
- **Grade:** E3 (Vertiv sells liquid-cooling infrastructure) with E2 support from TC 9.9
- **Limitation:** Vertiv is an interested party; the statement is general. The counter-evidence (C16-B-15) shows air-cooled 40 kW racks of DGX H100 are vendor-supported, so the boundary is rack power and chip class, not "AI" as such. Stated boundary for the book: air adequate to about 40 kW per rack for 8-GPU air-cooled servers of the H100/B200 class (vendor-supported); rack-scale systems of about 120 kW and above are liquid-cooled by design.
- **Status:** n/a

### C16-B-42
- **Claim:** For hybrid practice in air-cooled halls: Microsoft retrofits liquid-to-air heat exchanger units so that cold-plate servers run in "legacy datacenters traditionally unequipped for direct-to-chip liquid cooling", and OCP lists rear doors and sidecars as the way to run the 40 to 45 °C band without chillers.
- **Source:** [1632] Microsoft (2024); [1622] OCP (2023)
- **URL:** https://datacenters.microsoft.com/wp-content/uploads/2025/04/Liquid_Cooling_Infographic_FINAL-3.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "These units enable legacy datacenters—traditionally unequipped for using direct-to-chip liquid cooling—to efficiently handle the demands of new and advanced AI workloads." (from PDF text)
- **Grade:** E4
- **Limitation:** A liquid-to-air unit still rejects heat to the room's air system, so the building must still handle the heat load; this relocates the limit rather than removing it.
- **Status:** shipped

## Unverified

- **ASHRAE A1 to A3 allowable ranges** and the exact W-class table of the Fifth Edition (2021) and any 2024/2025 update: ashrae.org returned 403 to every automated fetch; the reference card was not found. Only the rename (C16-B-01), H1 (C16-B-03), and the A4/recommended range via OCP (C16-B-04) are recorded. Secondary sites (Upsite, a 2016 errata for the Fourth Edition) say A1 allowable 15 to 32 °C; not recorded.
- **Share of heat to liquid of 70 to 80 %:** the only attributable statement is Vertiv 2021 at 70 to 75 % (C16-B-18). A claimed OCP MGX figure of 85 % at 120 kW (from a blog, Anvilfield) and Gigabyte's "over 92 %" were not opened at a primary source (Gigabyte returned 403). An NREL 2014 CPU-only cold plate figure (64 %) was found only in a search summary.
- **Rear-door heat exchanger capacity in kW:** the OCP paper analyses 30 kW racks (C16-B-19); no catalogue capacity in kW was verified. Schneider White Paper 133 and Vertiv CDU blog: 403/404 to automated clients.
- **The Green Grid White Paper 35 (2011), WUE formula:** register-gated; only a search summary. Do not cite the formula to the Green Grid until opened.
- **Uptime WUE survey (average WUE value):** no average WUE figure found in the Uptime 2026 keynote or the 2024 cooling survey; Uptime's intelligence pages returned 403. The 2025 Cooling Systems Survey (n=1,033, DLC "slow and steady") was identified by search but not opened.
- **Microsoft two-phase immersion status after 2021 and Meta/Microsoft halting two-phase work:** only a trade-press assertion (ServeTheHome, 9 June 2023, E5). 3M's exit announcement from PFAS manufacturing: Exhibit 99.1 to a 3M Form 8-K (https://www.sec.gov/Archives/edgar/data/66740/000006674022000085/a1220228kex-991.htm) was opened and says "3M will discontinue manufacturing all fluoropolymers, fluorinated fluids, and PFAS-based additive products" and "by the end of 2025", but the date of the release (20 December 2022 per a search summary) is not printed in the fetched text. This source was not given a bibliography number for lack of range; the caller may add one.
- **JUPITER:** EuroHPC's page (5 September 2025) says only "highly efficient warm-water cooling system" and heat reuse in the Jülich campus network; no inlet temperature, and the Eviden "40 °C water" and "97 %" platform figures were seen only in secondary results. Not recorded. The page is https://eurohpc-ju.europa.eu/jupiter-launching-europes-exascale-era-2025-09-05_en (not in the bibliography).
- **HPE Cray EX cabinet inlet range (W32/W40) from an HPE document:** HPE QuickSpecs returned 503; only the LRZ test (C16-B-31) is recorded.
- **Meta Catalina / ORv3 HPR 140 kW:** opened (Meta Engineering, 15 October 2024: "ORv3, a high-power rack (HPR) capable of supporting up to 140kW"; "The full solution is liquid cooled"), but this is rack power (assignment A) and was not given a bibliography number: https://engineering.fb.com/2024/10/15/data-infrastructure/metas-open-ai-hardware-vision/. A Hot Chips 2025 Meta deck was not opened.
- **NVIDIA 2025 blog (Hamilton, 22 April 2025)**: opened; claims "300x more water efficiency than traditional air-cooled architectures" and 25x cost savings for GB200 NVL72, with no method; not recorded (E4, vendor, no baseline); URL https://blogs.nvidia.com/blog/blackwell-platform-water-efficiency-liquid-cooling-data-centers-ai-factories.
- **Nordic climate advantage and limits:** not researched in this assignment beyond LUMI's 2.6 °C mean temperature remark (slide) and dry coolers at 32 °C.
- **Dedicated GB200 NVL72 facility water specification from NVIDIA** (inlet range, flow per rack, minimum differential pressure): not found in an NVIDIA document; DGX GB200 user guide gives only "approximately 120kW".
- **Single-phase immersion operator deployments at scale:** no operator report found; only the Uptime 2024 survey (26 % of 94 DLC users) and OCP requirements.

## Conflicts

- **GB200 NVL72 flow and temperature:** The Register (Huang at GTC, 2024): inlet 25 °C, 2 L/s (120 L/min), 20 K rise. QCT (2025): maximum inlet 45 °C, maximum return 65 °C, up to 130 L/min per rack. At 120 L/min and a 20 K rise water carries about 165 kW (DERIVED), more than the 120 to 132 kW rack, so the two figures describe different operating points or the keynote number is rounded. The book should present the QCT figure as an integrator specification and the keynote as press-reported, and use its own worked example with stated assumptions.
- **Rack power of GB200 NVL72:** about 120 kW (The Register, NVIDIA DGX user guide "approximately 120kW"), 125 to 135 kW operating and 132 kW power-shelf rating (Supermicro datasheet, opened but not given a source number: https://www.supermicro.com/datasheet/datasheet_SuperCluster_GB200_NVL72.pdf). Boundary: provisioned power against heat load.
- **Share of heat captured by liquid:** 70 to 75 % (Vertiv, 2021), about 87 % (QCT, 2025, DERIVED from 115/132 kW), up to 98 % (Supermicro DLC-2, vendor claim). These are different designs and years, not contradictory; a single "70 to 80 %" figure must be dated and attached to a design.
- **WUE magnitudes:** LBNL models a US fleet average site WUE of about 0.36 L/kWh (2023) and a source water intensity of 4.52 L/kWh; a figure of 1.9 L/kWh seen in a search summary (EESI) was not opened and is not used.
- **Class naming:** Older W1 to W5 names and the new W17 to W+ names appear in the literature; the Fifth Edition uses the new ones (C16-B-01).
