# Claims ledger for Chapter 16 (merged from parts A to D, 2026-12-04)

## Part A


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
- **Source:** [1617] AMD press release 23 July 2026; [1616] AMD Helios MI455X brochure; [1682] AMD launch blog 23 July 2026 (footnote)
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
- **Source:** [X21] Meta (2025), Open Hardware Is the Future of AI Data Center Infrastructure; [1637] AMD (2025), AMD Helios blog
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

## Extra sources without a number in the range (proposed bibliography lines, for numbers 1619 onwards if the parent adopts them)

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
- [**Source [1682]:**] Advanced Micro Devices (2026). *AMD Launches Helios: The Highest Performing Rackscale AI Infrastructure Solution.* AMD Blog, 23 July 2026. Available at: [https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html](https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html) (accessed 2026-12-04).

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

## Part B


Method note. "Opened" means the page or file was read in this session; for PDFs the text was extracted locally and the quoted line was read in the extract. Quotes marked [fetch summary] come from a WebFetch answer, not from raw page text, and must be re-checked against the live page by the fact-checker. Derived figures (my own arithmetic) are marked DERIVED and carry no source grade of their own.

## A. ASHRAE classes

### C16-B-01
- **Claim:** In the Fifth Edition of ASHRAE's Thermal Guidelines (2021) the liquid-cooling (W) classes are renamed with the upper facility-water temperature in the name: W17 (previously W1), W27 (W2), W32 (W3), W40 (new), W45 (W4), W+ (W5); all carry a lower limit of 2 °C.
- **Source:** [1619] ASHRAE TC 9.9 (2021), Emergence and Expansion of Liquid Cooling in Mainstream Data Centers
- **URL:** https://www.ashrae.org/File%20Library/Technical%20Resources/Bookstore/Emergence-and-Expansion-of-Liquid-Cooling-in-Mainstream-Data-Centers_WP.pdf
- **Retrieved:** 2026-12-04
- **Quote:** "All classes will carry a lower temperature limit of 2°C (35.6°F). The classes are newly named as follows: W17 (previously W1), W27 (W2), W32 (W3), W40 (new), W45 (W4), and W+ (W5)."
- **Grade:** E2 (standards-body white paper that summarises the guideline; the class tables themselves are in the paid Fifth Edition, not opened)
- **Limitation:** The white paper reports the rename; it does not print the full class table. The numeric upper limit of W+ is not defined ("above 45 °C"). Check the class ranges against the Fifth Edition itself if the chapter prints a table.
- **Status:** in force (2021 edition)

### C16-B-02
- **Claim:** A server is only in a class if it delivers full performance over the whole class range: "operating within a particular environmental class requires full performance of the equipment over the entire environmental range of the specified class, based on nonfailure conditions" (Fifth Edition wording as quoted by TC 9.9).
- **Source:** [1619] ASHRAE TC 9.9 (2021)
- **URL:** same as C16-B-01
- **Retrieved:** 2026-12-04
- **Quote:** "operating within a particular environmental class requires full performance of the equipment over the entire environmental range of the specified class, based on nonfailure conditions."
- **Grade:** E2
- **Limitation:** Describes the rule; whether any given product complies is the vendor's claim (E3).
- **Status:** in force

