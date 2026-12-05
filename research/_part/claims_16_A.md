# Claims ledger 16-A: rack power and why density rose (Chapter 16). Retrieved 2026-12-04. Sources 1601 to 1620; unnumbered extras X1 to X19 at the end (proposed for 1621 onwards).

Reading notes: "Quote" is copied from the opened page or PDF (line breaks removed). Where a page was readable only through the WebFetch summariser (not raw text), the row says so. Vendor wattages are configurable ceilings (TDP/TBP), not measured draw. Rack figures differ in boundary: IT rack at the PDU, power-shelf rating (capacity, not load), or "designed rack power".

## A. Conventional racks: what operators actually run

### C16-A-01
- **Claim:** In Uptime Institute's 2025 global survey the average of respondents' modal (most typical) rack densities was almost 9 kW (8.3 kW in 2024); excluding a small number of facilities with typical racks of 30 kW or more it was 7.5 kW (6.8 kW in 2024). Boundary: mean of per-facility modal densities across the sample, survey fielded 2025, not a count of racks.
- **Source:** [1601] Uptime Institute (2025), Global Data Center Survey 2025
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "The average of the modal densities in our total sample reaches almost 9 kW, up slightly from 8.3 kW last year." ... "Average modal density excluding these outliers comes to 7.5 kW in our 2025 survey, up from 6.8 kW in 2024."
- **Grade:** E2 (large annual operator survey, published by an industry body; method summarised in the report, respondent set self-selected)
- **Limitation:** Self-selected respondents; mean of modal values, not rack-weighted; secondary outlets quote 7.5 kW or 7.6 kW inconsistently, the report text gives 7.5 kW.
- **Status:** shipped (published July 2025)

### C16-A-02
- **Claim:** In the 2025 survey more than 80% of operators said their facility had no racks above 30 kW; about one in eight had some racks of 30 to 59 kW; some cabinets above 100 kW exist but are rare.
- **Source:** [1601] Uptime Institute (2025)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "More than 80% of the operators responding to our survey say their facility has no racks above 30 kW" ... "Around one in eight facilities reports having some dense racks in the 30 kW to 59 kW range." ... "including some cabinets exceeding 100 kW, but these are still rare."
- **Grade:** E2
- **Limitation:** Share of facilities, not of racks or of capacity; Uptime itself reads this as AI training compute being concentrated in few sites.
- **Status:** shipped

### C16-A-03
- **Claim:** In the 2026 survey the average of modal rack densities surpassed 11 kW for the first time (9 kW in 2025); without the small number of new high-density facilities with typical racks above 30 kW the average modal density is 7.8 kW (7.5 kW in 2025).
- **Source:** [1602] Uptime Institute (2026), Global Data Center Survey 2026
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "For the first time, the average of modal (most typical) rack densities surpassed 11 kW in our sample" ... "Without these high-density facilities, the average modal density sits at 7.8 kW, up from 7.5 kW in 2025."
- **Grade:** E2
- **Limitation:** The 11 kW is pulled up by a few facilities; the like-for-like series (7.5 to 7.8 kW) is the better trend. Sample changes year to year (the 2026 density question n=679).
- **Status:** shipped (July 2026)

### C16-A-04
- **Claim:** In 2026, 24% of respondents (n=676) have some racks at 30 kW or above, up from 19% in 2025; about one in seven respondents (13% in Figure 4) has racks of 50 kW or more, including some above 100 kW; the majority of facilities still have none at 30 kW or above.
- **Source:** [1602] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "more respondents (24%) now say they have some of these racks, up from 19% in 2025. This increase was seen mostly in the 50-plus kW ultra-high-density range (about one in seven respondents in 2026), including facilities with some racks above 100 kW."
- **Grade:** E2
- **Limitation:** Peak (highest) rack per facility, not the typical rack; Figure 4 values (76% below 30 kW, 11% at 30-49 kW, 13% at 50 kW or more in 2026) are read from the extracted chart text and rounded.
- **Status:** shipped

### C16-A-05
- **Claim:** The most common rack design density in deployment remains 4 to 5 kW, a range Uptime says data centres have centred on for more than a decade; racks of 8 to 15 kW are the modal band in a quarter of facilities.
- **Source:** [1602] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "Data centers have centered on this range for more than a decade, and it remains the most common rack density in deployment." ... "racks between 8 kW and 15 kW represent the modal density band in a quarter of facilities in our sample."
- **Grade:** E2
- **Limitation:** "this range" refers to the 4-5 kW average rack design density. Survey covers all workloads, not AI sites only.
- **Status:** shipped

### C16-A-06
- **Claim:** Above 50 kW per rack, HPC and AI training lead the workloads driving the highest-density racks; AI inference has risen to match AI training as a driver, each cited by 21% of respondents. Enterprise software drives densification below 50 kW.
- **Source:** [1602] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "Notably, AI inference has risen to match AI training for the first time in this survey, with more than a fifth (21%) of respondents now reporting each as a workload driver for more powerful racks."
- **Grade:** E2
- **Limitation:** Multiple-answer question; says what drives the highest-density racks, not how many inference racks are dense.
- **Status:** shipped

