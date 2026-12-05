# Claims ledger R16C: Chapter 16, power distribution, electrical bill of materials (sources 1646 to 1665). Retrieved 2026-12-04.

Method note. Quotes marked [PDF] were copied from text I extracted from the document itself with pdftotext. Quotes marked [fetch] come from the WebFetch extraction of the page (a summarising model returned them as quotations); the writer should re-check them against the page before printing a quotation. Where only a figure is given and no quote, the figure was read from the page.

## 1. In-rack and facility power distribution

### C16-C-01
- **Claim:** Google reported in 2016 that it began developing 48 V rack power distribution in 2010 and found it "at least 30% more energy efficient" than the 12 V alternative for higher-performance systems (Google's own finding; no boundary or method published in the post).
- **Source:** [1651] Zipfel (2016), Google joins Open Compute Project
- **URL:** https://cloud.google.com/blog/products/compute/google-joins-open-compute-project-to-drive-standards-in-it-infrastructure
- **Retrieved:** 2026-12-04
- **Quote:** "We kicked-off the development of 48V rack power distribution in 2010, as we found it was at least 30% more energy efficient and more cost effective in supporting these higher-performance systems." [fetch]
- **Grade:** E4
- **Limitation:** Operator-reported, boundary and baseline (12 V rack design) not specified; 2016 post, not an independent measurement. Press repeats it with different mechanisms; use only Google's wording.
- **Status:** shipped (48 V is the ORv3 busbar voltage)

### C16-C-02
- **Claim:** Google's 2025 post describes the move "from 48 VDC to the new +/-400 VDC", which it says lets IT racks scale from 100 kW up to 1 MW, and says 48 VDC was adopted "almost 10 years ago" to cut losses against typical 12 VDC solutions.
- **Source:** [1650] Iyengar and Huffman (2025), Google Cloud Blog, 29 April 2025
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "we are excited to introduce +/-400 VDC power delivery that can support up to 1 MW per rack." [fetch]
- **Grade:** E4
- **Limitation:** Proposal and design direction by an operator; the post gives no deployment date.
- **Status:** announced

### C16-C-03
- **Claim:** Google states that ML will need more than 500 kW per IT rack before 2030 (Google's projection, rack boundary).
- **Source:** [1650]
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "The first is simply that ML will require more than 500 kW per IT rack before 2030." [fetch]
- **Grade:** E4
- **Limitation:** An operator's forecast; label as expected, Google named.
- **Status:** expected

### C16-C-04
- **Claim:** Google states the sidecar +/-400 VDC solution improves end-to-end efficiency by about 3 percent while freeing the whole IT rack for xPUs; the baseline and the loss boundary are not given.
- **Source:** [1650]
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "This solution improves the end-to-end efficiency by ~ 3% while enabling the entire IT rack to be used for xPUs." [fetch]
- **Grade:** E4
- **Limitation:** Vendor/operator-reported, no method or baseline stated. Compare with NVIDIA's "up to 5%" (C16-C-09): the baselines differ.
- **Status:** announced

### C16-C-05
- **Claim:** Microsoft (11 October 2024) describes Mt Diablo as splitting the rack into a server rack and a power rack with all power conversion in the separate rack; typical cloud racks are below 20 kW, AI racks are in the hundreds of kW and heading towards a megawatt; first racks use the existing 48 Vdc ecosystem and "the real enhancements come with the 400Vdc power distribution"; up to 35 percent more accelerators per server rack is claimed.
- **Source:** [1652] Microsoft (2024)
- **URL:** https://techcommunity.microsoft.com/t5/azure-infrastructure-blog/mt-diablo-disaggregated-power-fueling-the-next-wave-of-ai/ba-p/4268799
- **Retrieved:** 2026-12-04
- **Quote:** "Our solution is to separate the single rack into an server rack and a power rack." [fetch]
- **Grade:** E4
- **Limitation:** Operator blog; the 35 percent is a vendor-reported space figure, not an efficiency figure.
- **Status:** announced in 2024; specification now published (C16-C-06)

### C16-C-06
- **Claim:** The OCP Mt. Diablo Disaggregated Power Rack Specification 1.0.0 (Base Specification) is effective 8 October 2026, authored by Microsoft, Meta and Google; it defines a sidecar power rack with 3-phase AC input and nominal +/-400 VDC output, with an option of "differential 800Vdc"; the stated scope is rack power from 800 kW to 1 MW+ with paralleling, and the output busbar is designed for up to 1.1 MW average load.
- **Source:** [1649] Microsoft, Meta, Google (2026), Mt. Diablo specification v1.0.0
- **URL:** https://www.opencompute.org/wp-content/uploads/2026/10/OCP-Specification-Mt.-Diablo-Disaggregated-Power-Rack-Specification-v1.0.0.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "The disaggregated power rack can be scalable and updated to meet various power requirements from 800kW to 1MW+ (with the option to parallelize power racks together)" [PDF]
- **Grade:** E2 (consortium specification; a published standard-like document, not a standard from a formal body)
- **Limitation:** An OCP contribution specification, not an IEC/ISO standard; the design is a base specification and its own text says the goal "is to standardize items such as, high voltage connectors and mating interfaces" (so interfaces were not yet fixed). It also says "This will ultimately reduce the overall infrastructure costs" as an expectation.
- **Status:** specification published; products by suppliers: see C16-C-14

### C16-C-07
- **Claim:** The Mt. Diablo specification sets minimum end-to-end conversion efficiency for the power rack (AC input at the AC PDU to DC output at the DC PDU, including cooling, distribution, control and backup-energy losses): at 480 VAC above 95 percent at 20 percent load, above 98 percent at 50 percent load, above 97 percent at 100 percent load; at 415 VAC and 400 VAC above 95, 97 and 96.5 percent respectively.
- **Source:** [1649]
- **URL:** https://www.opencompute.org/wp-content/uploads/2026/10/OCP-Specification-Mt.-Diablo-Disaggregated-Power-Rack-Specification-v1.0.0.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "End to end output power conversion refers to full conversion chain from AC input to DC output, including cooling, distribution, control and energy/backup power losses." [PDF]
- **Grade:** E2 (requirement in a specification), not a measurement
- **Limitation:** These are minimum design requirements for the sidecar rack only (not the facility chain upstream, not the DC/DC stage in the IT rack). The statement in section 4.2 that higher voltage "reduces I2R losses" is a design rationale, not a measured saving.
- **Status:** specification published

### C16-C-08
- **Claim:** Mt. Diablo's revision history shows that the specification dropped "Diablo 400" for "Mt. Diablo" and changed "800Vdc" to "differential 800Vdc" everywhere in v1.0.0 (October 2026), and its grounding section covers both +/-400 VDC (3-wire plus PE) and 800 VDC (2-wire plus PE).
- **Source:** [1649]
- **URL:** https://www.opencompute.org/wp-content/uploads/2026/10/OCP-Specification-Mt.-Diablo-Disaggregated-Power-Rack-Specification-v1.0.0.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Updated 800Vdc to \"differential 800Vdc\" everywhere." [PDF]
- **Grade:** E2
- **Limitation:** Shows that the specification accommodates both bipolar and differential 800 V output; it does not by itself show that hyperscalers and NVIDIA have converged (see Conflicts).
- **Status:** specification published

### C16-C-09
- **Claim:** NVIDIA's technical blog (20 May 2025) states that an 800 VDC architecture "improves end-to-end efficiency by up to 5% compared to current 54 V systems", converts 13.8 kV AC to 800 VDC at the data-centre perimeter, cuts copper by 45 percent for row-level 800 V busways versus 415 VAC, and targets 1 MW IT racks "starting in 2027".
- **Source:** [1646] Blake et al. (2025), NVIDIA Technical Blog
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Improves end-to-end efficiency by up to 5% compared to current 54 V systems, ensuring better energy utilization." [fetch]
- **Grade:** E4
- **Limitation:** "Up to", no conditions, no method, no stated boundary (which losses are in); the baseline is the 54 V in-rack design, not Google's 48 V sidecar. Vendor-reported.
- **Status:** announced

### C16-C-10
- **Claim:** NVIDIA's 2025 blog states that full-scale production of 800 VDC data centres will coincide with NVIDIA Kyber rack-scale systems in 2027, and says that at GTC 2025 NVIDIA showed an 800 V sidecar to power 576 Rubin Ultra GPUs in one Kyber rack.
- **Source:** [1646]
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Full-scale production of 800 VDC data centers will coincide with NVIDIA Kyber rack-scale systems in 2027." [fetch]
- **Grade:** E4
- **Limitation:** A roadmap statement of 20 May 2025; as of 2026-12-04 no document I opened shows Kyber or a native 800 VDC data centre shipping (see C16-C-14 and Unverified).
- **Status:** expected (NVIDIA)

### C16-C-11
- **Claim:** The NVIDIA 800 VDC blog names the partners: silicon providers (Analog Devices, Infineon, Innoscience, MPS, Navitas, onsemi, Renesas, ROHM, STMicroelectronics, Texas Instruments), power system components (Delta, Flex Power, Lead Wealth, LiteOn, Megmeet) and data-centre power systems (Eaton, Schneider Electric, Vertiv).
- **Source:** [1646]
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Analog Devices, Infineon, Innoscience, MPS, Navitas, OnSemi, Renesas, ROHM, STMicroelectronics, Texas Instruments." [fetch]
- **Grade:** E4
- **Limitation:** A vendor's list of participants; it says nothing about which partner has a product shipping. (The page is dated May 2025; a later NVIDIA-authored OCP post of August 2026 refers to more than 80 companies, see C16-C-13.)
- **Status:** announced

### C16-C-12
- **Claim:** The NVIDIA white paper "800 VDC Architecture for Next-Generation AI Infrastructure" (Huntington and Tu; PDF created 9 October 2025) gives: a single-ended 800 VDC rack input, 800 V to 12 V in one 64:1 LLC stage that it says adds about 1 percent efficiency and 26 percent area reduction against a multistage approach; cable power-density figures (415 VAC 0.6 kW/mm2; 800 VDC 1.7 kW/mm2, "+157 %" through the same conductor area); an 17.5 MW power block built from five 3.5 MW MV rectifiers ("5-to-make-4"), feeding four 1.1 MW racks; MV rectifier/SST units up to 7.5 MVA at 98.5 percent or better efficiency; rack rectifiers at about 99 percent.
- **Source:** [1647] Huntington and Tu (2025)
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/12077q676nxqj8nu1bv852hobc7wmn1s.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "going from 415 VAC to 800 VDC allows for 157% more power to be transmitted through the same cross-sectional area of copper." [PDF]
- **Grade:** E3 (vendor specification and reference design); the 1 percent, 98.5 percent and 99 percent figures are E4 (no method)
- **Limitation:** A reference design, "not rigid specifications"; the paper itself says the side power rack "is not the optimal solution end-to-end due to the extra stages of conversion". The 157 percent is a conductor-ampacity comparison at 48 A, not a facility efficiency figure.
- **Status:** announced

### C16-C-13
- **Claim:** NVIDIA's white paper explains why it chose single-ended 800 VDC over +/-400 VDC: bipolar needs "specialized three-pole breakers and protection devices that are not widely available", whereas single-ended 800 VDC fits two-pole breakers; the rack's DC/DC stage is designed to accept either source (fuses on both inputs). The paper also lists 750 VDC (ODCA / VDE-SPEC 90037), +/-400 VDC and 1500 VDC as options under evaluation and calls 1500 VDC a "potential long-term target".
- **Source:** [1647]
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/12077q676nxqj8nu1bv852hobc7wmn1s.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "they require specialized three-pole breakers and protection devices that are not widely available in the industry." [PDF]
- **Grade:** E3
- **Limitation:** Vendor argument in a vendor paper; it is the counter-position to Google's and Microsoft's bipolar choice and a competing party's view of it.
- **Status:** announced

### C16-C-14
- **Claim:** An NVIDIA-authored post on the OCP site (11 August 2026) says Google, Microsoft and NVIDIA work through OCP to make 800 VDC an open power architecture, that the first LVDC white paper was published through OCP and a Solid-State Transformer Specification v0.3 was shared in August 2026, and that "a Mt Diablo 2.0 is planned to support native 800V"; the published Mt Diablo +/-400 V sidecar "supports current solutions" and a side rack converts 480 VAC locally to +/-400 VDC or 0 to 800 VDC.
- **Source:** [1648] Adrian and Tu (2026), Open Compute Project
- **URL:** https://www.opencompute.org/news/powering-the-next-era-of-ai-how-google-microsoft-and-nvidia-are-standardizing-and-accelerating-the-industry-transition-to-lvdc/
- **Retrieved:** 2026-12-04
- **Quote:** "The goal is not a single prescriptive design." [fetch]
- **Grade:** E4 (vendor-authored, hosted by OCP)
- **Limitation:** Written by two NVIDIA employees; "standardizing" describes a process, not a ratified standard. I did not open the LVDC white paper (a "March 2026" date reported by secondary sites is unverified; see Unverified).
- **Status:** announced; SST v0.3 specification shared (draft)

### C16-C-15
- **Claim:** NVIDIA's OCP Global Summit post (12 October 2026) states that the MGX 1.2 specification "supports rack deployments up to 250kW", that Visionbay "unveiled plans for K-1" around an 800 VDC architecture "built with future NVIDIA Vera Rubin deployments in mind", and that the Vera Rubin design "phases in 800 VDC distribution where it delivers the greatest benefit"; the post names Google, Meta, Microsoft and NVIDIA as publishers of an OCP Grid Resilience Specification. The post does not mention Kyber, does not give an 800 VDC ship date and confirms no hardware as shipping.
- **Source:** [1665] NVIDIA (2026), OCP Global Summit blog
- **URL:** https://blogs.nvidia.com/blog/ocp-global-summit-vera-rubin-scale-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "supports rack deployments up to 250kW" [fetch]
- **Grade:** E4
- **Limitation:** The status "announced" is my reading of the absence of a ship date on this page. A sentence from a web search (not an opened page) says an MGX-compatible 800 VDC power rack was due in the second half of 2026; I could not tie it to an NVIDIA page I opened (see Unverified).
- **Status:** announced (as of 2026-12-04, no opened primary source documents shipping 800 VDC racks)

### C16-C-16
- **Claim:** ORv3 uses a 48 V busbar: the OCP Open Rack V3 Base Specification (Revision 1.0, 24 August 2022) has a section "48V Busbar Geometry" and the ORv3 power-shelf specification (Rev 1.0, authored by Meta, document dated 29 April 2025) is the shelf standard; shelf ratings are vendor-stated (33 kW HPR shelf by Delta: six 5.5 kW supplies).
- **Source:** OCP Open Rack V3 Base Specification (file opened; table of contents only visible in the 8-page extract) and Delta product page via search
- **URL:** https://opencompute.org/documents/open-rack-base-specification-version-3-pdf
- **Retrieved:** 2026-12-04
- **Quote:** "6.3.1 48V Busbar Geometry" [PDF table of contents]
- **Grade:** E2 for the existence of the 48 V busbar clause; E3 for shelf ratings
- **Limitation:** The files I downloaded were short extracts (8 pages) without the normative power numbers; the 15 kW/18 kW/33 kW shelf ratings come from search summaries of vendor datasheets and were not opened. Not entered as a verified rating. No bibliography entry given for this claim.
- **Status:** shipped (ORv3 48 V power shelves are in production at several suppliers per vendor pages; not opened)

## 2. UPS, batteries, load swings and grid behaviour

### C16-C-17
- **Claim:** A paper by Microsoft, OpenAI and NVIDIA staff (arXiv, 20-21 August 2025) reports that synchronous training jobs swing between compute-heavy and communication-heavy phases, that power can fall close to idle in the communication phase, that swings "can amount to tens or hundreds of megawatts", and that production traces show FFT energy concentrated between 0.2 and 3 Hz, close to resonant modes of turbine-generator shafts and long transmission lines.
- **Source:** [1654] Choukse et al. (2025), Power Stabilization for AI Training Datacenters
- **URL:** https://arxiv.org/abs/2508.14318
- **Retrieved:** 2026-12-04
- **Quote:** "AI workload power traces like those in Figure 1 show FFT energy concentrated between 0.2-3 Hz" [PDF]
- **Grade:** E2 (preprint, not yet peer reviewed as far as I could see; treat as E2 with that caveat) with production data from the authors' fleets
- **Limitation:** Preprint; the workload is large synchronous training, not inference; "can damage" is a risk statement, not a documented incident.
- **Status:** observable (production data); grid damage = expected risk

### C16-C-18
- **Claim:** The same paper evaluates three mitigations: software-only (secondary workloads), GPU firmware power smoothing (a power floor; on GB200 the maximum floor is 90 percent of TDP and the minimum EDP 1.1x TDP, so at least 20 percent of TDP remains as dynamic range; simulated at a 90 percent floor the energy overhead was 10.5 percent), and energy storage (best case, no energy wasted, rack-level DC storage proposed); a built-in lifetime counter limits the GB200 feature.
- **Source:** [1654]
- **URL:** https://arxiv.org/abs/2508.14318
- **Retrieved:** 2026-12-04
- **Quote:** "we note a total energy overhead of 10.5% due to the power smoothing feature." [PDF]
- **Grade:** E2 (simulation on Microsoft's StratoSim for the 10.5 percent; hardware test for the GB200 micro-benchmark)
- **Limitation:** The 10.5 percent is a simulated overhead for one waveform at a 90 percent floor; the paper notes real use in coming years "will provide a more accurate picture" of durability.
- **Status:** shipped (GB200 power smoothing); energy storage = observable in GB300 (C16-C-19)

### C16-C-19
- **Claim:** NVIDIA reports that the GB300 NVL72 power shelf with energy storage reduces the peak power demand seen by the grid by 30 percent when training a Megatron LLM (measured on an instrumented rack against a GB200 shelf without storage), using 65 joules per GPU of electrolytic-capacitor storage, a ramp-up power cap and a ramp-down "burner"; features are "available with GB300 NVL72" and "coming to GB200 NVL72".
- **Source:** [1653] Dimitrov et al. (2025), NVIDIA Technical Blog, 28 July 2025
- **URL:** https://developer.nvidia.com/blog/how-new-gb300-nvl72-features-provide-steady-power-for-ai/
- **Retrieved:** 2026-12-04
- **Quote:** "the peak power demand seen by the grid is reduced by 30% when training the Megatron LLM" [fetch]
- **Grade:** E4
- **Limitation:** Vendor measurement, one workload, "up to 30%" in the headline; the storage smooths the shape seen by the grid, it does not return energy to the utility. The boundary is the rack power-shelf input. Burner energy is a loss (compare C16-C-18).
- **Status:** shipped (GB300 NVL72, per NVIDIA); GB200 retrofit expected

### C16-C-20
- **Claim:** NVIDIA's 800 VDC white paper says an unmitigated LLM workload swings from idle at about 30 percent of rack power to 100 percent; idle periods and overshoots are up to 100 ms, checkpointing takes 1 to 5 seconds and ramps take minutes; capacitors suit anything below 100 ms and batteries beyond about 10 seconds; fast dynamics "as fast as 400 microseconds"; a square wave at 50 percent duty and 50 percent over average raises RMS losses by 25 percent; it recommends storage at both the interconnect (BESS) and the racks.
- **Source:** [1647]
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/12077q676nxqj8nu1bv852hobc7wmn1s.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Unmitigated, this leads to rapid swings from idle at approximately 30% of rack power to 100% power utilization." [PDF]
- **Grade:** E3 (vendor white paper)
- **Limitation:** Vendor-stated "typical" LLM behaviour, rack boundary; the 30 percent idle figure is not tied to a named run.
- **Status:** observable (vendor-reported)

### C16-C-21
- **Claim:** NERC's incident review: at about 7:00 p.m. Eastern on 10 July 2024 a 230 kV line fault (six faults in 82 seconds, each 42 to 66 ms) led to customer-side loss of about 1,500 MW of "exclusively data center-type load" in an area with a high concentration of data centres; no load was disconnected by utility equipment; frequency and voltage rose but not to levels posing a reliability risk, and operators had to reduce voltage.
- **Source:** [1655] NERC (2025), Incident Review
- **URL:** https://nerc.com/pa/rrm/ea/Documents/Incident_Review_Large_Load_Loss.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "A 230 kV transmission line fault led to customer-initiated simultaneous loss of approximately 1,500 MW of voltage-sensitive load that was not anticipated by the BES operators." [PDF]
- **Grade:** E2 (regulator-affiliated incident review)
- **Limitation:** One event in one area of the Eastern Interconnection (Virginia in other NERC and PJM material; the review text I read does not name the state). The PDF creation date is 8 January 2025.
- **Status:** observable

### C16-C-22
- **Claim:** The NERC review explains the mechanism: data-centre UPS systems take over during a voltage disturbance (centralised UPS typically 2 to 5 MW per load centre; rack-level UPS typically 3 to 4 kW) and battery banks are sized for the short time to start backup generators; the load then transferred away from the grid.
- **Source:** [1655]
- **URL:** https://nerc.com/pa/rrm/ea/Documents/Incident_Review_Large_Load_Loss.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "These battery banks are not designed to supply the load for long periods of time but rather to power the load for the short time periods of disturbances" [PDF]
- **Grade:** E2
- **Limitation:** A description of typical designs, not of the specific sites in the event.
- **Status:** observable

### C16-C-23
- **Claim:** Texas RE's August 2026 newsletter reports that on 22 July 2026, after a 230 kV fault in Northern Virginia, numerous data centres switched to backup power and "roughly 3,000 MW of load" was lost, causing a rapid frequency spike that existing controls restored more slowly than usual; ERCOT NOGRR282 defines voltage and frequency ride-through for large computational loads.
- **Source:** [1657] Texas RE (2026)
- **URL:** https://texasre.org/pages/newsletters/august2026/largeloadrisk
- **Retrieved:** 2026-12-04
- **Quote:** "The sudden reduction of roughly 3,000 MW of load led to a rapid frequency spike." [fetch]
- **Grade:** E2 (regional entity of NERC), secondary to NERC's own data
- **Limitation:** I did not open a NERC or PJM primary note for the July 2026 event; a search summary gave 3,800 MW from a NERC presentation, which conflicts (see Conflicts).
- **Status:** observable

### C16-C-24
- **Claim:** NERC issued a Level 3 Essential Action alert on large computational loads in May 2026 with seven essential actions for transmission-side entities (modelling data, stability studies, qualified-change definitions, commissioning, corrective action and ride-through, dynamic fault recording, communication with large loads); responses were due 3 August 2026; entities face no penalties for not implementing the actions and the alert does not impose obligations on the load customers directly.
- **Source:** [1656] Morgan Lewis (2026), secondary summary of the alert
- **URL:** https://www.morganlewis.com/ru/blogs/powerandpipes/2026/05/nerc-alert-moves-data-centers-from-emerging-risks-to-planning-obligations
- **Retrieved:** 2026-12-04
- **Quote:** "Registered entities are not subject to penalties for failing to implement the Essential Actions." [fetch]
- **Grade:** E5 for the source (law-firm summary); the underlying alert would be E2
- **Limitation:** I could not open the NERC alert text (the NERC newsroom page returned only a headline: "NERC Issues Level 3 Alert, Reliability Guideline Focused on Large Load Challenges"). Alert date is reported as 4 May 2026 in search material and the article is dated 12 May 2026; acknowledgment date 11 May. Check before citing.
- **Status:** in force as an alert (non-binding)

### C16-C-25
- **Claim:** ENTSO-E (22 December 2025) recommends that TSOs update national technical connection requirements "based on the latest technical discussions" and adopt "a minimum set of common connection requirements for data centres", citing roundtables of the European Commission, ACER and the Grid Connection European Stakeholder Committee, and calls timely adoption of the amended Connection Network Codes (CNC 2.0) "essential".
- **Source:** [1658] ENTSO-E (2025)
- **URL:** https://www.entsoe.eu/2025/12/22/entso-e-position-on-the-need-for-national-connection-requirements-to-ensure-eu-power-system-stability/
- **Retrieved:** 2026-12-04
- **Quote:** "insufficient or outdated technical rules for connecting assets to the grid can pose a risk to EU's power system stability." [fetch]
- **Grade:** E2 (TSO association position)
- **Limitation:** A position, not a rule; the page has no ride-through figures and no incident data. A specific ENTSO-E data-centre report (TSO perspective, 2026) exists per its events page but I did not open its content; ride-through numbers quoted in an Uptime summary (+/-4 Hz/s over 0.25 s) are unverified.
- **Status:** proposed (CNC 2.0 and national requirements pending)

## 3. Lead times and the electrical bill of materials

### C16-C-26
- **Claim:** Wood Mackenzie's US data for Q2 2025 (article of 15 October 2025): power-transformer lead times averaged 128 weeks (down 10 weeks quarter on quarter), generator step-up transformers 143 weeks, switchgear 44 weeks; electrical-steel prices rose by more than 20 percent in recent months; GSU shortage "over 700 in 2025".
- **Source:** [1659] Wood Mackenzie (2025)
- **URL:** https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/
- **Retrieved:** 2026-12-04
- **Quote:** "Power transformer lead times also eased in Q2, falling by 10 weeks to an average of 128 weeks" [fetch]
- **Grade:** E5 (analyst survey)
- **Limitation:** US market, Q2 2025, order-to-delivery averages by an analyst; not Europe. The article gives no deficit percentage (search summaries quoting 30 percent and 10 percent could not be confirmed here).
- **Status:** observable (as of Q2 2025)

### C16-C-27
- **Claim:** The JRC (European Commission) 2025 grid status report states lead times of "2-3 years for cables and transformers" in Europe due to limited manufacturing capacity, that leading cable manufacturers in advanced economies have committed capacity through 2029, that new cable plants take three to four years, and that TSOs report the lead time for HVDC construction has almost doubled.
- **Source:** [1660] JRC (2025), Electricity Grids in the EU
- **URL:** https://publications.jrc.ec.europa.eu/repository/bitstream/JRC144103/JRC144103_01.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "the long lead times (2-3 years for cables and transformers) due to limited manufacturing capacity." [PDF]
- **Grade:** E2 (official EU science report)
- **Limitation:** Grid-scale (transmission) transformers and cables, not data-centre medium-voltage units; the report's Figure 8 on large power transformer lead times is sourced to IEA (2025) and was an image I could not read. The report states it does not necessarily reflect the Commission's position.
- **Status:** observable (2025)

### C16-C-28
- **Claim:** Linesight (Q2 2026 survey, Americas): large generator lead times rose from about 60 to 70 weeks in 2024 to "around 100 to 105 weeks through 2025 and 110 weeks in 2026"; LV and MV switchgear (and, grouped with them, UPS, STS and PDUs) are "trending towards the low-30-week to 40-week range by 2026"; mechanical equipment overall about 26 to 46 weeks.
- **Source:** [1661] Linesight (2026), Americas
- **URL:** https://insights.linesight.com/cmi-2026-june/industry-trends-and-supply-chain-dynamics-2026-americas/supply-chain
- **Retrieved:** 2026-12-04
- **Quote:** "around 100 to 105 weeks through 2025 and 110 weeks in 2026" [fetch]
- **Grade:** E5 (consultancy survey)
- **Limitation:** Americas; no transformer or UPS-specific figure on the page; the page has no printed date (survey reference Q2 2026).
- **Status:** observable (2026)

### C16-C-29
- **Claim:** Linesight (Europe edition) names generators and transformers as "the primary bottleneck in project planning and delivery schedules", says generators exceed 100 weeks in the Americas and Europe, and gives air-cooled chiller lead times of about 42 weeks through 2025 easing to 36 to 40 weeks in 2026; "lead times remain structurally elevated".
- **Source:** [1662] Linesight (2026), Europe
- **URL:** https://insights.linesight.com/cmi-2026-june/industry-trends-and-supply-chain-dynamics-2026-europe/supply-chain
- **Retrieved:** 2026-12-04
- **Quote:** "air cooled chillers held at circa 42 weeks through 2025 before easing to between 36 to 40 weeks in 2026" [fetch]
- **Grade:** E5
- **Limitation:** No transformer, switchgear or UPS week figures on the page for Europe (charts not in the text). Europe-wide, no country detail.
- **Status:** observable (2026)

### C16-C-30
- **Claim:** Counter-signal: Linesight's Americas text says standardised switchgear, UPS, STS and PDUs show "signs of stabilization and modest improvement" while generators lengthen, so the binding electrical items differ by class (generators and large transformers long; switchgear, UPS and chillers 30 to 46 weeks). This is the evidence for stating the electrical bill of materials as a lead-time risk by item, not as a single number.
- **Source:** [1661], [1662], [1659]
- **URL:** as C16-C-26 to C16-C-29
- **Retrieved:** 2026-12-04
- **Quote:** see C16-C-28
- **Grade:** E5
- **Limitation:** Inference of mine from three analyst/consultancy sources; different regions and dates (US Q2 2025; Americas and Europe 2026).
- **Status:** observable

## 4. Backup generation in Europe

### C16-C-31
- **Claim:** Directive (EU) 2015/2193 (medium combustion plants) applies to combustion plants with a rated thermal input of at least 1 MW and below 50 MW "irrespective of the type of fuel" (Article 2(1)); new plants must meet the Annex II emission limit values (Article 6(7)); Member States may exempt new plants that run no more than 500 operating hours per year as a three-year rolling average (Article 6(8)) and existing plants at 500 hours as a five-year rolling average (Article 6(3)); the 1,000-hour extension applies only to island backup and cold-weather heat plants; two or more new plants sharing a stack are aggregated (Article 4).
- **Source:** [1664] Directive (EU) 2015/2193, read with `bookengine run fetch_eu_law get 32015L2193 --article 2|4|6`
- **URL:** https://eur-lex.europa.eu/eli/dir/2015/2193/oj (text read from Cellar)
- **Retrieved:** 2026-12-04
- **Quote:** "Member States may exempt new medium combustion plants which do not operate more than 500 operating hours per year, as a rolling average over a period of three years, from compliance with the emission limit values set out in Part 2 of Annex II." (Article 6(8))
- **Grade:** E2
- **Limitation:** The directive does not name data centres; applying it to a diesel generator park is my reading of the thermal-input and aggregation rules. The text read is the instrument as returned by the Cellar service; I did not check the consolidated amendments or national transpositions (Swedish `fetch_eu_law sfs` not run). The exemption is optional for Member States.
- **Status:** in force

### C16-C-32
- **Claim:** UK (not EU) guidance on the same regime says test hours still count and records must be kept; techUK says data-centre plant typically runs 6 to 12 hours per year. Not a source for Europe.
- **Source:** none opened (search summary only)
- **URL:** n/a
- **Retrieved:** 2026-12-04
- **Quote:** n/a
- **Grade:** n/a
- **Limitation:** Not opened; moved to Unverified.
- **Status:** n/a

## 5. Electrical share of cost, and inputs for PUE

### C16-C-33
- **Claim:** Epoch AI's stylised model of a 1 GW US hyperscaler AI data centre (GB200 NVL72, 5-year IT life, 14-year facility life) puts servers at about 56 percent of up-front CapEx ($21.2 bn of $37.9 bn), the facility building at about 30 percent ($11.4 bn) and utility substation works at 0.4 percent ($164 m); it gives no separate electrical-equipment share.
- **Source:** [1663] Michael and Cottier (2026), Epoch AI
- **URL:** https://epoch.ai/data-insights/ai-datacenter-cost-breakdown
- **Retrieved:** 2026-12-04
- **Quote:** none verbatim; figures read from the page extract [fetch]
- **Grade:** E5 (modelled estimate; facility cost from Turner and Townsend index, servers from SemiAnalysis estimates)
- **Limitation:** Boundary: whole data centre including IT, US, 1 GW. The electrical share is not isolated; the facility figure contains both electrical and mechanical systems and shell.
- **Status:** estimate

### C16-C-34
- **Claim:** Cushman and Wakefield's 2026 Data Center Development Cost Guide (as reported in a press-release summary) puts power infrastructure at about 21 percent of total greenfield development cost, its largest category, with all-in greenfield cost averaging $17.6 m per MW in the US and Canada for the most modern facilities excluding chips and GPUs, up about 21 percent per MW since Q4 2024.
- **Source:** secondary summary (irei.com) of the Cushman and Wakefield guide; the guide was not opened
- **URL:** https://irei.com/news/cushman-wakefield-releases-2026-data-center-development-cost-guide-citing-21-rise-in-per-mw-construction-costs/ (appeared in search results; not opened)
- **Retrieved:** 2026-12-04
- **Quote:** n/a
- **Grade:** E5
- **Limitation:** Not opened, so not entered in the bibliography and not verified. "Power infrastructure" is C&W's category; whether it includes utility interconnection is unknown.
- **Status:** estimate; Unverified

### C16-C-35
- **Claim:** (Input for Chapter 19.) The NERC review and Mt. Diablo specification agree on the shape of the chain: grid, MV transformers, LV switchboards, UPS, PDU, rack shelf; Mt. Diablo's end-to-end sidecar efficiency floor of above 96.5 to 98 percent (C16-C-07) is the only specified efficiency figure I verified in the chain, and the Uptime 2025 average PUE (1.54, n=681) was not opened and is not recorded.
- **Source:** [1649]
- **URL:** as C16-C-07
- **Retrieved:** 2026-12-04
- **Quote:** see C16-C-07
- **Grade:** E2
- **Limitation:** Sidecar only; PUE is left to Chapter 19.
- **Status:** specification published

## Unverified

- NVIDIA/Google/Microsoft "joint 800 VDC white paper, March 2026" and "LVDC white paper V2": dates reported by secondary sites only (search summaries). Opened instead the OCP post of 11 August 2026 (C16-C-14) which says the first white paper was "published through OCP" without a date, and NVIDIA's 2025 white paper (PDF metadata October 2025). The 800 VDC industry-alignment white paper on a Shopline CDN (cdn-files.myshopline.com) was not opened.
- NVIDIA's MGX-compatible 800 VDC power rack "second half of 2026" and the three-option retrofit roadmap (Option A power rack beside compute racks Q3 2026, Option B row power centre 2027, Option C SST Q1 2028; SST "from 82.0% to 87.4%" end-to-end path efficiency): found only in a Counterpoint Research note of 5 November 2026 (https://counterpointresearch.com/en/insights/800-vdc-standardisation, opened, E5, not in the bibliography) and in search summaries; no NVIDIA page opened states it. Counterpoint also says Delta showed 800 VDC to 50/54 VDC shelves at 98.5 percent peak efficiency. Treat all as E5 and label expected.
- Whether any Kyber rack or native 800 VDC rack had shipped by 2026-12-04: not found. The NVIDIA post of 12 October 2026 (C16-C-15) does not mention Kyber. Vera Rubin NVL72 reportedly takes 415 to 480 V AC into shelves with 800 VDC optional (search summary, not opened).
- Vertiv's 800 VDC portfolio launch: the Q3 2026 results release of 28 October 2026 (opened, https://investors.vertiv.com/news/news-details/2026/) does not mention 800 VDC, backlog or lead times; no launch confirmed. Eaton, Schneider, ABB 800 VDC product dates: not opened (an ABB white paper PDF exists at resources.news.e.abb.com; only its title page read).
- ORv3 power-shelf ratings (15, 18, 33 kW) and efficiency: only vendor datasheet titles seen; OCP spec extracts did not contain the numbers.
- IEA "Energy and AI" (2025 and later) on lead times and transformers: iea.org returned HTTP 403 to the fetch tool; I did not work around it. The "about 4 years for transformers" statement appears in an IFRI paper (also 403) as quoted in a search summary; not usable.
- Eurelectric "Grids for Speed" (2.5 years average, up to 4 years for large transformers) and T&D Europe statements: seen only in search summaries; no primary page opened. JRC (C16-C-27) is the opened European source.
- Hitachi Energy, Eaton, Schneider and Siemens Energy filings on lead times: the Siemens Energy FY2026 press release (11 November 2026, https://www.siemens-energy.com/.../siemens-energy-reports-record-year-and-sets-ambitious-targets-fo.html) was opened: orders EUR 68.1 bn, backlog EUR 164 bn, Grid Technologies orders EUR 24.0 bn; it gives no lead-time or data-centre figure, so it is not recorded as a claim. Hitachi Energy "up to 40 months" is a search-summary quote from S&P Global (paywalled).
- Wood Mackenzie supply deficit percentages (30 percent power, 10 percent distribution, September 2025): not on the opened page.
- UPS, battery and chiller lead times by primary source: only the Linesight figures (E5). No manufacturer filing found.
- ENTSO-E data-centre report (TSO perspective, 2026) and incident accounts, and ride-through figures (+/-4.0 Hz/s over 0.25 s, 2.0 Hz/s over 0.5 s): not opened.
- NERC Level 3 alert text and date, 1,800 MW (February 2025) and 3,800 MW (July 2026) events: not opened in primary form.
- Diesel generator permitting in Sweden, Germany, Ireland and Netherlands: not researched beyond the directive; Industrial Emissions Directive treatment (2024/1785) not verified; `fetch_eu_law sfs` not run.
- Electrical share of facility capex: no primary breakdown. Cushman and Wakefield (21 percent power infrastructure) and a "datacentres.com" split (electrical $3-5 m per MW) are secondary; JLL and Turner and Townsend per-MW figures not opened.
- Uptime Institute PUE (1.54 in 2025, 1.52 in 2026): not opened; left for Chapter 19.
- Google's claim that the 2030 rack exceeds 500 kW and Microsoft's "35 percent more accelerators" are operator claims (recorded as E4).

## Conflicts

- Efficiency of high-voltage DC: Google says about 3 percent end-to-end (C16-C-04), NVIDIA says up to 5 percent against 54 V systems (C16-C-09); baselines and boundaries differ and neither states a method. Do not average them.
- Voltage topology: Google, Microsoft and Meta specify +/-400 VDC (Mt. Diablo), NVIDIA specifies single-ended 800 VDC and argues bipolar needs three-pole breakers that are scarce (C16-C-13); Mt. Diablo v1.0.0 now includes a "differential 800Vdc" option and the NVIDIA-authored OCP post speaks of a planned "Mt Diablo 2.0" for native 800 V (C16-C-14). Whether this is convergence or two designs in one document is not settled by any opened source.
- Date of the NERC incident review: the PDF creation date is 8 January 2025; some search summaries said July 2025. Used the PDF date.
- July 2026 Virginia load loss: Texas RE says roughly 3,000 MW (C16-C-23); a search summary of a NERC presentation said about 3,800 MW. Not resolved.
- Level 3 alert date: 4 May 2026 (search summary) against 12 May 2026 (Morgan Lewis article date). The article says acknowledgment was due 11 May, which agrees with the earlier date.
- Generator lead times: Linesight gives 110 weeks for the Americas in 2026 (C16-C-28); search-summary trackers give 52 to 110 weeks by size, and a brand-comparison article says 8 to 12 months. Use the Linesight figure with its region and label it E5.
- Wood Mackenzie transformer deficit: the opened page gives no percentage; secondary sites give 30 percent and 10 percent, or 6 percent for distribution transformers.