### C16-B-03
- **Claim:** The Fifth Edition adds an air-cooled high-density class H1 with an allowable range of 15 to 25 °C and a recommended range of 18 to 22 °C, for equipment that cannot meet the A2 range when loaded.
- **Source:** [1619] ASHRAE TC 9.9 (2021)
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
- **Source:** [1619] ASHRAE TC 9.9 (2021)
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
- **Source:** [1605] NVIDIA (2025), Introduction to NVIDIA DGX B200 Systems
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
- **Source:** [1619] ASHRAE TC 9.9 (2021)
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
- **Source:** [1618] Iyengar and Huffman (2025), Google Cloud Blog; [1630] Padilla (2025)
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
- **Source:** [1618] Iyengar and Huffman (2025)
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
- **Claim:** LBNL (December 2024) estimates that US data centres directly consumed about 66 billion litres of water in 2023 (21.2 billion in 2014), 84 % of it by hyperscale and colocation facilities and 12 % by internal data centres, with hyperscale consumption in 2028 expected between 60 and 124 billion litres; the indirect water footprint from electricity use is "nearly 800 billion liters" (4.52 L/kWh on 176 TWh; see C16-E-07).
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
- **Source:** [1602] Uptime Institute (2026), Global Data Center Survey 2026
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "The increase in water consumption data collection is likely due to growing public pressure and new legislation"; "The 2026 industry average PUE is 1.52"
- **Grade:** E2 (industry survey with stated n)
- **Limitation:** Self-selected respondents; this survey reports whether water is tracked, not WUE values. No fleet-average WUE figure was found in this survey or in the other Uptime documents opened (see Unverified).
- **Status:** published (July 2026)

## G. Counter-position: air cooling remains adequate

### C16-B-39
- **Claim:** For the strongest case for air: Uptime's 2026 survey finds the average of operators' most common rack densities has only just passed 11 kW (7.8 kW without a few new high-density sites; 9 kW in 2025), that 4 to 5 kW remains the most common design density, and that most facilities still have no racks at 30 kW or more (76 % under 30 kW at the highest density deployed; 24 % have some racks at or above 30 kW, up from 19 % in 2025).
- **Source:** [1602] Uptime Institute (2026)
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/UptimeInstitute.GlobalDataCenterSurvey.2026.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "For the first time, the average of modal (most typical) rack densities surpassed 11 kW in our sample"; "The majority of facilities still do not have any racks at 30 kW or above in deployment."
- **Grade:** E2
- **Limitation:** Sample of enterprise, colocation and some cloud operators worldwide, not hyperscale AI clusters; counts facilities, not capacity or compute. About one in seven respondents reports 50 kW-plus racks, including some above 100 kW.
- **Status:** published (July 2026)

### C16-B-40
- **Claim:** Within the same survey, AI inference has risen to match AI training as a workload driving the highest-density racks (21 % of respondents each), while at densities under 50 kW enterprise applications such as databases and ERP dominate; Uptime also expects densities to track "Nvidia's product roadmaps" at the high end.
- **Source:** [1602] Uptime Institute (2026)
- **URL:** same as C16-B-39
- **Retrieved:** 2026-12-04
- **Quote:** "AI inference has risen to match AI training for the first time in this survey, with more than a fifth (21%) of respondents now reporting each as a workload driver for more powerful racks."
- **Grade:** E2
- **Limitation:** Counts respondents naming a driver, not workloads or MW; it supports both sides (inference does drive high-density racks).
- **Status:** published

### C16-B-41
- **Claim:** Evidence against air as adequate: TC 9.9 and Vertiv say that, as rack power passes 20 kW and socket power 300 to 400 W, air cooling "simply does not have the thermal transfer properties required" and "becomes untenable from an economic and sustainability perspective"; NVIDIA's DGX H100 guide limits air-cooled racks by cooling capacity; the rack-scale GB200 NVL72 is a liquid-cooled design (C16-B-11, C16-B-12).
- **Source:** [1628] Vertiv (2021); [1619] ASHRAE TC 9.9 (2021)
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

## Part C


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
- **Source:** [1618] Iyengar and Huffman (2025), Google Cloud Blog, 29 April 2025
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "we are excited to introduce +/-400 VDC power delivery that can support up to 1 MW per rack." [fetch]
- **Grade:** E4
- **Limitation:** Proposal and design direction by an operator; the post gives no deployment date.
- **Status:** announced