### C16-A-07 (source X17, unnumbered)
- **Claim:** The AFCOM State of the Data Center report 2024 gave an average rack density of 12 kW (6.1 kW in the first report eight years earlier); the author, who wrote the report, states that a single DGX H100 at up to 10.2 kW means a traditional rack could take about one such unit.
- **Source:** [X17] Kleyman (2024), Data Center Knowledge
- **URL:** https://www.datacenterknowledge.com/hardware/data-center-rack-density-has-doubled-and-its-still-not-enough
- **Retrieved:** 2026-12-04
- **Quote:** "In the 2024 report, respondents indicated that the average density of the rack had increased to 12 kilowatts."
- **Grade:** E4 (trade-press article by the report's author; AFCOM report itself not opened; members-only)
- **Limitation:** AFCOM membership sample; conflicts with Uptime in level (see Conflicts). Search results also mention 16 kW (2025) and 27 kW (2026) AFCOM figures; I did not open those and do not record them.
- **Status:** shipped (2024)

## B. Chip and board power by generation (vendor ceilings, configurable)

### C16-A-08
- **Claim:** NVIDIA H100 SXM max TDP is "up to 700 W (configurable)"; H100 PCIe 350 to 400 W; H200 SXM up to 700 W, H200 NVL (PCIe) up to 600 W. A100 80GB SXM 400 W, PCIe 300 W. V100 SXM2 300 W, PCIe 250 W. Scope: GPU module/card TDP, not node.
- **Source:** [X1] NVIDIA A100 page, [X2] H100 page, [X3] H200 page, [X4] V100 datasheet
- **URL:** https://www.nvidia.com/en-us/data-center/a100/ ; https://www.nvidia.com/en-us/data-center/h100/ ; https://www.nvidia.com/en-us/data-center/h200/ ; https://images.nvidia.com/content/technologies/volta/pdf/tesla-volta-v100-datasheet-letter-fnl-web.pdf
- **Retrieved:** 2026-12-04
- **Quote:** H100/H200 pages: "Max Thermal Design Power (TDP) Up to 700W (configurable)"; A100 page: "Max Thermal Design Power (TDP) 300W 400W ***" (PCIe and SXM columns); V100: "Max Power Comsumption 250 W 300 W" (PCIe and SXM2 columns).
- **Grade:** E3
- **Limitation:** Vendor ceilings; the A100 page footnote adds that a custom thermal solution SKU can support TDPs up to 500 W. Column assignment read from table order (PCIe left, SXM right).
- **Status:** shipped

### C16-A-09
- **Claim:** Blackwell: the HGX B200 GPU is rated at a configurable maximum TDP of up to 1,000 W; the B200 GPU in GB200 NVL72 and GB200 NVL4 up to 1,200 W. Scope: per GPU, SXM module.
- **Source:** [1607] NVIDIA, NVIDIA Blackwell Datasheet
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/y441155802qub41q118b2852i557jem5.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Max Thermal Design Power (TDP) Configurable up to 1,200 W Configurable up to 1,200 W Configurable up to 1,000 W" (columns GB200 NVL72, GB200 NVL4, HGX B200).
- **Grade:** E3
- **Limitation:** Ceiling, configurable; the GB200 NVL72 per-GPU figure is not the same as the GB200 superchip (2 GPUs plus Grace CPU), whose total I did not verify from a primary page. NVIDIA's HGX B200 carbon-footprint summary (https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf) gives "Configurable up to 1000 W" per GPU, consistent.
- **Status:** shipped

### C16-A-10
- **Claim:** Blackwell Ultra: the GPU in GB300 NVL72 is rated up to 1,400 W, the HGX B300 GPU up to 1,100 W. NVIDIA's Mission Control guide lists a per-GPU maximum of 1.2 kW (GB200) and 1.4 kW (GB300).
- **Source:** [1608] NVIDIA Blackwell Ultra Datasheet; [1609] NVIDIA Mission Control FAQ
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf ; https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.3.0/prs/faq.html
- **Retrieved:** 2026-12-04
- **Quote:** "Max Thermal Design Power (TDP) Configurable up to 1,400 W Configurable up to 1,100 W" (columns GB300 NVL72, HGX B300); FAQ table "Per-GPU max power ... GB300 1.4 kW".
- **Grade:** E3
- **Limitation:** Ceilings. Press reports of 1,400 W for a B300 before launch came from analyst leaks; the datasheet is the basis here.
- **Status:** shipped

### C16-A-11
- **Claim:** Rubin: NVIDIA's Vera Rubin datasheet does not publish a Rubin GPU TDP in its specification table; a footnote to a projected-performance chart assumes "Power at 1,800 Watts/GPU" for Vera Rubin NVL4 (against 700 W per GPU for the GH200 comparator).
- **Source:** [1610] NVIDIA Vera Rubin Datasheet
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/56p68o47y6f1yucpubl0ump1c0aif422.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "GH200 CG4: Network at 200Gbps/GPU, Power at 700 Watts/GPU. Vera Rubin NVL4: Network at 800Gbps/GPU, Power at 1,800 Watts/GPU."
- **Grade:** E3 (assumption in a projected-performance footnote, not a TDP specification)
- **Limitation:** Do not present 1,800 W as the Rubin TDP; it is a stated assumption for one product (NVL4) in a vendor projection ("subject to change"). The rack figures in C16-A-17 are the specified ones.
- **Status:** shipped (platform in production; see C16-A-18)

### C16-A-12
- **Claim:** AMD Instinct MI355X: typical board power 1,400 W (OAM). MI350X 1,000 W; MI325X "1000W Peak"; MI300X maximum TBP 750 W. MI455X (Helios generation): maximum TBP 2,500 W in a liquid-cooled EAM form factor.
- **Source:** [1615] AMD MI355X page; [1616] AMD Helios MI455X brochure; [X6] MI325X page; [X7] MI300X data sheet; [X8] MI350X page
- **URL:** https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html ; https://www.amd.com/content/dam/amd/en/documents/products/accelerators/instinct/amd-instinct-helios-mi455x.pdf ; https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html ; https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/data-sheets/amd-instinct-mi300x-data-sheet.pdf ; https://www.amd.com/en/products/accelerators/instinct/mi350/mi350x.html
- **Retrieved:** 2026-12-04
- **Quote:** MI355X "Typical Board Power (TBP) 1400W (TBP)"; MI455X "a maximum TBP of 2500W in liquid-cooled EAM form factor"; MI325X "Typical Board Power (TBP) 1000W Peak"; MI300X "Maximum TBP 750W"; MI350X "Typical Board Power (TBP) 1000W (TBP)".
- **Grade:** E3
- **Limitation:** AMD uses "typical board power" for some products and "maximum TBP" for others; these are not the same definition as NVIDIA's max TDP. MI355X cooling variants (air or liquid) per OEM not recorded.
- **Status:** MI300X, MI325X, MI350X, MI355X shipped; MI455X announced 23 July 2026 and in production per AMD (see C16-A-19)

### C16-A-13 (source X9, X10, unnumbered)
- **Claim:** Intel Gaudi 3: the OAM module (HL-325L) supports up to 900 W TDP with passive cooling or with liquid cooling; the PCIe card (HL-338) is 600 W, air-cooled.
- **Source:** [X9] Intel (2025), Intel Gaudi 3 AI Accelerator technical paper, V1 Rev. 2; [X10] Intel, Gaudi 3 PCIe product brief
- **URL:** https://www.presidio.com/wp-content/uploads/2025/06/gaudi-3-ai-accelerator-white-paper.pdf (reseller-hosted copy of Intel's paper) ; https://cdrdv2-public.intel.com/817488/Gaudi%203%20PCIe%20Product%20Brief_RB_1_V6.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "supports up to 900W Total Device Power (TDP) with passive cooling and up to 900W TDP with liquid cooling"; PCIe brief "TDP 600W (air cooling)".
- **Grade:** E3
- **Limitation:** The Intel-hosted copy of the paper was not retrievable (access denied); the opened copy is hosted by a reseller. Intel page for the product also blocked.
- **Status:** shipped

## C. Servers and rack-scale systems

### C16-A-14
- **Claim:** Air-cooled eight-GPU HGX servers: DGX H100/H200 system maximum 10.2 kW (6 x 3.3 kW PSUs); DGX B200 14.3 kW maximum; DGX B300 14.5 kW power consumption, 15 kW system maximum. DGX A100 6.5 kW maximum. Scope: one node (8 GPUs, CPUs, memory, NICs), AC input, at the PSU limit.
- **Source:** [1604] DGX H100/H200 User Guide; [1605] DGX B200 User Guide; [1606] DGX B300 User Guide; [X5] DGX A100 User Guide
- **URL:** https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html ; https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html ; https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html ; https://docs.nvidia.com/dgx/dgxa100-user-guide/introduction-to-dgxa100.html
- **Retrieved:** 2026-12-04
- **Quote:** H100: "10.2 kW max."; B200: "14.3 kW max."; B300: "Power consumption 14.5 kW" and "15 kW system max."; A100: "6.5 kW max."
- **Grade:** E3
- **Limitation:** Maximum rated, not measured in service. The H100/H200 page covers both systems under one specification. Rack totals depend on how many nodes the facility can feed and cool; the arithmetic is the writer's, not a source claim. The DGX B300 page notes the busbar variant (54 VDC) needs separate power shelves.
- **Status:** shipped

### C16-A-15
- **Claim:** GB200 NVL72 (DGX): "rack power consumption is approximately 120 kW"; power shelves convert AC to nominal 50-51 V DC and feed a bus bar; eight power shelves of six 5.5 kW PSUs (N+N), 33 kW input per shelf; compute trays liquid-cooled, networking and storage devices air-cooled. Boundary: whole rack, IT only.
- **Source:** [1603] NVIDIA DGX GB Rack Scale Systems User Guide, Hardware
- **URL:** https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html
- **Retrieved:** 2026-12-04
- **Quote:** "The rack power consumption is approximately 120kW. The power shelf uses six air-cooled 5.5kW PSUs in eight power shelves that provide N+N redundancy and the required input power of 33kW per power shelf."
- **Grade:** E3
- **Limitation:** "Approximately"; the 8 x 33 kW shelf input (264 kW) is installed capacity with redundancy, not the load. OEM-built GB200 racks (HPE, Supermicro) quote higher figures in their datasheets (not opened here; secondary report only).
- **Status:** shipped (NVIDIA says it shipped first GB200 NVL72 systems in 2024, see C16-A-20)

### C16-A-16
- **Claim:** GB300 NVL72: NVIDIA's Mission Control guide gives a designed rack power of 135 kW (GB200: 120 kW), 7.5 kW per node (18 nodes), and says infrastructure provisioned for the full theoretical load needs at least 135 kW.
- **Source:** [1609] NVIDIA Mission Control FAQ (v2.3.0)
- **URL:** https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.3.0/prs/faq.html
- **Retrieved:** 2026-12-04
- **Quote:** "If the infrastructure is provisioned for the full theoretical load, the required budget would be at least 120 kW (GB200) or 135 kW (GB300)." Table row "GB300 1.4 kW 135 kW 7.5 kW (135/18)".
- **Grade:** E3
- **Limitation:** A software administration guide's design figure for power capping, not a hardware datasheet; OEM sheets quote up to 142 kW (search-result snippet only, not opened). Product page for GB300 NVL72 gives no kW.
- **Status:** shipped

### C16-A-17
- **Claim:** Vera Rubin NVL72 (72 Rubin GPUs, 36 Vera CPUs, one rack): NVIDIA's datasheet gives rack power of MaxP 227 kW, MaxQ 187 kW and MaxLPS 156 kW, with a 45 degC coolant inlet temperature; 100 MW AI-factory configuration of 40,000 GPUs "with MaxLPS" (the 156 kW profile).
- **Source:** [1610] NVIDIA Vera Rubin Datasheet (2026)
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/56p68o47y6f1yucpubl0ump1c0aif422.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Power MaxP: 227 KW MaxQ: 187 KW MaxLPS*: 156 KW" ; "Inlet Temperature 45°C"
- **Grade:** E3
- **Limitation:** Three operating profiles of the same rack; the datasheet does not define Max-P/Max-Q beyond the Vera Rubin POD blog (Max-P = static peak provisioning, Max-Q = lower dynamic provisioning). The datasheet rack is the "NVL72" (the NVL144 name was dropped, per NVIDIA's own note in the OCP 2025 blog). Whether the figure includes the rack's air-cooled parts and power-conversion losses is not stated.
- **Status:** shipped (see C16-A-18)

### C16-A-18
- **Claim:** Status as of 2026-12-04: Vera Rubin NVL72 is in production shipment. NVIDIA said in March 2026 it was "in full production, on track to ship in the second half of 2026"; the 31 May 2026 newsroom release said "Production shipments of Vera Rubin are set to begin starting this fall"; CoreWeave announced availability of Vera Rubin NVL72 systems on 30 September 2026 with a first customer running production workloads; NVIDIA and Oracle announced general availability on OCI on 27 October 2026.
- **Source:** [1612] NVIDIA Vera Rubin POD blog; [X18] NVIDIA newsroom 31 May 2026; [X19] NVIDIA blog 30 Sept 2026 (CoreWeave); [X20] NVIDIA/Oracle release 27 Oct 2026
- **URL:** https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/ ; https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory ; https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/ ; https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Oracle-Expand-NVIDIA-Vera-Rubin-to-Multi-Gigawatt-Scale-and-Bring-NVIDIA-Vera-CPU-to-Oracle-Cloud-Infrastructure/default.aspx
- **Retrieved:** 2026-12-04
- **Quote:** "Now, NVIDIA Vera Rubin NVL72 is in full production, on track to ship in the second half of 2026." ; "Production shipments of Vera Rubin are set to begin starting this fall." ; "CoreWeave announced availability of NVIDIA Vera Rubin NVL72 systems" ; (Oracle, via summariser) "NVIDIA Vera Rubin NVL72 and NVIDIA Vera CPUs Are Now Generally Available on OCI" dated October 27, 2026.
- **Grade:** E3/E4 (vendor and partner announcements; no independent delivery count)
- **Limitation:** Volumes, lead times and customer counts are not stated. The Oracle line was read through the WebFetch summariser (raw page text was not retrievable by curl). NVIDIA's Q3 FY2027 results release (17 Nov 2026) reportedly states shipments of Vera Rubin NVL72; I could not open it (blocked) and do not record it.
- **Status:** shipped (first customer production workloads announced 30 Sept 2026; general availability on one cloud 27 Oct 2026)

### C16-A-19
- **Claim:** AMD Helios (72 MI455X GPUs, ORW rack, UALink over Ethernet): AMD launched it on 23 July 2026, says Helios racks are "now in production", and says OpenAI expects to bring Helios online from Q4 2026 with deployments accelerating through 2027. AMD publishes no rack power figure in the pages opened; AMD states that "actual power consumption, thermal design" is available to qualified customers under NDA.
- **Source:** [1617] AMD press release 23 July 2026; [1616] AMD Helios MI455X brochure; [X21b] AMD launch blog 23 July 2026 (footnote)
- **URL:** https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era ; https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html
- **Retrieved:** 2026-12-04
- **Quote:** "AMD Helios rackscale solutions, now in production to be deployed by leading AI companies at gigawatt scale." ; "OpenAI expects to bring Helios online beginning in the fourth quarter of 2026, with deployments accelerating throughout 2027." ; "Actual power consumption, thermal design, and system configuration may vary by deployment and are available to qualified customers and partners under a mutual non-disclosure agreement."
- **Grade:** E3/E4
- **Limitation:** Rack kW for Helios is unverified (press figures of roughly 225 to 245 kW seen in search results only). "In production" is not "shipped"; no first-delivery date found on an AMD page.
- **Status:** announced and in production; first deployments expected Q4 2026

### C16-A-20
- **Claim:** NVIDIA states that it shipped the first GB200 NVL72 rack-scale systems in 2024 and GB300 NVL72 in 2025; the first mass-production MGX rack-scale system was with Blackwell in 2024.
- **Source:** [1612] NVIDIA Vera Rubin POD blog (16 March 2026)
- **URL:** https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/
- **Retrieved:** 2026-12-04
- **Quote:** "In 2024, NVIDIA shipped the first NVIDIA GB200 NVL72 rack-scale systems. In 2025, NVIDIA GB300 NVL72 was shipped."
- **Grade:** E3/E4
- **Limitation:** Vendor self-statement; "first" is NVIDIA's word, I did not verify with a customer record. Do not repeat "first" without attribution.
- **Status:** shipped

### C16-A-21
- **Claim:** Vera Rubin NVL72 rack properties: 18 compute trays, 9 NVLink switch trays, 1.3 million components, a single-wide MGX rack weighing "roughly 4,000 lbs", four cable cartridges housing 5,000 copper cables in the NVLink spine, 100% liquid cooling at 45 degC inlet, liquid-cooled busbars "supporting up to 5,000 A", rack-level energy storage (400 J per GPU) that reduces peak current demand by up to 25%.
- **Source:** [1612] NVIDIA Vera Rubin POD blog
- **URL:** https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/
- **Retrieved:** 2026-12-04
- **Quote:** "all packed into a single-wide third-generation NVIDIA MGX rack weighing roughly 4,000 lbs" ; "liquid cooled busbars supporting up to 5,000 A" ; "reduces peak current demands by up to 25%".
- **Grade:** E3
- **Limitation:** Vendor description. The blog gives 260 TB/s NVLink per rack while the datasheet table gives 216 TB/s (see Conflicts); do not quote NVLink bandwidth without choosing the datasheet.
- **Status:** shipped (see C16-A-18)

### C16-A-22
- **Claim:** MGX 1.2 (opened to OCP, 12 October 2026): the specification adds a liquid-cooled 5,000 A busbar and rack-scale blind-mate liquid cooling, and "supports rack deployments up to 250kW".
- **Source:** [1613] NVIDIA blog, OCP Global Summit 2026
- **URL:** https://blogs.nvidia.com/blog/ocp-global-summit-vera-rubin-scale-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "The architecture supports rack deployments up to 250kW while simplifying serviceability, deployment and infrastructure reuse."
- **Grade:** E3 (vendor statement of a specification contributed to a standards body)
- **Limitation:** 250 kW is the architecture's rack ceiling, which sits above the Vera Rubin NVL72 MaxP of 227 kW; it is not a measured load. Whether the OCP-published MGX 1.2 document itself states this was not opened.
- **Status:** specified (announced 12 October 2026)

### C16-A-23
- **Claim:** The DGX Vera Rubin NVL72 user guide (5 November 2026) lists four power shelves per rack, each 3 RU and rated 110 kW with six air-cooled 18.3 kW PSUs, fed by two 100 A whips at 415-480 V AC, and a liquid-cooled bus bar distributing 54 V DC.
- **Source:** [1611] NVIDIA DGX VR NVL72 User Guide
- **URL:** https://docs.nvidia.com/dgx/dgxvr-user-guide/dgxvr-user-guide.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Each rack has 4 power shelves. Each shelf is 3 RU high and rated at 110 kW, with 6 air-cooled 18.3 kW PSUs. Two 100 A whips supply each shelf at 415–480 V AC."
- **Grade:** E3
- **Limitation:** Installed shelf rating (4 x 110 kW = 440 kW) is capacity with redundancy, not rack load (datasheet MaxP is 227 kW). The user guide does not state a rack consumption figure in the pages searched.
- **Status:** shipped

## D. Beyond 200 kW: Kyber, 800 VDC and the megawatt rack

### C16-A-24
- **Claim:** Roadmap as of March 2026: Vera Rubin Ultra NVL576 will combine eight MGX NVL racks of 72 Rubin Ultra GPUs each in one NVLink domain (copper in rack, direct optical between racks). Kyber is a next-generation MGX NVL rack that "will double the NVLink domain per rack to fit 144 GPUs" and "will first be introduced with Vera Rubin Ultra as a standalone NVL144 system". NVIDIA gives no kW figure for Kyber in this post.
- **Source:** [1612] NVIDIA Vera Rubin POD blog
- **URL:** https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/
- **Retrieved:** 2026-12-04
- **Quote:** "NVIDIA Kyber is the next-generation MGX NVL rack design that will double the NVLink domain per rack to fit 144 GPUs." ; "Kyber will first be introduced with Vera Rubin Ultra as a standalone NVL144 system, providing customers with three options for Vera Rubin Ultra NVLink scale-up domains: NVL72, NVL144, and the flagship NVL576."
- **Grade:** E3
- **Limitation:** Future systems with no ship date stated in the post; the NVL576 name changed meaning since GTC 2025 (then 576 dies in one Kyber rack). Not available as of 2026-12-04 on any source opened.
- **Status:** announced (expected; no date on this page)

### C16-A-25
- **Claim:** The 600 kW figure for a Kyber rack dates from GTC 2025 (Kyber then described as a 576-GPU rack); an independent analyst's GTC 2026 recap states that NVIDIA did not restate Kyber's power requirement for the redesigned rack and that it may be nearer 300 kW (his speculation). No NVIDIA primary document opened gives a Kyber rack kW.
- **Source:** [X15] Lockwood (2026), GTC 2026 recap
- **URL:** https://blog.glennklockwood.com/2026/03/gtc-2026-recap.html
- **Retrieved:** 2026-12-04
- **Quote:** "Last year, NVIDIA debuted Kyber, its 576-GPU, 600 kW rack" ... "NVIDIA did not restate this new Kyber rack's power requirements"
- **Grade:** E5 (independent analyst commentary)
- **Limitation:** The 600 kW claim should be labelled "announced at GTC 2025, reported, not restated"; the source for 600 kW (DCD, 2025) returned HTTP 403 and was not opened. The 300 kW is the analyst's guess and must not be used as a figure.
- **Status:** announced / unconfirmed

### C16-A-26
- **Claim:** NVIDIA's 800 VDC programme: 54 V in-rack distribution was "designed for kilowatt (KW)-scale racks"; "As racks exceed 200 kilowatts, this approach begins to hit physical limits"; "a single 1 MW rack requires up to 200 kg of copper busbar" at 54 VDC; NVIDIA plans 800 VDC to "support 1 MW IT racks and beyond, starting in 2027", with full-scale production coinciding with Kyber in 2027, and claims racks "from 100 kW to over 1 MW" on one infrastructure.
- **Source:** [1614] NVIDIA Technical Blog, 800 VDC (20 May 2025, updated 31 July 2025)
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Traditional 54 V in-rack power distribution, designed for kilowatt (KW)-scale racks, isn't designed to support the megawatt (MW)-scale racks coming soon to modern AI factories." ; "As racks exceed 200 kilowatts, this approach begins to hit physical limits" ; "The physics of using 54 VDC in a single 1 MW rack requires up to 200 kg of copper busbar."
- **Grade:** E3
- **Limitation:** Vendor argument and plan dated May 2025; the timeline "2027" is expected, not delivered. Up-to-date Kyber timing is not restated in the opened 2026 NVIDIA pages (see Unverified).
- **Status:** announced (expected 2027)

### C16-A-27
- **Claim:** The OCP Foundation (12 October 2026) says power densities are "on track to reach and then surpass 1MW in a single rack", that the community has "secured a clear path to 1MW racks in power and cooling", but that "the busway and layout designs for 800VDC distribution to the rack are still incomplete", and that "even a 100kW rack is unlikely to deploy" at smaller sites.
- **Source:** [1620] OCP Foundation (2026), Realizing the OCP Open Data Center Ecosystem Vision
- **URL:** https://www.opencompute.org/news/realizing-the-ocp-open-data-center-ecosystem-vision/
- **Retrieved:** 2026-12-04
- **Quote:** (via WebFetch extraction; the page was not retrievable by curl) "with power densities on track to reach and then surpass 1MW in a single rack" ; "the busway and layout designs for 800VDC distribution to the rack are still incomplete" ; "even a 100kW rack is unlikely to deploy".
- **Grade:** E2/E4 (standards-body statement of an ecosystem's position; no specification cited in the extract)
- **Limitation:** Quotes come from a summariser extract, not a raw copy; check against the page before printing them. The 1 MW rack is a target, not a shipped system.
- **Status:** expected

### C16-A-28
- **Claim:** Google (29 April 2025): 48 V delivery "has worked well, scaling from 10 kilowatts to 100 kilowatts IT racks"; "ML will require more than 500 kW per IT rack before 2030"; Google introduces +/-400 VDC delivery "that can support up to 1 MW per rack", with power conversion and battery backup outside the IT rack (Mt Diablo sidecar); chip power rose "from 100W chips to accelerators exceeding 1000W".
- **Source:** [1618] Iyengar (2025), Google Cloud Blog
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "The first is simply that ML will require more than 500 kW per IT rack before 2030." ; "We are excited to introduce +/-400 VDC power delivery that can support up to 1 MW per rack." ; "from 100W chips to accelerators exceeding 1000W".
- **Grade:** E4 (operator statement, includes a forecast)
- **Limitation:** "Before 2030" is a Google projection (label expected). +/-400 VDC (Google, Meta, Microsoft Mt Diablo) differs from NVIDIA's 800 VDC; the ecosystem has not converged.
- **Status:** announced / expected

### C16-A-29
- **Claim:** Google reports liquid cooling in TPU pods since TPU v3 (2018): "liquid cooling at GigaWatt scale across more than 2000 TPU Pods in the past seven years", about 99.999% CDU availability, and liquid-cooled servers with "nearly half the geometrical volume" of air-cooled ones; water carries about 4,000 times more heat per unit volume than air for the same temperature change.
- **Source:** [1618] Iyengar (2025), Google Cloud Blog
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "we've deployed liquid cooling at GigaWatt scale across more than 2000 TPU Pods in the past seven years with remarkable uptime" ; "Water can transport approximately 4000 times more heat per unit volume than air for a given temperature change"
- **Grade:** E4 (operator-reported); the physical property is textbook
- **Limitation:** Self-reported fleet availability; no TPU chip or rack kW is given in this post (Google does not publish TPU TDP in any source I found).
- **Status:** shipped (operator deployment)

## E. Why density rose; open racks; the air-cooling counter-position

### C16-A-30
- **Claim:** NVIDIA states that the 72-GPU NVLink domain is built inside one rack: GB200 NVL72 required rack reinforcements (over 100 lbs of steel), a bus bar for 1,400 A, "four NVLink cartridges with over 5,000 copper cables", and liquid-cooled trays, because supporting "the weight, mating force, and cooling requirements of such a large GPU NVLink domain in a single rack necessitates careful electrical and mechanical modifications".
- **Source:** [X11] NVIDIA (2024), NVIDIA Contributes GB200 NVL72 Designs to OCP
- **URL:** https://developer.nvidia.com/blog/nvidia-contributes-nvidia-gb200-nvl72-designs-to-open-compute-project/
- **Retrieved:** 2026-12-04
- **Quote:** "Key design modifications include rack reinforcements with over 100 lbs of steel, a high capacity bus bar supporting 1,400 amp current flow, four NVLink cartridges with over 5,000 copper cables delivering 260 TB/s AllReduce bandwidth" (post dated Oct 15, 2024).
- **Grade:** E3
- **Limitation:** NVIDIA does not write here that copper's short reach forces the single rack; that causal link comes from C16-A-31.
- **Status:** shipped

### C16-A-31
- **Claim:** Why density rose (mechanism): NVLink at 1.8 TB/s per GPU runs over passive copper whose reach is a few feet, so NVIDIA packed as many GPUs as possible into one rack; NVIDIA's networking head is quoted that copper is "very cost effective, very cheap, and consumes zero power"; optical NVLink would have needed about 20,000 W extra per NVL72 (Huang, GTC 2024, as reported); in 2026 NVIDIA moves to optics between racks for NVL576 so that the domain need not sit in one enclosure.
- **Source:** [X14] The Register (5 April 2026), "Nvidia embraces optical scale-up as copper reaches limits"; [X16] Dell'Oro Group (2026), Inside OCP Global Summit 2026
- **URL:** https://www.theregister.com/2026/04/05/nvidia_optical_scale_up/ ; https://www.delloro.com/inside-ocp-global-summit-2026-cold-plates-800-vdc-sidecars-and-a-buildout-at-full-steam/
- **Retrieved:** 2026-12-04
- **Quote:** Register: "At 1.8 TB/s, the cables could only stretch a few feet before the signal degraded as GPUs communicated with one another." ... "Copper's limited reach also meant Nvidia had to cram as many GPUs into a single rack as possible." Dell'Oro: "Copper NVLink reaches only a few feet, which is why the scale-up domain has grown by packing more GPUs into a single cabinet."
- **Grade:** E5 (trade press and analyst, quoting NVIDIA executives; no NVIDIA primary statement of the reach limit found)
- **Limitation:** The reach statement is a journalist's and analyst's, with one NVIDIA quote on copper's merits; present it as reported. Ties density to scale-up topology, not to a cause of chip power alone (chip power rose too: C16-A-08 to 12).
- **Status:** shipped (mechanism); expected (optical scale-up reduces the pressure)

### C16-A-32
- **Claim:** Open Rack V3 power shelves: the OCP HPR V2 72 kW shelf (rev 1.0.0, 12 June 2026) is a 1 OU shelf with 6 x 12 kW PSU slots and 60 kW output at N+1 with dual cords; the ORV3 HVDC-LVDC 100 kW shelf (v1.0, initial release 20 Feb 2026) uses 6 x 18 kW PSUs with two HVDC cords. Both distribute over a common bus bar.
- **Source:** [X12] OCP, Open Rack V3 HPR V2 72kW Power Shelf; [X13] OCP, ORV3 HVDC-LVDC 100kW Power Shelf
- **URL:** https://www.opencompute.org/documents/open-rack-v3-hpr-v2-72kw-power-shelf-spec-v1-0-0-pdf ; https://www.opencompute.org/documents/orv3-hvdc-lvdc-100kw-power-shelf-spec-1-0-0-pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Power shelf option 1 – 6x 12kW PSU with dual cords ... 1 OU shelf with two AC power inputs. 6x 12kW PSU slots. Output power: 60kW with N+1 and dual cords." ; "Power shelf – 6x 18kW PSU with 2x HVDC cords"
- **Grade:** E2 (standards-body specification)
- **Limitation:** Shelf ratings, not rack consumption; the rack's busbar and frame ratings were not verified (the ORv3 base specification opened is the 8-page mechanical document with no power rating). The older "18 kW / 15 kW N+1" ORv3 shelf appears in search results only and is not recorded.
- **Status:** shipped (specifications published 2026)

### C16-A-33
- **Claim:** Open Rack Wide (ORW): Meta introduced ORW at the OCP Global Summit in October 2025 as an open, double-wide rack for the power, cooling and serviceability demands of AI systems; AMD Helios is built on it, with backside quick-disconnect liquid cooling and a double-wide layout that "reduces weight density".
- **Source:** [X21] Meta (2025), Open Hardware Is the Future of AI Data Center Infrastructure; [X22] AMD (2025), AMD Helios blog
- **URL:** https://about.fb.com/news/2025/10/open-hardware-future-data-center-infrastructure/ ; https://amd.com/en/blogs/2025/amd-helios-ai-rack-built-on-metas-2025-ocp-design.html
- **Retrieved:** 2026-12-04
- **Quote:** Meta: "We also introduced specifications for the Open Rack Wide (ORW) form factor, a new open source data rack standard for AI design." AMD: "the ORW specification defines an open, double-wide rack optimized for the power, cooling, and serviceability demands of next generation AI systems."
- **Grade:** E3/E4
- **Limitation:** No ORW rack kW found: the ORW Meta Design Specification v1.0.1 on opencompute.org is over 10 MB and could not be fetched (the frame figures 2390 x 1200 x 1219 mm and 4,700 kg load rating are from a search snippet only, not recorded as verified).
- **Status:** specified (2025); AMD Helios the first named product

### C16-A-34
- **Claim:** The practical limit of air cooling is a function of airflow and fan power: ASHRAE TC 9.9 states that "Air flows of a 40 to 50 kW rack could be up to 5000 cfm" while the "Floor tile best-in-class is 1900 cfm", that fan power of "10% to 20% is not uncommon for some of the denser servers" (down from 20% to as low as 2% during the multicore period), and that "In a 50 kW rack, the fan power translates to be at least 5 kW", drawn from the same UPS as the IT load.
- **Source:** [1619] ASHRAE TC 9.9 (2021)
- **URL:** https://www.ashrae.org/file%20library/technical%20resources/bookstore/emergence-and-expansion-of-liquid-cooling-in-mainstream-data-centers_wp.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "Air flows of a 40 to 50 kW rack could be up to 5000 cfm. Floor tile best-in-class is 1900 cfm." ; "A fan power percentage of 10% to 20% is not uncommon for some of the denser servers." ; "In a 50 kW rack, the fan power translates to be at least 5 kW."
- **Grade:** E2 (technical committee white paper)
- **Limitation:** 2021 paper, predating Blackwell; it gives constraints for raised-floor air supply, not one "air-cooling limit" in kW (I found no ASHRAE statement of a single cut-off). A secondary summary attributing a 20-30 kW ceiling to an older TC 9.9 water-cooling paper was not opened.
- **Status:** shipped (published 2021)

### C16-A-35
- **Claim:** For the counter-position "air cooling remains adequate for most inference": (a) the survey evidence supports it for the installed base (C16-A-02, -04, -05: most facilities have no rack at 30 kW or more and the most common design density is 4-5 kW); (b) NVIDIA itself sells air-cooled eight-GPU Blackwell nodes at 14.3 to 15 kW (C16-A-14) and its Blackwell datasheet compares "100 racks eight-way HGX H100 air-cooled versus 8 racks eight-way HGX B200 air-cooled"; (c) against it, the 2026 survey shows the share of facilities with racks of 30 kW or more rising from 19% to 24%, and every NVIDIA rack-scale NVL72 product (GB200, GB300, Vera Rubin) is liquid-cooled for its compute and switch trays (in GB200 the networking and storage devices stay air-cooled, C16-A-15).
- **Source:** [1607] NVIDIA Blackwell Datasheet; [1602] Uptime 2026; [1603] DGX GB200 guide; [1608] Blackwell Ultra datasheet
- **URL:** https://dam-cdn.nvd.orangelogic.com/AssetLink/y441155802qub41q118b2852i557jem5.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "TCO and energy savings for 100 racks eight-way HGX H100 air-cooled versus 8 racks eight-way HGX B200 air-cooled with equivalent performance." ; GB300: "The NVIDIA GB300 NVL72 features a fully liquid-cooled, rack-scale architecture" (Blackwell Ultra datasheet).
- **Grade:** E3 (vendor positioning) combined with E2 survey evidence
- **Limitation:** This is a synthesis row. The vendor comparison is projected and vendor-run; "equivalent performance" is NVIDIA's. No source opened measures the share of inference racks that are air-cooled; the writer must not state such a share. Rack totals for air-cooled nodes (several nodes per rack) are arithmetic, not a source claim.
- **Status:** shipped

### C16-A-36
- **Claim:** Uptime 2026 links PUE progress to cooling: "legacy infrastructure and cooling constraints are slowing progress", and "Adoption of direct liquid cooling (DLC) operating at elevated temperatures will help over the longer term."
- **Source:** [1602] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "Adoption of direct liquid cooling (DLC) operating at elevated temperatures will help over the longer term."
- **Grade:** E2
- **Limitation:** An expectation by Uptime Intelligence (label expected); no DLC share is given in the opened pages.
- **Status:** expected

## Extra sources without a number in the range (proposed bibliography lines, for numbers 1621 onwards if the parent adopts them)

- [**Source [X1]:**]{#source-X1} NVIDIA (n.d.). *NVIDIA A100 Tensor Core GPU* (product page). NVIDIA Corporation. Available at: [https://www.nvidia.com/en-us/data-center/a100/](https://www.nvidia.com/en-us/data-center/a100/) (accessed 2026-12-04).
- [**Source [X2]:**]{#source-X2} NVIDIA (n.d.). *NVIDIA H100 Tensor Core GPU* (product page). NVIDIA Corporation. Available at: [https://www.nvidia.com/en-us/data-center/h100/](https://www.nvidia.com/en-us/data-center/h100/) (accessed 2026-12-04).
- [**Source [X3]:**]{#source-X3} NVIDIA (n.d.). *NVIDIA H200 Tensor Core GPU* (product page). NVIDIA Corporation. Available at: [https://www.nvidia.com/en-us/data-center/h200/](https://www.nvidia.com/en-us/data-center/h200/) (accessed 2026-12-04).
- [**Source [X4]:**]{#source-X4} NVIDIA (n.d.). *NVIDIA Tesla V100 GPU Accelerator* (datasheet). NVIDIA Corporation. Available at: [https://images.nvidia.com/content/technologies/volta/pdf/tesla-volta-v100-datasheet-letter-fnl-web.pdf](https://images.nvidia.com/content/technologies/volta/pdf/tesla-volta-v100-datasheet-letter-fnl-web.pdf) (accessed 2026-12-04).
- [**Source [X5]:**]{#source-X5} NVIDIA (n.d.). *Introduction to NVIDIA DGX A100 System, NVIDIA DGX A100 User Guide.* NVIDIA Corporation. Available at: [https://docs.nvidia.com/dgx/dgxa100-user-guide/introduction-to-dgxa100.html](https://docs.nvidia.com/dgx/dgxa100-user-guide/introduction-to-dgxa100.html) (accessed 2026-12-04).
- [**Source [X6]:**]{#source-X6} Advanced Micro Devices (n.d.). *AMD Instinct MI325X GPUs* (product page). AMD. Available at: [https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html](https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html) (accessed 2026-12-04).
- [**Source [X7]:**]{#source-X7} Advanced Micro Devices (n.d.). *AMD Instinct MI300X Data Sheet.* AMD. Available at: [https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/data-sheets/amd-instinct-mi300x-data-sheet.pdf](https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/data-sheets/amd-instinct-mi300x-data-sheet.pdf) (accessed 2026-12-04).
- [**Source [X8]:**]{#source-X8} Advanced Micro Devices (n.d.). *AMD Instinct MI350X GPUs* (product page). AMD. Available at: [https://www.amd.com/en/products/accelerators/instinct/mi350/mi350x.html](https://www.amd.com/en/products/accelerators/instinct/mi350/mi350x.html) (accessed 2026-12-04).
- [**Source [X9]:**]{#source-X9} Intel Corporation (2025). *Intel Gaudi 3 AI Accelerator* (technical paper, V1 Rev. 2, March 2025). Intel. Available at: [https://www.presidio.com/wp-content/uploads/2025/06/gaudi-3-ai-accelerator-white-paper.pdf](https://www.presidio.com/wp-content/uploads/2025/06/gaudi-3-ai-accelerator-white-paper.pdf) (accessed 2026-12-04). (Reseller-hosted copy; prefer an Intel-hosted address if the parent can open one.)
- [**Source [X10]:**]{#source-X10} Intel Corporation (n.d.). *Intel Gaudi 3 AI Accelerator HL-338 PCIe Card* (product brief). Intel. Available at: [https://cdrdv2-public.intel.com/817488/Gaudi%203%20PCIe%20Product%20Brief_RB_1_V6.pdf](https://cdrdv2-public.intel.com/817488/Gaudi%203%20PCIe%20Product%20Brief_RB_1_V6.pdf) (accessed 2026-12-04).
- [**Source [X11]:**]{#source-X11} NVIDIA (2024). *NVIDIA Contributes NVIDIA GB200 NVL72 Designs to Open Compute Project.* NVIDIA Technical Blog, 15 October 2024. Available at: [https://developer.nvidia.com/blog/nvidia-contributes-nvidia-gb200-nvl72-designs-to-open-compute-project/](https://developer.nvidia.com/blog/nvidia-contributes-nvidia-gb200-nvl72-designs-to-open-compute-project/) (accessed 2026-12-04).
- [**Source [X12]:**]{#source-X12} Open Compute Project Foundation (2026). *Open Rack V3 HPR V2 72kW Power Shelf, Rev 1.0.0* (12 June 2026). OCP. Available at: [https://www.opencompute.org/documents/open-rack-v3-hpr-v2-72kw-power-shelf-spec-v1-0-0-pdf](https://www.opencompute.org/documents/open-rack-v3-hpr-v2-72kw-power-shelf-spec-v1-0-0-pdf) (accessed 2026-12-04).
- [**Source [X13]:**]{#source-X13} Open Compute Project Foundation (2026). *Open Rack V3 HVDC-LVDC 100kW Power Shelf Design Specification, Version 1.0.0.* OCP. Available at: [https://www.opencompute.org/documents/orv3-hvdc-lvdc-100kw-power-shelf-spec-1-0-0-pdf](https://www.opencompute.org/documents/orv3-hvdc-lvdc-100kw-power-shelf-spec-1-0-0-pdf) (accessed 2026-12-04).
- [**Source [X14]:**]{#source-X14} The Register (2026). *Nvidia embraces optical scale-up as copper reaches limits.* The Register, 5 April 2026. Available at: [https://www.theregister.com/2026/04/05/nvidia_optical_scale_up/](https://www.theregister.com/2026/04/05/nvidia_optical_scale_up/) (accessed 2026-12-04).
- [**Source [X15]:**]{#source-X15} Lockwood, G. K. (2026). *GTC 2026 recap.* Glenn K. Lockwood's blog, March 2026. Available at: [https://blog.glennklockwood.com/2026/03/gtc-2026-recap.html](https://blog.glennklockwood.com/2026/03/gtc-2026-recap.html) (accessed 2026-12-04).
- [**Source [X16]:**]{#source-X16} Dell'Oro Group (2026). *Inside OCP Global Summit 2026: Cold Plates, 800 Vdc Sidecars, and a Buildout at Full Steam.* Dell'Oro Group. Available at: [https://www.delloro.com/inside-ocp-global-summit-2026-cold-plates-800-vdc-sidecars-and-a-buildout-at-full-steam/](https://www.delloro.com/inside-ocp-global-summit-2026-cold-plates-800-vdc-sidecars-and-a-buildout-at-full-steam/) (accessed 2026-12-04).
- [**Source [X17]:**]{#source-X17} Kleyman, B. (2024). *Data Center Rack Density Has Doubled. And It's Still Not Enough.* Data Center Knowledge, 15 April 2024. Available at: [https://www.datacenterknowledge.com/hardware/data-center-rack-density-has-doubled-and-its-still-not-enough](https://www.datacenterknowledge.com/hardware/data-center-rack-density-has-doubled-and-its-still-not-enough) (accessed 2026-12-04).
- [**Source [X18]:**]{#source-X18} NVIDIA (2026). *NVIDIA Vera Rubin Ramps Into Full Production to Power Agentic AI Factories Worldwide.* NVIDIA Newsroom, 31 May 2026. Available at: [https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory) (accessed 2026-12-04).
- [**Source [X19]:**]{#source-X19} Pitts, S. (2026). *From Training to Production, NVIDIA and CoreWeave Close the Loop on Agentic AI.* NVIDIA Blog, 30 September 2026. Available at: [https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/](https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/) (accessed 2026-12-04).
- [**Source [X20]:**]{#source-X20} NVIDIA (2026). *NVIDIA and Oracle Expand NVIDIA Vera Rubin to Multi-Gigawatt Scale and Bring NVIDIA Vera CPU to Oracle Cloud Infrastructure.* Press release, 27 October 2026. Available at: [https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Oracle-Expand-NVIDIA-Vera-Rubin-to-Multi-Gigawatt-Scale-and-Bring-NVIDIA-Vera-CPU-to-Oracle-Cloud-Infrastructure/default.aspx](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Oracle-Expand-NVIDIA-Vera-Rubin-to-Multi-Gigawatt-Scale-and-Bring-NVIDIA-Vera-CPU-to-Oracle-Cloud-Infrastructure/default.aspx) (accessed 2026-12-04).
- [**Source [X21]:**]{#source-X21} Meta (2025). *Open Hardware Is the Future of AI Data Center Infrastructure.* Meta Newsroom, October 2025. Available at: [https://about.fb.com/news/2025/10/open-hardware-future-data-center-infrastructure/](https://about.fb.com/news/2025/10/open-hardware-future-data-center-infrastructure/) (accessed 2026-12-04).
- [**Source [X22]:**]{#source-X22} Advanced Micro Devices (2025). *AMD Helios: Advancing Openness in AI Infrastructure Built on Meta's 2025 OCP Open Rack for AI Design.* AMD Blog. Available at: [https://amd.com/en/blogs/2025/amd-helios-ai-rack-built-on-metas-2025-ocp-design.html](https://amd.com/en/blogs/2025/amd-helios-ai-rack-built-on-metas-2025-ocp-design.html) (accessed 2026-12-04).
- [**Source [X21b]:**] Advanced Micro Devices (2026). *AMD Launches Helios: The Highest Performing Rackscale AI Infrastructure Solution.* AMD Blog, 23 July 2026. Available at: [https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html](https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html) (accessed 2026-12-04).

## Unverified

- **Kyber rack power in kW as currently specified (600 kW to 1 MW):** the 600 kW figure rests on GTC 2025 remarks (DCD article, HTTP 403) and an independent recap (C16-A-25). NVIDIA's March 2026 and October 2026 pages opened give no Kyber kW and no ship date; secondary reports of a slip to 2028 were not confirmed. Searched: NVIDIA developer and newsroom pages, OCP 2026 blog, DCD, Register.
- **Whether the OCP-published MGX 1.2 document states 250 kW** (only NVIDIA's blog statement opened).
- **GB200 superchip total (about 2,700 W) and GB200/GB300 OEM rack figures (132 to 142 kW, HPE, Supermicro, Lenovo, Vertiv):** appear only in search snippets; not opened. NVIDIA's own figures are in C16-A-15 and -16.
- **AMD Helios rack power (about 225 to 245 kW in press) and any AMD/Schneider design figure:** no AMD page opened gives it. ORW frame ratings: spec too large to fetch.
- **Google TPU (any generation) and AWS Trainium chip or rack power:** no vendor-published TDP found. AWS pages list performance only; the "above 1,000 W needs liquid cooling" remark is a press report of an executive's comment, not opened.
- **Uptime Intelligence's perimeter-air limit (20 to 25 kW) and close-coupled limit (up to 50 kW), Schneider Electric's 25 to 30 kW air threshold, Vertiv's 29 kW air-cooled reference design:** pages returned HTTP 403 or were not opened; search snippets only. No ASHRAE statement of a single air-cooling cut-off in kW found.
- **AFCOM State of the Data Center 2025 (16 kW) and 2026 (27 kW):** reports are members-only; only the 2024 figure, via the report's author in trade press, is recorded (C16-A-07).
- **Share of enterprise inference racks that are air-cooled:** no source opened measures it.
- **NVIDIA Q3 FY2027 results wording on Vera Rubin shipments (17 November 2026):** page blocked.
- **GB200 NVL72 and GB300 NVL72 NVIDIA product pages:** carry no kW figure (checked); the docs pages above carry them.

## Conflicts

- **Level of average rack density:** Uptime (survey of operators of all kinds) gives 7.5 to 7.8 kW (excluding high-density outliers) and about 9 to 11 kW with them; AFCOM (member survey, via its author) gave 12 kW for 2024. Different samples and definitions (modal of each facility versus average rack); do not mix series.
- **Vera Rubin NVL72 NVLink bandwidth:** NVIDIA's datasheet table says 216 TB/s; NVIDIA's March 2026 blog says 260 TB/s per rack (also the GB200 OCP post's AllReduce figure 260 TB/s). Prefer the datasheet and say the sources differ.
- **Vera Rubin rack power:** three profiles (156, 187, 227 kW) in the datasheet against MGX 1.2 "up to 250kW"; they are different quantities (operating profile versus architecture ceiling).
- **Kyber:** GTC 2025 (576 dies counted as GPUs in one rack, 600 kW) versus GTC 2026 (144 GPUs per rack; NVL576 now eight racks); NVIDIA has not restated the rack power.
- **Rack figures for GB200/GB300:** NVIDIA documents give about 120 kW and 135 kW; OEM datasheets (not opened) are reported higher. State whose figure and its boundary.
- **Busbar voltage direction:** NVIDIA 800 VDC versus Google/Meta/Microsoft +/-400 VDC (Mt Diablo); OCP describes the 800 VDC rack-level designs as still incomplete (C16-A-27).