### C16-C-03
- **Claim:** Google states that ML will need more than 500 kW per IT rack before 2030 (Google's projection, rack boundary).
- **Source:** [1618]
- **URL:** https://cloud.google.com/blog/topics/systems/enabling-1-mw-it-racks-and-liquid-cooling-at-ocp-emea-summit
- **Retrieved:** 2026-12-04
- **Quote:** "The first is simply that ML will require more than 500 kW per IT rack before 2030." [fetch]
- **Grade:** E4
- **Limitation:** An operator's forecast; label as expected, Google named.
- **Status:** expected

### C16-C-04
- **Claim:** Google states the sidecar +/-400 VDC solution improves end-to-end efficiency by about 3 percent while freeing the whole IT rack for xPUs; the baseline and the loss boundary are not given.
- **Source:** [1618]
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
- **Source:** [1614] Blake et al. (2025), NVIDIA Technical Blog
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Improves end-to-end efficiency by up to 5% compared to current 54 V systems, ensuring better energy utilization." [fetch]
- **Grade:** E4
- **Limitation:** "Up to", no conditions, no method, no stated boundary (which losses are in); the baseline is the 54 V in-rack design, not Google's 48 V sidecar. Vendor-reported.
- **Status:** announced

### C16-C-10
- **Claim:** NVIDIA's 2025 blog states that full-scale production of 800 VDC data centres will coincide with NVIDIA Kyber rack-scale systems in 2027, and says that at GTC 2025 NVIDIA showed an 800 V sidecar to power 576 Rubin Ultra GPUs in one Kyber rack.
- **Source:** [1614]
- **URL:** https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
- **Retrieved:** 2026-12-04
- **Quote:** "Full-scale production of 800 VDC data centers will coincide with NVIDIA Kyber rack-scale systems in 2027." [fetch]
- **Grade:** E4
- **Limitation:** A roadmap statement of 20 May 2025; as of 2026-12-04 no document I opened shows Kyber or a native 800 VDC data centre shipping (see C16-C-14 and Unverified).
- **Status:** expected (NVIDIA)

### C16-C-11
- **Claim:** The NVIDIA 800 VDC blog names the partners: silicon providers (Analog Devices, Infineon, Innoscience, MPS, Navitas, onsemi, Renesas, ROHM, STMicroelectronics, Texas Instruments), power system components (Delta, Flex Power, Lead Wealth, LiteOn, Megmeet) and data-centre power systems (Eaton, Schneider Electric, Vertiv).
- **Source:** [1614]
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
- **Source:** [1613] NVIDIA (2026), OCP Global Summit blog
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
- **Claim:** NVIDIA reports that the GB300 NVL72 power shelf with energy storage reduces the peak power demand seen by the grid by 30 percent when training a Megatron LLM (measured on one instrumented power shelf in a GB200 rack, with and without the new energy-storage shelf, on one Megatron training run), using 65 joules per GPU of electrolytic-capacitor storage, a ramp-up power cap and a ramp-down "burner"; features are "available with GB300 NVL72" and "coming to GB200 NVL72".
- **Source:** [1653] Dimitrov et al. (2025), NVIDIA Technical Blog, 28 July 2025
- **URL:** https://developer.nvidia.com/blog/how-new-gb300-nvl72-features-provide-steady-power-for-ai/
- **Retrieved:** 2026-12-04
- **Quote:** "the peak power demand seen by the grid is reduced by 30% when training the Megatron LLM" [fetch]
- **Grade:** E4
- **Limitation:** Vendor measurement, one instrumented rack (a GB200 rack fitted with the new shelf), one workload; "up to 30%" is the blog's marketing line, the measured figure is 30; the storage smooths the shape seen by the grid, it does not return energy to the utility. The boundary is the rack power-shelf input. Burner energy is a loss (compare C16-C-18).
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

## Part D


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
- **Source:** [1601] Donnellan and Judge (2025), Uptime Institute
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "Many new facilities in high latitudes in North America and Europe have PUEs of 1.3 or better. This year, 15% of respondents report their PUE in this range."
- **Grade:** E5 (analyst survey of operator-reported values; n=681 for the PUE figure)
- **Limitation:** Global sample; respondents self-report; the high-latitude statement is qualitative and not tied to a specific boundary. It fits the Nordic-advantage argument but is far weaker than a measurement. Uptime also says it expects the share of efficient facilities to grow "as higher temperature set points take effect, particularly with the increased adoption of liquid-cooled IT hardware".
- **Status:** observed (survey 2025)

### C16-D-30
- **Claim:** Uptime's 2025 survey on rack density: the average of respondents' modal rack densities was almost 9 kW (8.3 kW in 2024); excluding facilities with typical density of 30 kW or above, 7.5 kW (6.8 kW in 2024). More than 80 % of responding operators say their facility has no racks above 30 kW (about the same share as the year before); around one in eight has some racks in the 30 to 59 kW range; cabinets above 100 kW exist but are rare. HPC or AI becomes the main driver of densified racks only above 60 kW per rack.
- **Source:** [1601] Donnellan and Judge (2025), Uptime Institute
- **URL:** https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0
- **Retrieved:** 2026-12-04
- **Quote:** "More than 80% of the operators responding to our survey say their facility has no racks above 30 kW" ; "it is only above 60 kW per rack that these computationally intense workloads take primacy over enterprise software as the main driver of densified infrastructure."
- **Grade:** E5 (analyst survey, global, n about 709 for the density figure)
- **Limitation:** Global, all facility types including enterprise; not Europe-only and not AI-inference-specific; shows that the typical installed base is air-cooled while AI racks are a minority of sites. This is the strongest primary-survey evidence for the counter-position that air cooling remains adequate for most of today's IT load; it is silent about the AI halls being built now.
- **Status:** observed (survey 2025)

### C16-D-31
- **Claim:** Uptime's survey notes that collection of water-usage data was the only sustainability metric to rise slightly, led by a 5 percentage point increase in Europe, "presumably motivated by the EU's Energy Efficiency Directive (EED), which requires reporting of water usage"; worldwide, collection of water-consumption data stands at 47 %; energy consumption and PUE are tracked by 84 % and 74 % of respondents.
- **Source:** [1601] Donnellan and Judge (2025)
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

## Part E: additions and corrections after round 1 (2026-12-04)

Duplicate source numbers were merged: 1682 into 1601, 1637 into 1602, 1665 into 1613, 1646 into 1614, 1629 and 1650 into 1618, 1621 into 1619; every earlier row now cites the surviving number. The numbers 1637 and 1682 were then reused for the two AMD blog posts below, and 1696 was assigned to the PJM note.

### C16-E-01
- **Claim:** PJM's account of the 22 July 2026 event (reviewed with Dominion at PJM's Operating Committee on 6 August 2026): at 7:56 a.m. a mechanical failure caused a 230 kV line in Northern Virginia to be removed automatically from service; data centres in the Dominion zone then disconnected and transferred to backup generation in two waves, 2,970 MW first and 1,099 MW second, "approximately 3,800 MW" in all; PJM's load fell from 99,984 MW to 96,205 MW and the area control error was back within limits in nine minutes. Similar transfers of about 1,500 MW each occurred in the Dominion zone on 10 July 2024 and 17 February 2025. PJM's operating committee chair said a normally cleared fault should not cause data centres to disconnect.
- **Source:** [1696] PJM (2026), PJM Inside Lines, 11 August 2026
- **URL:** https://insidelines.pjm.com/pjm-dominion-review-large-load-transfer-event/
- **Retrieved:** 2026-12-04 (raw page read)
- **Quote:** "In all, approximately 3,800 MW of Large Load disconnected and transferred without warning, Starling said."; "Upon the line's failure, the first load drop of 2,970 MW took place"; "a second wave of 1,099 MW"; "a mechanical failure caused a 230 kV line to be automatically removed from service in Northern Virginia"
- **Grade:** E4 (grid operator's report of preliminary findings; not a final report)
- **Limitation:** Preliminary; the loads are described as "data centers" and "computational loads", not as AI loads, and the mechanism is loss of load on a voltage disturbance (ride-through), not training power oscillation. Resolves the Texas RE figure of roughly 3,000 MW (C16-C-23): that is the first wave.
- **Status:** observable

### C16-E-02
- **Claim:** AMD's launch blog of 23 July 2026 states in its footnote that performance measurements were obtained on pre-production or reference hardware and that actual power consumption, thermal design and system configuration may vary by deployment and "are available to qualified customers and partners under a mutual non-disclosure agreement"; figures are projected and subject to change.
- **Source:** [1682] AMD (2026), AMD launch blog, 23 July 2026
- **URL:** https://www.amd.com/en/blogs/2026/amd-launches-helios-the-highest-performing-rackscale-ai-infrastructure-solution.html
- **Retrieved:** 2026-12-04 (raw page read)
- **Quote:** "Actual power consumption, thermal design, and system configuration may vary by deployment and are available to qualified customers and partners under a mutual non-disclosure agreement."
- **Grade:** E3 (vendor statement)
- **Limitation:** A footnote to performance claims; it supports "AMD publishes no rack power on the pages opened", not that no figure exists.
- **Status:** n/a

### C16-E-03
- **Claim:** AMD's blog of 14 October 2025 says Helios is built on the ORW (Open Rack Wide) specification that Meta submitted to OCP, which "defines an open, double-wide rack"; the double-wide layout "reduces weight density and improves serviceability". The blog concerns the MI450 series.
- **Source:** [1637] AMD (2025), AMD blog, 14 October 2025
- **URL:** https://amd.com/en/blogs/2025/amd-helios-ai-rack-built-on-metas-2025-ocp-design.html
- **Retrieved:** 2026-12-04 (raw page read)
- **Quote:** "the ORW specification defines an open, double-wide rack optimized for the power, cooling, and serviceability demands of next generation AI systems"; "Double-wide layout reduces weight density and improves serviceability."
- **Grade:** E3
- **Limitation:** Product naming differs (MI450 series in 2025, MI455X in 2026); no rack power.
- **Status:** announced

### Corrections to earlier rows (fact-check round 1)
- C16-A-19 and the Helios table row: the NDA sentence is in C16-E-02, not in the press release [1617] or the brochure [1616]; "double-wide" is in C16-E-03; the brochure says only "ORW-aligned rack design".
- C16-B-12 and B-13: QCT states 17 kW to air, 115 kW to liquid, 130 LPM and an ambient of "up to 35° Celsius"; it states no rack total and no power-shelf rating. The 132 kW is the book's sum of the two figures, and equals half of NVIDIA's 264 kW installed shelf input (eight 33 kW shelves, N+N), so it is not independent evidence of load.
- C16-B-16: [1624] attributes the 4 per cent per degree of chiller-plant temperature to unnamed "industry estimates" and states cooling energy costs; no method or baseline.
- C16-C-15: the "phases in 800 VDC distribution where it delivers the greatest benefit" sentence concerns Visionbay's K-1 platform "built with future NVIDIA Vera Rubin deployments in mind", not NVIDIA's Vera Rubin design itself; no ship date.
- C16-C-23: the Texas RE figure of roughly 3,000 MW is the first wave of the PJM figure (C16-E-01); PJM gives the cause as a mechanical failure of a 230 kV line.
- C16-C-25: the ENTSO-E text says "To refer to a minimum set of common connection requirements for data centres as basis for stakeholders' engagement and national use."
- C16-C-30: the Linesight and Wood Mackenzie figures give 30 to 44 weeks for switchgear, UPS and air-cooled chillers; the 46 is the upper end of mechanical equipment and modular mechanical solutions, not these items.
- C16-D-24: Delegated Regulation (EU) 2024/1364 Annex II (k) asks for the annual average temperature of the fluid used to cool the IT equipment, measured where the heated fluid enters the heat exchanger at the computer-room boundary (T_WH), and (l) the average intake-air setpoint (T_IN); it does not ask for coolant supply temperature or rack return temperature.
- C16-D-27, D-28: the Official Journal text of Annex IV point 7(d) reads "with a GWP of 750" without "or more"; verified in Cellar (celex 32024R0573); the book reads 750 as the threshold.
- C16-A-26: [1614] says "Full-scale production of 800 VDC data centers will coincide with NVIDIA Kyber rack-scale systems in 2027"; [1612] gives no date.
- Authors of [1618]: Madhusudan Iyengar and Amber Huffman.
- JUPITER (C16-D-11): the slide's "~24000 NVIDIA H100 GPUs" and heise's "around 24,000 Nvidia GH200 Grace Hopper superchips" agree, since a GH200 superchip carries one H100-class GPU.

### C16-E-04
- **Claim:** NERC's Large Loads Task Force white paper (July 2025) records that in 2023 a large data centre in the Midwest produced forced oscillations unexpectedly: a 1 Hz forced oscillation, with each perturbation at one-second intervals resulting in a well-damped 11 Hz ringdown, caused by active power electronics at the data centre. The paper presents it as an unintended control issue, separate from the training load profile it shows (Figure 3.8), which is a measured load profile and not a grid incident.
- **Source:** [1621] NERC Large Loads Task Force (2025), Characteristics and Risks of Emerging Large Loads
- **URL:** https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/whitepaper-characteristics-and-risks-of-emerging-large-loads.pdf
- **Retrieved:** 2026-12-04 (PDF opened with pdftotext)
- **Quote:** "In 2023, a large data center in the Midwest produced forced oscillations unexpectedly. A 1 Hz forced oscillation occurred when a natural frequency was stimulated by periodic forcing of a slower frequency"; "The system was inadvertently perturbed at one-second intervals by active power electronics at a data center."
- **Grade:** E5 (committee white paper; a report of one event, no operator or site named)
- **Limitation:** The data centre is not identified as AI training; the cause is a control interaction. The paper says forced oscillations "can also arise from unintended control issues involving large load equipment" and that AI data centres "can have load profiles that are periodic, repetitive, and sustained in nature", which is a risk statement, not an incident.
- **Status:** observable

### C16-E-05
- **Claim:** PNNL-39191 (April 2026, NASPI) reports that in October 2024 ERCOT observed real-power oscillations associated with ramping behaviour from a large cryptocurrency-mining data-centre load: a phasor measurement unit reporting at 30 frames per second showed about 7.5 Hz and 25 MW peak-to-peak, while a digital fault recorder at the same point showed the actual oscillation at about 23 Hz and 50 MW peak-to-peak; the low reporting rate caused aliasing and attenuation.
- **Source:** [1629] Chatterjee et al. (2026), PNNL-39191, Measurement Adequacy for Monitoring Data Center Oscillations
- **URL:** https://www.naspi.org/documents/measurement-adequacy-monitoring-data-center-oscillations (linked from https://www.energy.gov/oe/articles/monitoring-oscillations-large-data-centers); PDF https://www.naspi.org/sites/default/files/reference_documents/Measurement%20Adequacy%20for%20Monitoring%20Data%20Center%20Oscillations.pdf (the NASPI page opened in round 3, release date 2026-04-01)
- **Retrieved:** 2026-12-04
- **Quote:** "In October 2024, the Electric Reliability Council of Texas (ERCOT) observed real power oscillations associated with ramping behavior from a large crypto-mining data center load"; "the actual oscillation had a frequency of approximately 23 Hz and a peak-to-peak magnitude of 50 MW"
- **Grade:** E5 (national-laboratory technical report, not peer reviewed; the ERCOT event is cited from another source)
- **Limitation:** Cryptocurrency mining, not AI training. The report treats training-driven forced oscillation as a mechanism that "can produce coherent, periodic fluctuations" and shows no training event.
- **Status:** observable

### C16-E-06
- **Claim:** NERC's Level 3 Alert (initial distribution 4 May 2026) names "artificial intelligence training, cryptocurrency mining, and traditional data center uses" as examples of computational load, records that from the responses to its earlier Level 2 alert entities "generally did not have sufficient processes, procedures, or methods to address risks associated with computational loads", and sets Essential Actions: transmission and planning entities develop a list of modelling data (size and power factor, dynamic characteristics including UPS settings, composition, expected ramp rate, protective devices, on-site generation, facility use) and use the PERC1 model or better. Acknowledgement was required by 11 May 2026 and reporting by 3 August 2026. The alert states it "is not the same as a Reliability Standard, and it does not create a mandatory obligation to take the Essential Actions".
- **Source:** [1646] NERC (2026), Level 3 Alert, Essential Action to Industry: Computational Load Modeling, Studies, Instrumentation, Commissioning, Operations, Protection, and Control
- **URL:** https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf
- **Retrieved:** 2026-12-04 (PDF opened with pdftotext, read in full)
- **Quote:** "Examples of this load include artificial intelligence training, cryptocurrency mining, and traditional data center uses."; "NERC found that entities generally did not have sufficient processes, procedures, or methods to address risks associated with computational loads."
- **Grade:** E4 (reliability organisation's own directive to registered entities; not law and not a standard)
- **Limitation:** North American; records no incident attributed to training swings; the footnote mentioning oscillation only asks that computational load be represented "during power oscillations". Secondary pieces that say the alert singles out AI training as a likely source of forced oscillations are not borne out by the alert text opened.
- **Status:** observable

### Corrections and notes (round 2)
- C16-E-01: the two waves (2,970 + 1,099) sum to 4,069 MW; PJM gives approximately 3,800 MW as the total and observed a fall in load from 99,984 MW to 96,205 MW (3,779 MW); the difference is not explained. "Mechanical failure" is Dominion's preliminary investigation as reported by PJM.
- Uptime 2024 DLC barriers (n=86, up to three answers): cost 41, reliability 38, limited choice of equipment or vendors 30, maintenance 29, coolant leaks 27, supply chain 23 per cent.
- A Dominion Energy and RPI preprint (Mishra et al.) reports 14.7 to 14.8 Hz oscillations emerging from a data centre in Dominion's grid, attributed to an unplanned exogenous excitation and a controller interaction. It was read (fact-check round 2) but no verified URL is held, so it is not cited.
- Source numbers 1621, 1629 and 1646 were free after the round 1 mergers and are reused for the three rows above; earlier ledger text that mentions "1621 into 1619" and "1629 and 1650 into 1618" refers to the old merged numbers.

### C16-E-07
- **Claim:** The final peer-reviewed version of the LBNL report (escholarship, 20 December 2024, DOI 10.71468/P1WC7Q; authors incl. Nuoa Lei and Md Abu Bakar Siddik) gives: average site WUE "just over 0.36 L/kWh through 2023", rising "slightly, reaching between 0.45 and 0.48 L/kWh" after 2023, "reflecting increasing WUEs in the hyperscale and colocation data centers, along with the increased water consumption of liquid-cooled systems"; direct consumption 66 billion litres in 2023, 84 per cent hyperscale and colocation; about 176 TWh consumed in 2023; PUE 1.4 in 2023; indirect water "nearly 800 billion liters", a national average of 4.52 L/kWh "energy consumption by a data center" (United States only). The report's own totals give 66 bn L / 176 TWh = 0.375 L per kWh of total electricity, and with PUE 1.4 (126 TWh IT energy) 0.52 L per kWh of IT energy. Break-even extra electricity as share of IT energy = site WUE / 4.52: 0.36 gives 8 per cent, 0.52 gives 11.5 per cent (the book's arithmetic).
- **Source:** [1635] Shehabi et al. (2024)
- **URL:** https://escholarship.org/uc/item/32d6m0d1 (PDF https://escholarship.org/content/qt32d6m0d1/qt32d6m0d1.pdf)
- **Retrieved:** 2026-12-04 (read by the fact-checker, round 3)
- **Grade:** E5 in the chapter (modelled estimate)
- **Limitation:** Fleet average over air-cooled, dry-cooled and evaporative sites; a site with documented evaporative use has a larger saving and a proportionally larger break-even. The 4.52 is per kWh of data-centre electricity, United States grid mix; a Union supplier's figure may differ by a large factor. The earlier "truncated text" caveat is withdrawn: the final text is complete.
- **Status:** published
