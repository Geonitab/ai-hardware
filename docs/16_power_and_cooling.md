# Power and cooling: from air to liquid {#power-and-cooling}

A hall that houses AI hardware is limited by what its electrical and cooling systems can deliver to one rack. Between the typical rack of the installed base and the vendor-specified maxima of the rack-scale systems that began shipping in 2024 lies a factor of 11 to 29, while the closest matched step between two AI systems, four DGX H100 nodes at node maxima against a GB200 NVL72 at its stated rack power, is about 2.9 (different boundaries, Proposition 2; the book's arithmetic). This chapter concerns **L4 Facility** and **L5 Energy**, where the thesis (T0) expects the binding constraint of leading deployments to sit. It tests T3, buildings are slower than chips, by asking what a designer must assume across several chip generations, and records the rack temperatures that bear on T4, which Chapter 19 tests. Specified, measured and derived figures carry an evidence grade, E1 to E5, and every statement about the future one of the labels *observable*, *expected* or *speculation* of *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)).

*Research question: How far apart are the typical rack and the rack-scale systems, what does each step of cooling and power distribution cost in temperature, water and lead time, and what does that leave for the facility designer who must serve several chip generations?*

*Answer in brief: A surveyed typical rack draws 7.8 to 11 kW; rack-scale systems are specified at about 120 kW (GB200 NVL72, shipped 2024), 135 kW (GB300 NVL72, shipped 2025) and up to 227 kW (Vera Rubin NVL72, MaxP profile, in production, no delivery count). That is a distance between the installed base and the leading edge, not a rise in the average; the closest matched step, four DGX H100 nodes against a GB200 NVL72 across different boundaries, is 2.9, most of it GPUs per rack. Megawatt racks are announced, not shipping, and air serves up to about 41 kW per rack. In temperature, the rack inlet (45 °C for the newest rack) is the decision of highest leverage, and the cost of warm water was measured in one 40 °C test on an older part. In water, no source compares two designs. In lead time, power transformers take about 2.5 years in the United States; no hall delivery time or chip replacement cycle was found, so T3 and T4 are open (T4 until Chapter 19). No grid event attributed to training swings was found, and the Nordic advantage for liquid-cooled halls was not measured. A hall for several generations needs an envelope of rack classes up to about 250 kW and, once priced, a reserved route to one megawatt.*

![Temperatures from chip to outdoor air, with the heat-reuse branch](images/diagram_16_power_cooling.png)

*Figure 16.1: The temperature budget, with arrows in the direction of heat flow from the chip to outdoor air; the rack inlet is the facility-water supply plus the CDU approach. Case limit: ASHRAE TC 9.9 (2021), 80 to 90 °C, the low 70s being an expectation of 2021. Rack inlet: LUMI's 32 °C to the Vera Rubin NVL72's 45 °C. Rack outlet: 40 to 44 °C at LUMI and JUPITER (E4) to QCT's 65 °C maximum return (E3). CDU approach: Project Deschutes, 3 K (E4); the dry-cooler approach is not known. Hottest hour: SMHI, Stockholm, 2015 to 2025. Reuse is tested in Chapter 19.*

### How to read the figures

A chip figure is a configurable ceiling (thermal design power, TDP, or typical board power, TBP), not measured draw. For racks, a *maximum* is a vendor's stated limit, a *designed* figure a vendor's design value and a *rating* installed capacity, such as a power shelf with redundancy, not a load. Status words are *shipped* (delivery stated), *in production* (production stated, delivery not) and *announced*. Two temperatures are kept apart: the *rack inlet* is the coolant temperature at the rack (45 °C in the Vera Rubin NVL72 datasheet), and the *facility-water supply* is the water leaving the heat-rejection plant for the cooling distribution unit (CDU) between plant and rack. The *CDU approach* is the temperature difference between the two, here 3 K in one case, so the rack inlet is the facility-water supply plus that approach.

Grades are the book's E1 to E5, defined in Chapter 2: E1 independent measurement under a published method, E2 a standard, a regulator's text or a peer-reviewed paper, E3 a vendor specification, E4 a vendor-reported result, E5 an analyst, press or the book's own estimate. Types that definition does not name are graded here, for Chapter 2 to confirm: consortium specifications and manufacturers' data sheets E3; reports of events or practice by operators, grid operators and reliability bodies E4; surveys, committee white papers, laboratory reports and modelled estimates E5; NIST reference data E2. The book's own counts and arithmetic are E5 and name their inputs. A statement about the future is *expected* only where a stated trend or a decided instrument supports it; a single vendor's roadmap or one operator's forecast is attributed to its author and labelled *speculation*. Not covered: cost per kW, fire safety, noise, leak detection, seismic design, Swedish permit and water law. PUE values compared here have unlike boundaries, and PUE, WUE and ERE belong to Chapter 19. The series' treatment of data centres in Europe is in *AI Environment*, Chapter 18 ([14, Nordqvist, 2026](29_references.md#source-14)); Chapters 17, 18 and 23 take grid connection, electricity supply and equipment security.

## Proposition 1: the distance between the installed base and rack-scale systems is an order of magnitude, and megawatt racks are announced, not shipping

Uptime Institute's 2026 survey (E5, self-selected respondents) reports that the average of operators' modal, that is most typical, rack densities passed 11 kW for the first time, after 9 kW in 2025. A few new high-density facilities pull it up; without them the average is 7.8 kW, against 7.5 kW in 2025, the better indicator of trend. The most common density deployed remains 4 to 5 kW, and 24 per cent of respondents have some racks of 30 kW or more, up from 19 per cent ([1602, Uptime Institute, 2026](29_references.md#source-1602)).

At the other end NVIDIA specifies about 120 kW for the GB200 NVL72 ([1603, NVIDIA, n.d.](29_references.md#source-1603)), a designed 135 kW for the GB300 NVL72 ([1609, NVIDIA, n.d.](29_references.md#source-1609)) and, for the Vera Rubin NVL72, three operating profiles of one rack: 156 kW (MaxLPS), 187 kW (MaxQ) and 227 kW (MaxP) ([1610, NVIDIA, 2026](29_references.md#source-1610)). All are E3; the datasheet does not define the profiles. NVIDIA states that it shipped the GB200 NVL72 in 2024 and the GB300 NVL72 in 2025 ([1612, Bhargava et al., 2026](29_references.md#source-1612)). For the Vera Rubin NVL72, CoreWeave announced availability and a first production customer on 30 September 2026 ([1698, Pitts, 2026](29_references.md#source-1698)) and Oracle general availability on 27 October 2026 ([1699, NVIDIA, 2026](29_references.md#source-1699)) (read through a summarising extract), after NVIDIA's statement of 31 May 2026 that production shipments would begin "this fall" ([1697, NVIDIA, 2026](29_references.md#source-1697)); no source opened gives a delivery count.

*Table 16.1: Rack and node power as of 2026-12-04. Figures are maxima or designed power at the stated boundary, not measured loads.*

| System or case | Status | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Surveyed typical rack, all workloads | Survey, July 2026 | 11 kW (7.8 kW without a few new sites) | E5 | ([1602, Uptime Institute, 2026](29_references.md#source-1602)) | Mean of modal values, self-selected respondents |
| DGX A100 node, air-cooled | Shipped | 6.5 kW max | E3 | ([1691, NVIDIA, n.d.](29_references.md#source-1691)) | One node, at the supply limit |
| DGX H100/H200 node, air-cooled | Shipped | 10.2 kW max | E3 | ([1604, NVIDIA, n.d.](29_references.md#source-1604)) | One node |
| DGX B200 node, air-cooled | Shipped | 14.3 kW max | E3 | ([1605, NVIDIA, n.d.](29_references.md#source-1605)) | One node |
| DGX B300 node, air-cooled | Shipped | 15 kW system max | E3 | ([1606, NVIDIA, n.d.](29_references.md#source-1606)) | One node |
| Four DGX H100 in one rack | Vendor design guide | 40.8 kW | E3 | ([1641, NVIDIA, 2023](29_references.md#source-1641)) | Four nodes at maximum |
| GB200 NVL72 rack | Shipped 2024 (NVIDIA) | About 120 kW | E3 | ([1603, NVIDIA, n.d.](29_references.md#source-1603)) | "Approximately"; OEM sheets quote more (not opened) |
| GB300 NVL72 rack | Shipped 2025 (NVIDIA) | 135 kW designed | E3 | ([1609, NVIDIA, n.d.](29_references.md#source-1609)) | Software guide's design figure |
| Vera Rubin NVL72 rack | In production; first customer 30 Sept 2026; no delivery count | 156, 187 or 227 kW by profile | E3 | ([1610, NVIDIA, 2026](29_references.md#source-1610)) | Profiles undefined; no customer shown running MaxP |
| MGX 1.2 architecture | Specified 12 Oct 2026 | Up to 250 kW | E3 | ([1613, NVIDIA, 2026](29_references.md#source-1613)) | A ceiling, not a load |
| AMD Helios, 72 MI455X GPUs | In production; AMD gives first deployment as Q4 2026 | No rack kW public | E3 | ([1617, AMD, 2026](29_references.md#source-1617)) | Power only under non-disclosure ([1682, AMD, 2026](29_references.md#source-1682)) |
| NVIDIA Kyber | Announced; 2027 per NVIDIA's 2025 post (*speculation*) | 600 kW reported at GTC 2025, not restated | E5 | ([1695, Lockwood, 2026](29_references.md#source-1695)) | No NVIDIA document opened gives kW |
| Google ±400 VDC rack | Announced | Up to 1 MW | E4 | ([1618, Iyengar & Huffman, 2025](29_references.md#source-1618)) | Design direction, no date |
| Mt. Diablo power rack | Specification effective 8 Oct 2026 | 800 kW to 1 MW or more | E3 | ([1649, Microsoft, 2026](29_references.md#source-1649)) | A sidecar rack, not an IT rack |

The factor of 11 to 29 (120 kW against 11 kW, 227 kW against 7.8 kW; the book's arithmetic) compares a modal rack with a flagship's maximum, so it is a distance and not a rise in one quantity. The matched steps are smaller, each over a different interval and boundary: Uptime's series without outliers moved from 7.5 to 7.8 kW in one year, the DGX node maximum from 6.5 kW (A100) to 15 kW (B300) by 2.3, and four DGX H100 at node maxima to a GB200 NVL72 at its designed rack power by 2.9 (the H100 to the 2024 rack; Proposition 2).

Beyond 227 kW the evidence turns from shipped to announced. NVIDIA's March 2026 post gives Kyber no kW figure or date ([1612, Bhargava et al., 2026](29_references.md#source-1612)); the 600 kW figure dates from GTC 2025, when Kyber was a 576-GPU rack, and was not restated ([1695, Lockwood, 2026](29_references.md#source-1695)). Google announces ±400 VDC delivery for up to 1 MW per rack and projects more than 500 kW per machine-learning rack before 2030 ([1618, Iyengar & Huffman, 2025](29_references.md#source-1618)); the projection is *speculation*, one operator's forecast. NVIDIA's 2025 post says full-scale production of 800 VDC data centres will coincide with Kyber in 2027 ([1614, Blake et al., 2025](29_references.md#source-1614)), also *speculation*, a single-vendor roadmap, and the OCP Foundation says the 800 VDC busway and layout designs are still incomplete ([1620, Grossner et al., 2026](29_references.md#source-1620)). The megawatt rack is announced, not shipping, as of 2026-12-04.

**The counter-position at its best.** The order of magnitude compares a typical rack with a flagship. Most operators have no rack above 30 kW and AI capacity sits in few sites, so the hall most readers will manage is the 7.8 kW one. Correct, and the heading states a distance. The claim concerns a hall designed now for a long life, which must receive systems that vendors specify at 120 to 250 kW; in the EUDCA survey 33.9 per cent of the high-end European operators that answered report average AI-rack power of 50 kW or more and 14.8 per cent of 100 kW or more, so the survey shows demand from 50 kW upward and not yet at 120 kW (derived from its bands; a share of respondents, not of racks; E5) ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)).

## Proposition 2: most of the step in rack power between two pairs of systems is the number of GPUs per rack; why the number rose is reported, not shown

Chip power has risen within each vendor's line.

*Table 16.2: Accelerator power ceilings as of 2026-12-04. Definitions differ between vendors.*

| Accelerator | Figure | Grade | Source | Limitation |
|---|---|---|---|---|
| NVIDIA V100 SXM2 | 300 W | E3 | ([1690, NVIDIA, n.d.](29_references.md#source-1690)) | Ceiling |
| NVIDIA A100 SXM | 400 W | E3 | ([1688, NVIDIA, n.d.](29_references.md#source-1688)) | Column read from table order; custom SKUs up to 500 W |
| NVIDIA H100 SXM | Up to 700 W, configurable | E3 | ([1689, NVIDIA, n.d.](29_references.md#source-1689)) | Ceiling |
| NVIDIA B200 in HGX | Up to 1,000 W, configurable | E3 | ([1607, NVIDIA, n.d.](29_references.md#source-1607)) | Ceiling |
| NVIDIA B200 in GB200 NVL72 | Up to 1,200 W, configurable | E3 | ([1607, NVIDIA, n.d.](29_references.md#source-1607)) | Not the superchip total |
| NVIDIA B300 in GB300 NVL72 | Up to 1,400 W (HGX B300: 1,100 W) | E3 | ([1608, NVIDIA, n.d.](29_references.md#source-1608)) | Ceiling |
| AMD MI355X | 1,400 W typical board power | E3 | ([1615, AMD, n.d.](29_references.md#source-1615)) | TBP, not TDP |
| AMD MI455X (Helios) | 2,500 W maximum TBP, liquid-cooled | E3 | ([1616, AMD, 2026](29_references.md#source-1616)) | In production per AMD |
| NVIDIA Rubin | No TDP published; 1,800 W assumed for NVL4 in a footnote | E3 | ([1610, NVIDIA, 2026](29_references.md#source-1610)) | An assumption in a projection |

Within NVIDIA's line the ceiling rose from 300 W (V100) to 1,400 W (B300), a factor of 4.7 (the book's arithmetic), not the pair compared next.

Rack power is GPUs per rack times rack power per GPU, an identity that says what a step consists of and not why it occurred. Four DGX H100 nodes (32 GPUs, 40.8 kW at node maxima) and a GB200 NVL72 (72 GPUs, about 120 kW designed) differ in rack power by 2.9: GPU count by 2.25 and rack power per GPU, 1.28 kW against 1.67 kW, by 1.31 (2.25 times 1.31 is 2.9). The chip ceiling rose by 1.71 (700 W to 1,200 W), which the book does not reconcile with 1.31: a node maximum and a designed rack figure are different boundaries. An eight-GPU DGX B200 node (14.3 kW, 1.79 kW per GPU) against the GB200 NVL72 (1.67 kW per GPU) shows no rise in power per GPU; that second pair compares a node with a rack. On both pairs most of the step is more GPUs in one rack (the book's arithmetic; indicative, not a decomposition).

The vendor-reported reason is the scale-up domain. NVIDIA states that the 72-GPU NVLink domain needed over 100 lb of steel and over 5,000 copper cables (E3) ([1692, NVIDIA, 2024](29_references.md#source-1692)), but does not write that the reach of copper forces the single rack. That argument comes from the trade press and an analyst: at 1.8 TB/s per GPU the cables could stretch only a few feet (E5) ([1693, The Register, 2026](29_references.md#source-1693)) ([1694, Dell'Oro Group, 2026](29_references.md#source-1694)).

**The counter-position at its best.** Density is a vendor's choice, not physics: nothing in the ledger shows that a 72-GPU domain must sit in one rack except an E5 argument about cables, and AMD's Helios also places 72 GPUs in one, double-wide, ORW rack ([1637, AMD, 2025](29_references.md#source-1637)) ([1616, AMD, 2026](29_references.md#source-1616)), while publishing no rack power ([1682, AMD, 2026](29_references.md#source-1682)). Conceded as far as physics goes; the design inference is narrower: the two vendors whose rack-scale systems ship or are in production in 2026 chose the 72-GPU rack, and a hall is built for products that exist.

## Proposition 3: air has a practical ceiling, and the ceiling is a property of the rack, not of AI

ASHRAE Technical Committee 9.9 states the constraint in airflow and fan power: a rack of 40 to 50 kW could need up to 5,000 cfm where the best floor tile delivers 1,900 cfm, and fan power of 10 to 20 per cent, not uncommon for some of the denser servers and at least 5 kW in a 50 kW rack, draws on the same UPS as the IT load (E5, a 2021 committee white paper with no single cut-off in kW) ([1619, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1619)).

Vendor practice supports a higher figure for eight-GPU nodes. NVIDIA's design guide puts four DGX H100 systems, 40.8 kW, in an air-cooled rack, gives a minimum of 157 ft³/min per kilowatt for its SuperPOD design, says that actual requirements vary with conditions, altitude and component temperature difference, and warns that cooling capacity could constrain rack power density (E3) ([1641, NVIDIA, 2023](29_references.md#source-1641)). For four nodes that is about 6,400 cfm (the book's arithmetic; the guide states no rack airflow). ASHRAE's "up to" 5,000 cfm for 40 to 50 kW is 100 to 125 cfm per kW (the book's arithmetic), so NVIDIA's design minimum is the stricter; it belongs to one H100 design and does not transfer, as the DGX B200 node's own 1,550 cfm at 14.3 kW, 108 cfm per kW, shows ([1605, NVIDIA, n.d.](29_references.md#source-1605)). The 6,400 cfm is 3.4 times ASHRAE's 1,900 cfm best floor tile, so a class A hall must check delivery by containment and tiles (the book's reading). The ceiling is thus about 41 kW and 6,400 cfm per rack with a vendor-validated design, not a general property of air. Four B200 nodes (14.3 kW each) would draw 57 kW at maximum, so a 41 kW air hall takes two nodes per rack (28.6 to 30 kW for B200 or B300) or moves to liquid (the book's arithmetic; the design guide for those generations was not opened).

Rack-scale products depart from air. Every NVL72 product has liquid-cooled compute and switch trays ([1603, NVIDIA, n.d.](29_references.md#source-1603)) ([1608, NVIDIA, n.d.](29_references.md#source-1608)) ([1612, Bhargava et al., 2026](29_references.md#source-1612)), but a liquid-cooled rack still rejects heat to air: in the GB200 the networking and storage stay air-cooled ([1603, NVIDIA, n.d.](29_references.md#source-1603)). QCT's implementation at an ambient of up to 35 °C puts 17 kW to air and 115 kW to liquid (E3) ([1626, QCT, 2025](29_references.md#source-1626)), and CoreWeave plans 85 per cent liquid and 15 per cent air for its GB200 clusters (a plan of April 2025 at cluster level; E4) ([1687, CoreWeave, 2025](29_references.md#source-1687)).

Liquid-to-air units let cold-plate servers run in legacy halls (E4) ([1632, Microsoft, 2024](29_references.md#source-1632)); QCT's stand-alone unit removes 75 kW at 110 L/min with coolant 10 K above ambient (E3) ([1626, QCT, 2025](29_references.md#source-1626)). They deliver heat to the room's air system, so they relocate the limit and do not remove it (the book's reading). An OCP white paper by door suppliers analyses rear-door heat exchangers on a 30 kW rack (E4) ([1623, Open Compute Project et al., 2023](29_references.md#source-1623)). OCP specifies immersion (E3) ([1645, Open Compute Project et al., 2023](29_references.md#source-1645)); 26 per cent of Uptime's 94 direct-liquid-cooling users in 2024 used single-phase and 13 per cent two-phase full immersion (multiple answers; E5) ([1638, Uptime Institute, 2024](29_references.md#source-1638)).

**The counter-position at its best: air cooling will remain adequate for most inference, and liquid has costs.** In Uptime's surveys more than 80 per cent of operators in 2025 had no rack above 30 kW ([1601, Uptime Institute, 2025](29_references.md#source-1601)), and 76 per cent in 2026 were below 30 kW at their highest rack (read from chart text) ([1602, Uptime Institute, 2026](29_references.md#source-1602)). In the EUDCA survey 83.0 per cent of European colocation and hyperscale operators use air cooling for high-power racks, beside 47.1 per cent that use direct liquid cooling (multiple answers), and 57.3 per cent report average AI-rack power below 30 kW (derived; E5) ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)). In Uptime's 2024 survey (two years old at this date) 22 per cent used some direct liquid cooling, nearly half of those on fewer than 10 per cent of racks, and the barriers named most often were cost (41 per cent), reliability (38), limited choice of equipment or vendors (30), maintenance (29) and coolant leaks (27) (up to three answers; n=86; E5) ([1638, Uptime Institute, 2024](29_references.md#source-1638)). NVIDIA sells air-cooled eight-GPU Blackwell nodes at 14.3 to 15 kW ([1605, NVIDIA, n.d.](29_references.md#source-1605)) ([1606, NVIDIA, n.d.](29_references.md#source-1606)).

Against that stands operator experience: Google reports liquid cooling since the TPU v3 of 2018 and about 1 GW of liquid-cooled capacity by 2024 (E4) ([1618, Iyengar & Huffman, 2025](29_references.md#source-1618)) ([1630, Padilla, 2025](29_references.md#source-1630)). That shows liquid cooling is operable at scale, not that inference needs it. The position is conceded in part. Air cooling is adequate for the installed base and for inference on eight-GPU nodes of 10 to 15 kW, at up to about 41 kW and 6,400 cfm per rack, and not by design for the rack-scale NVL72 products. Inference is no guarantee of low density: Uptime finds that it matches training, at 21 per cent each, as a driver of the highest-density racks ([1602, Uptime Institute, 2026](29_references.md#source-1602)). No source opened measures the share of inference racks that are air-cooled, so the book states none.

## Proposition 4: the rack inlet temperature is a design choice that couples cooling, water use and the quality of heat

ASHRAE's Fifth Edition names its liquid-cooling classes after the upper facility-water temperature, W17, W27, W32, W40, W45 and W+ ([1619, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1619)). TC 9.9 expected in 2021 that case temperature limits would fall from 80 to 90 °C towards the low 70s °C for CPUs with high-bandwidth memory (E5; an earlier expectation, not tested here, since no Blackwell or Rubin case limit was found) ([1619, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1619)).

Products now sit in the top band. The Vera Rubin NVL72 datasheet specifies a 45 °C inlet with 100 per cent liquid cooling engineered for it ([1610, NVIDIA, 2026](29_references.md#source-1610)). An NVIDIA blog says that coolant entering the chip at 45 °C leaves it at roughly 55 °C, a chip-exit figure and not a rack outlet or a specification, and, citing unnamed "industry estimates" with no method or baseline, that each degree of higher chiller-plant temperature cuts cooling energy costs by about 4 per cent (E4) ([1624, Parker, 2026](29_references.md#source-1624)). QCT specifies a 45 °C maximum inlet and a 65 °C maximum return for its GB200 NVL72 rack (E3) ([1626, QCT, 2025](29_references.md#source-1626)). LUMI uses 32 °C ([1639, Robertsén, 2024](29_references.md#source-1639)) and JUPITER 36 °C in and 42 to 44 °C out ([1674, von St. Vieth, 2025](29_references.md#source-1674)), both E4.

Warm water is not free. HPE and the Leibniz Supercomputing Centre raised the inlet of a four-node Cray EX2500 test system from 25 to 40 °C. Under HPL, node power rose from 2,582 to 2,651 W (2.7 per cent, the book's arithmetic), performance fell 1.4 per cent and efficiency 4.0 per cent; HPCG efficiency fell 5.95 per cent; the drop is larger between 35 and 40 °C, nearest the 45 °C class ([1640, Wilde et al., 2024](29_references.md#source-1640)). The grade is E4 (four nodes, constant flow, an MI250X that is not a current accelerator): it shows a cost of warm water steepening towards 40 °C, not the cost at 45 °C for current parts, which was not found.

The return temperature decides what heat can be reused (Chapter 19, which tests T4). The one specified value is QCT's 65 °C maximum return (E3); it is not a measurement, and NVIDIA's 55 °C is a chip-level statement. At the two operating sites opened the outlet is lower: about 40 °C, or +44 °C in a CSC diagram, at LUMI ([1639, Robertsén, 2024](29_references.md#source-1639)) ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671)) and 42 to 44 °C at JUPITER ([1674, von St. Vieth, 2025](29_references.md#source-1674)), both E4. The heat leaves the rack between 40 and 65 °C depending on the system, not at one figure. The book's reading: the rack inlet sets the hours of mechanical cooling, and so refrigerant and electricity; whether evaporative water is needed on the hottest hours (Proposition 5); and the quality of the heat.

### Worked example: heat and coolant flow for a stated rack

*Illustrative. The case is a GB200 NVL72 in QCT's QoolRack design at an ambient of up to 35 °C, which gives 17 kW to air and 115 kW to liquid ([1626, QCT, 2025](29_references.md#source-1626)), the only split opened. QCT states no rack total: the 132 kW is the book's sum of the two, not a rated load. NVIDIA's own figure for rack consumption is approximately 120 kW ([1603, NVIDIA, n.d.](29_references.md#source-1603)).*

The heat balance is Q = ṁ · cp · ΔT. For water at 310 K, NIST gives cp 4.1792 kJ/(kg·K) and density 993.38 kg/m³ ([1643, NIST, n.d.](29_references.md#source-1643)), used for the whole loop as an approximation; for propylene glycol at 30 per cent and 40 °C, Dow gives 3.903 kJ/(kg·K) and 1,019.56 kg/m³ ([1644, Dow, 2019](29_references.md#source-1644)).

At a 10 K rise with water, ṁ = 115 kW ÷ (4.1792 kJ/(kg·K) × 10 K) = 2.752 kg/s, or 2.752 ÷ 0.99338 = 2.770 L/s = 166.2 L/min: 1.45 L/min per kW of heat to liquid (about 1.4 per kW of a 120 kW rack). At 20 K the flow halves: 83.1 L/min, 0.72 L/min per kW. The glycol mix needs 173.4 L/min at 10 K and 86.7 L/min at 20 K. OCP's target of 1.5 L/min per kW at a 10 K rise ([1622, Open Compute Project et al., 2023](29_references.md#source-1622)) agrees with the 1.45 to 1.51 computed here.

QCT states flow of up to 130 L/min per rack ([1626, QCT, 2025](29_references.md#source-1626)); at 115 kW that is a rise of 12.8 K for water and 13.3 K for the glycol mix, so a 45 °C inlet returns at about 58 °C, not at QCT's 65 °C maximum, and at 20 K that flow would carry about 180 kW: 130 L/min is a ceiling and not a design point. A press account of the GTC 2024 keynote (2 L/s, 25 °C in, a 20 K rise; E5) ([1625, Mann, 2024](29_references.md#source-1625)) would carry 166 kW, 38 per cent above the 120 kW rack. The book uses neither as a design value.

A liquid-cooled rack still sends heat to air: the 17 kW here, 13 per cent of the book's 132 kW, stays with the hall's air system. For the Vera Rubin NVL72 at MaxP, assuming all 227 kW goes to water (an upper bound, since the user guide lists air-cooled power supplies ([1611, NVIDIA, 2026](29_references.md#source-1611))), the flow is 328 L/min at 10 K and 164 L/min at 20 K; a 1 MW rack at 10 K would need about 1,445 L/min.

```yaml
worked_example: "Chapter 16, heat and coolant flow"
status: illustrative
rack:
  system: "GB200 NVL72, QCT QoolRack design case, ambient up to 35 degC"
  heat_to_liquid_kw: 115        # E3, source 1626
  heat_to_air_kw: 17            # E3, source 1626
  sum_kw: 132                   # the book's sum; QCT states no total
  nvidia_stated_rack_kw: 120    # E3, source 1603
fluids:
  water_310k: {cp_kj_per_kg_k: 4.1792, density_kg_per_m3: 993.38}    # NIST, source 1643
  pg30_40c: {cp_kj_per_kg_k: 3.903, density_kg_per_m3: 1019.56}      # Dow, source 1644
method: "m_dot = Q / (cp * dT); l_min = m_dot / density * 60000"
results:        # per kW of heat to liquid (115 kW)
  - {fluid: water, rise_k: 10, m_dot_kg_s: 2.752, l_min: 166.2, l_min_per_kw: 1.45}
  - {fluid: water, rise_k: 20, m_dot_kg_s: 1.376, l_min: 83.1, l_min_per_kw: 0.72}
  - {fluid: pg30, rise_k: 10, m_dot_kg_s: 2.946, l_min: 173.4, l_min_per_kw: 1.51}
  - {fluid: pg30, rise_k: 20, m_dot_kg_s: 1.473, l_min: 86.7, l_min_per_kw: 0.75}
checks:
  qct_flow_l_min: 130                  # a maximum, E3, source 1626
  rise_at_130_l_min_k: {water: 12.8, pg30: 13.3}
  keynote_flow_l_min: 120              # press account, E5, source 1625
  keynote_capacity_at_20_k_kw: 166.1
  keynote_rise_at_120_kw_k: 14.5
vera_rubin_case:
  assumption: "all 227 kW (MaxP, source 1610) goes to a water loop; an upper bound"
  water_l_min: {rise_10_k: 328.1, rise_20_k: 164.0}
```

## Proposition 5: water use depends on the heat-rejection design, the Union duty reports it at site level only, and no design comparison was found

Water usage effectiveness (WUE) is Chapter 19's concept and the reporting duties are Chapter 22's. As Union law at 2026-12-04, and as organisational implications and not legal advice, data centres of at least 500 kW report temperature set points, waste-heat utilisation and water usage (Directive (EU) 2023/1791, Article 12(1)) ([1669, European Union, 2023](29_references.md#source-1669)), annually, with total water input under EN 50600-4-9 and refrigerant types among the items (Delegated Regulation (EU) 2024/1364, Articles 1 and 3, Annex II) ([1668, European Commission, 2024](29_references.md#source-1668)).

Two points concern the hall. The Regulation asks for the average temperature of the heated fluid where it enters the heat exchanger at the computer-room boundary and the average intake-air setpoint, but not the coolant supply or rack return temperature; the hall should record those itself (the book's reading). And Regulation (EU) 2024/573, Annex IV point 7(d), prohibits placing on the market, from 1 January 2027, chillers above 12 kW containing fluorinated greenhouse gases with a GWP of 750, except where required for safety ([1670, European Union, 2024](29_references.md#source-1670)); the Official Journal text reads "with a GWP of 750", without the "or more" of other points, and the book reads 750 as the threshold. The Regulation does not name data centres; the link is inferred.

The evidence on water use is modelled or operator-reported, and no source opened compares two designs. LBNL models that United States data centres directly consumed about 66 billion litres in 2023 at a fleet-average site WUE just over 0.36 L/kWh, rising to 0.45 to 0.48 L/kWh after 2023, partly through hyperscale and colocation sites and the water consumption of liquid-cooled systems, and that indirect water for generation is nearly 800 billion litres, a national average of 4.52 L/kWh of electricity consumed by data centres, taken at power plants (E5, modelled, United States only); a low site WUE is not necessarily good, because air-cooled chillers use no water but more energy ([1635, Shehabi et al., 2024](29_references.md#source-1635)). Meta states that, depending on local conditions, its typical design is direct-to-chip, closed-loop, with dry coolers and no operational water use in cooling ([1681, Meta, 2025](29_references.md#source-1681)); JUPITER's operator lists up to 30 m³/h of river water, worst case, on very hot summer days beside free-cooling towers ([1674, von St. Vieth, 2025](29_references.md#source-1674)). These are statements of design, not a water comparison.

**The counter-position at its best.** Chasing zero site water moves the water elsewhere: if mechanical cooling raises electricity use and generation consumes more water per kWh than the site, the net may rise. The break-even share of extra electricity is the site's own WUE divided by the indirect factor. On LBNL's fleet averages, 0.36 ÷ 4.52 is about 8 per cent of IT energy, and its own totals (66 billion litres over about 126 TWh of IT energy at a PUE of 1.4) give 0.52 L/kWh and about 12 per cent (the book's arithmetic). Both averages include air-cooled and dry-cooled sites; for a site with documented evaporative use the threshold scales up with its WUE, and none is documented here. The 4.52 is a United States figure per kWh consumed by data centres, not the marginal consumption of an added chiller load, and a Union supplier's figure may differ by a large factor, so the break-even is indicative. The point is conceded as a warning about the metric: the Union duty reports site water, so a designer should also ask the electricity supplier for an indirect figure (the book's reading).

## Proposition 6: the electrical shell is bought on long lead times, and the distribution voltage inside it is unsettled

### Distribution

NVIDIA argues that 54 V distribution hits physical limits above 200 kW and would need up to 200 kg of copper busbar for a 1 MW rack ([1614, Blake et al., 2025](29_references.md#source-1614)); 1 MW is 18.5 kA at 54 V and 1.25 kA at 800 V (the book's arithmetic). Shelf ratings are about twice the rack load because of in-rack redundancy: eight 33 kW shelves, N+N, 264 kW against about 120 kW for the GB200 NVL72 ([1603, NVIDIA, n.d.](29_references.md#source-1603)), and four 110 kW shelves, 440 kW against a MaxP of 227 kW, for the DGX Vera Rubin NVL72 ([1611, NVIDIA, 2026](29_references.md#source-1611)). A shelf rating is not a facility feed; the guide gives two 100 A whips per shelf at 415 to 480 V AC ([1611, NVIDIA, 2026](29_references.md#source-1611)).

Two higher-voltage designs compete. Google proposes ±400 VDC with a sidecar and claims about 3 per cent better end-to-end efficiency ([1618, Iyengar & Huffman, 2025](29_references.md#source-1618)); NVIDIA proposes single-ended 800 VDC and claims up to 5 per cent against current 54 V systems, because bipolar designs need three-pole breakers that are not widely available ([1614, Blake et al., 2025](29_references.md#source-1614)) ([1647, Huntington & Tu, 2025](29_references.md#source-1647)). The baselines differ and neither states a method. The OCP Mt. Diablo specification (Microsoft, Meta, Google; effective 8 October 2026) defines a sidecar power rack with nominal ±400 VDC out and an option of differential 800 VDC ([1649, Microsoft, 2026](29_references.md#source-1649)). NVIDIA's October 2026 post reports that Visionbay's K-1 platform, built with future Vera Rubin deployments in mind, is designed to phase in 800 VDC, and gives no ship date for an 800 VDC rack ([1613, NVIDIA, 2026](29_references.md#source-1613)); no source opened documents one shipping. NVIDIA's 2027 date for full-scale 800 VDC production is *speculation*, a single-vendor roadmap, while OCP finds the designs incomplete and Mt. Diablo is nominally ±400 VDC.

### Lead times

*Table 16.3: Electrical and heat-rejection equipment lead times as of 2026-12-04. Analyst, consultancy and institutional-report figures are E5.*

| Item | Figure | Region and date | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Power transformers | 128 weeks average (10 weeks down on the quarter) | United States, Q2 2025 | E5 | ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)) | Analyst survey |
| Switchgear | 44 weeks | United States, Q2 2025 | E5 | ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)) | Analyst survey |
| Cables and transformers, grid scale | 2 to 3 years | European Union, 2025 | E5 | ([1660, Joint Research Centre, 2025](29_references.md#source-1660)) | Transmission items, not data-centre units |
| Large generators | About 100 to 105 weeks through 2025, 110 in 2026 | Americas, 2026 | E5 | ([1661, Linesight, 2026](29_references.md#source-1661)) | Consultancy survey |
| Generators and transformers | "Primary bottleneck"; generators over 100 weeks | Europe, 2026 | E5 | ([1662, Linesight, 2026](29_references.md#source-1662)) | No transformer figure in the text |
| Switchgear, UPS, STS, PDUs | Low 30s to 40 weeks by 2026 | Americas, 2026 | E5 | ([1661, Linesight, 2026](29_references.md#source-1661)) | Grouped figure |
| Air-cooled chillers | About 42 weeks through 2025, 36 to 40 in 2026 | Europe, 2026 | E5 | ([1662, Linesight, 2026](29_references.md#source-1662)) | No country detail |

The pattern is by class. Power transformers take 2.5 years (128 weeks) in the United States, and the Union's science service puts grid-scale cables and transformers at two to three years ([1660, Joint Research Centre, 2025](29_references.md#source-1660)); generators take about two years (100 to 110 weeks); standardised switchgear, UPS and chillers take 30 to 44 weeks ([1661, Linesight, 2026](29_references.md#source-1661)) ([1662, Linesight, 2026](29_references.md#source-1662)). No European item-level figure for data-hall transformers was found. T3 would fail if facilities were delivered faster than the replacement cycle of the chips they were built for. That needs two quantities, the service life or replacement interval of installed chips and the delivery time of a hall; no source opened gives either (Chapter 17 takes up delivery), so the chapter does not run the test, and Table 16.3 is component evidence on the connection side only. The one-year interval between vendor releases (shipments in 2024, 2025 and 2026, Table 16.1) is not a replacement cycle and, being annual, narrows the series' wording of chips replaced in quarters; it sizes the order risk, since equipment ordered at 128 weeks is installed beside products released after the order.

**The counter-position at its best.** Lead times are easing and standard designs shorten them: power-transformer lead times fell by 10 weeks in one quarter ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)), switchgear and chillers take 30 to 44 weeks, and the 800 VDC date rests on one vendor's roadmap. Conceded for standard items, as the table shows; it does not reach large transformers and generators, and in the book's reading the answer to an unsettled topology is a reserved path, not a bet.

## Proposition 7: no grid disturbance attributed to AI training swings was found, and documented large-load events have other causes

Two mechanisms are kept apart. The first is the swing of synchronous training, a property of the load. A preprint by Microsoft, OpenAI and NVIDIA staff reports power falling close to idle in the communication phase, swings that "can amount to tens or hundreds of megawatts" and energy between 0.2 and 3 Hz, close to resonant modes of turbine-generator shafts and long transmission lines (E4, a vendor-staff preprint with fleet data, on training and not inference) ([1654, Choukse et al., 2025](29_references.md#source-1654)). It states a risk, not a documented incident, and no incident attributed to training swings was found; that such swings will disturb grids is *speculation*, resting on the authors' risk analysis and not on an event.

The second is events documented at large computing loads, none attributed to training swings. NERC reviews a 230 kV fault on 10 July 2024 after which about 1,500 MW of data-centre load, disconnected on the customer side, was lost (E4) ([1655, NERC, 2025](29_references.md#source-1655)). PJM reports that on 22 July 2026 a 230 kV line in Northern Virginia was removed from service after a mechanical failure (Dominion's preliminary finding, relayed by PJM) and that data centres transferred to backup generation in two waves, 2,970 MW and 1,099 MW. The waves sum to 4,069 MW; PJM gives approximately 3,800 MW as the total and observed a fall in load of 3,779 MW, and the difference is not explained (E4, preliminary) ([1696, PJM, 2026](29_references.md#source-1696)). Oscillations are documented too: a 1 Hz forced oscillation in 2023 at a large Midwest data centre, produced by power electronics at the site (NERC white paper, E5) ([1621, NERC Large Loads Task Force, 2025](29_references.md#source-1621)), and one of about 23 Hz and 50 MW peak-to-peak in October 2024 from a cryptocurrency-mining load in ERCOT, which a phasor measurement unit reporting 30 frames per second showed as 7.5 Hz (a national-laboratory report, E5) ([1629, Chatterjee et al., 2026](29_references.md#source-1629)). NERC's Level 3 alert of 4 May 2026 names AI training among computational loads, records that entities generally lacked processes for their risks and asks planners for modelling data including ramp rates and UPS settings; it is not a Reliability Standard (E4) ([1646, NERC, 2026](29_references.md#source-1646)). These are United States events, the loads are not shown to be AI training, and the first two show a failure to ride through, not an oscillation. ENTSO-E's position of 22 December 2025 refers to a minimum set of common connection requirements for data centres as a basis for stakeholder engagement and national use ([1658, ENTSO-E, 2025](29_references.md#source-1658)); it is not a rule, and that it leads to ride-through and load-step data being requested of new European halls is *speculation*, since no decided European instrument was opened.

**The counter-position at its best.** Operators manage swings before they reach a grid. NVIDIA reports that energy-storage power shelves cut the peak demand an instrumented rack presented to the grid by 30 per cent in one Megatron training run (a GB200 rack fitted with the new shelf; E4) ([1653, Dimitrov et al., 2025](29_references.md#source-1653)), and Choukse et al. evaluate software, a firmware power floor and storage, with a simulated energy overhead of 10.5 per cent at a 90 per cent floor ([1654, Choukse et al., 2025](29_references.md#source-1654)). Conceded as far as products and incident evidence go: mitigation exists and no incident was found. It does not remove a grid operator's request for load-step data, and it has a cost (the energy overhead, and a lifetime counter that limits the GB200 feature).

## Proposition 8: climate sets the extremes, and the rack inlet decides how much mechanical cooling remains; the size of the Nordic advantage for liquid-cooled sites was not measured

The case for the advantage rests on documented sites. CSC reports for Kajaani, the site of LUMI, free cooling around the year and a free-cooling PUE below 1.05 for 2023, its boundary undefined (the same site's PUE with heat reuse was 1.31, Chapter 19; E4) ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671)); Green Mountain states a design PUE of 1.2 or below with fjord water at 8 °C (E4, marketing page) ([1676, Green Mountain, 2026](29_references.md#source-1676)); and Uptime notes that many new high-latitude facilities have PUEs of 1.3 or better, and 15 per cent of respondents report a PUE in that range (E5) ([1601, Uptime Institute, 2025](29_references.md#source-1601)).

Two findings limit it. Google's table lists Hamina in Finland, which cools with seawater ([1677, Google, 2026](29_references.md#source-1677)), at 1.09 to 1.10, against 1.07 to 1.08 for Eemshaven and 1.06 to 1.07 for Fredericia (E4, trailing twelve months) ([1679, Google, 2026](29_references.md#source-1679)); the PUE boundaries here differ, so the comparison shows only that fleet-average PUE does not separate the sites, and says nothing about water or liquid-cooled AI halls. And the design that Meta calls typical, depending on local conditions, direct-to-chip with closed-loop dry coolers ([1681, Meta, 2025](29_references.md#source-1681)), works wherever the coolant temperature allows (the book's reading): JUPITER at Jülich, not Nordic, uses free-cooling towers and one chiller (E4) ([1674, von St. Vieth, 2025](29_references.md#source-1674)).

The extremes, not the mean, set the design ambient, and the book counts them from SMHI's hourly measurements (E5, the book's own derivation; dry-bulb only). At Stockholm-Observatoriekullen over 2015 to 2025 the hottest hour was 34.0 °C (2022), hours above 25 °C ranged from 20 (2017) to 383 (2018) and hours above 30 °C were at most 46 ([1666, SMHI, 2026](29_references.md#source-1666)). At Luleå-Kallax the hottest hour was 31.4 °C (2025) and hours above 20 °C ranged from 58 to 538 ([1667, SMHI, 2026](29_references.md#source-1667)). Two hot summers make no trend. The limits are one station each (an airport at Luleå), no wet-bulb data and no warm-climate station.

A dry cooler delivers water only above outdoor air by its approach temperature, which no primary source opened gives. With a 32 °C rack inlet, as at LUMI, Stockholm's hottest hour of 34.0 °C lies above it before any approach, and Luleå's 31.4 °C leaves no margin. With a 45 °C rack inlet and a CDU approach of 3 K (Project Deschutes, E4) ([1631, Kabbani, 2025](29_references.md#source-1631)), the facility-water supply would be about 42 °C, 8 K above Stockholm's hottest hour (45 − 3 − 34.0) before the dry-cooler approach. These are bounds and not results. How they compare with warmer European sites is untested, so the book does not say whether climate or inlet class matters more.

**The counter-position at its best.** A cold climate lowers the hours of mechanical cooling, and a few extreme hours do not remove the saving. That is conceded for halls that use outside air and for the mean of the year. Whether the saving shrinks for liquid-cooled halls with a warm inlet is not shown: the Hamina comparison is air-side PUE, and no warm-climate series was computed.

## What this means

*This section draws the book's own conclusions from the eight propositions.*

A hall for several generations cannot be specified by one rack density. It needs an envelope of classes: air at about 41 kW and 6,400 cfm, a hybrid class at the rating of its liquid-to-air unit, direct liquid to about 250 kW and, as a reservation only, a route to one megawatt with no equipment. That class D will be needed is *speculation*: it rests on announcements by NVIDIA, Google and a three-operator specification, and no product ships. The strongest counter-position is that operators build halls per generation, or modular halls, rather than reserve routes for products that have not shipped, since oversized feeds, pipes and floors strand capital. No cost per kW or stranded-capital figure was found, so the trade-off is not priced. The book's reading, untested, is that a hall which cannot be rebuilt per generation, such as one under a long colocation contract, should reserve the route once it has priced it per kW (practical guide, step 2). The decision of highest leverage is the rack inlet class and not the cooling technology: it fixes the hours of mechanical cooling, evaporative water, refrigerant plant and the quality of heat, and should be set against the warmest class the hardware supports. The schedule risk is the electrical shell: power transformers take about 2.5 years in the United States, grid-scale cables and transformers two to three in the Union, and generators about two, and orders are placed against generations *expected* to arrive after the order at the roughly annual cadence of Table 16.1.

For the thesis, T3 is open here: the lead times of connection-side components are consistent with it (Table 16.3) and the vendor cadence of Table 16.1 is annual, not quarterly, but its test compares a hall's delivery time with the replacement cycle of its chips, and no source opened gives either (Chapter 17 takes up delivery). T0 is consistent with vendors specifying the rack by power and coolant, at a binding constraint at L4 and L5, but not measured (Chapter 26 judges). T4 is open here. The chapter records rack outlet temperatures of 40 to 44 °C at two operating sites (LUMI, JUPITER) and a specified maximum return of 65 °C (QCT, E3), beside NVIDIA's chip-exit 55 °C (blog, E4); it has no evidence on T4's falsifiers, heat reuse at scale outside areas with a heat network and reuse changing a hall's own electricity demand, and leaves the test to Chapter 19.

### Practical guide: a rack-density and cooling-readiness check

**Purpose.** Decide, before a hall is designed or a colocation contract signed, which rack classes the hall must host over its life, and record the answer so that it can be re-run when a generation turns.

**Roles.** The facility architect owns the check; the hardware demand owner supplies the hardware profile; mechanical and electrical engineers supply plant limits; the reporting lead maps the duties; procurement writes the results into the tender.

**Steps.**

1. List the hardware generations expected in the hall's life: the one shipping today and the next two announced, each rack figure at its maximum profile with its cooling mode and status.
2. Fix the rack classes. Defaults: A, air, 41 kW and 6,400 cfm per rack, so that the vendor-supported four-H100 rack of 40.8 kW at 157 cfm per kW fits, nodes per rack equal to 41 kW divided by the node maximum, rounded down (four H100 nodes, two B200 nodes), and a check that the hall delivers the airflow; B, liquid-to-air, the rating of the unit chosen (QCT's stand-alone unit: 75 kW, E3); C, direct liquid, 250 kW; D, a reserved route to 1 MW, no equipment, approved only after pipe, floor and busbar reservations have been priced per kW (no cost was found).
3. Size the electrical feed per class from the cord and breaker ratings of the product ordered (two 100 A whips per shelf for the Vera Rubin NVL72), not from shelf capacity. Keep the in-rack bus at 54 V DC, reserve conduit and floor space for a ±400 VDC sidecar or 800 VDC row power, and obtain the ride-through and load-step data a grid operator may require.
4. Choose the rack inlet and the facility-water supply as two values. Default: the highest rack inlet the hardware supports (45 °C for the Vera Rubin NVL72), a facility-water supply lower by the CDU approach (3 K in the Deschutes case), dry cooling at that supply and a separate loop for cooler classes. Size pipes and CDUs for 1.5 L/min per kW of heat to liquid (a 10 K rise), and for 0.75 L/min per kW only where the hardware permits 20 K. Take the air-side share from the product's documents; case values are 12.9 per cent of QCT's rack sum (17 of 132 kW at an ambient of up to 35 °C), and 15 per cent planned by CoreWeave in April 2025 for its GB200 clusters without a boundary; for the Vera Rubin NVL72 it is not documented.
5. Test the climate with local hourly data: take the hottest hour of at least ten years as the design ambient, count the hours above the facility-water supply less the dry-cooler approach, and record the approach and its source. Do not use a mean.
6. Settle water and refrigerant. Default: closed loop with dry coolers; if evaporative top-up stays, size the source for the worst case and meter total water input as the Delegated Regulation requires. Keep a refrigerant register and check any chiller above 12 kW against Regulation (EU) 2024/573, Annex IV point 7.
7. Check structure (the Vera Rubin NVL72 weighs roughly 4,000 lb, about 1.8 tonnes, E3 ([1612, Bhargava et al., 2026](29_references.md#source-1612))) and order or reserve long-lead items above 44 weeks at design freeze, with the date by which each must be ordered to meet the opening.
8. Map the record to Directive (EU) 2023/1791, Article 12, and Delegated Regulation (EU) 2024/1364, Annexes I and II, adding coolant supply and rack return temperatures, and re-run the check at each new rack-scale generation and at least every twelve months.

**Artefact.** A site-readiness record under version control. The values are defaults or assumptions and must be adapted.

```yaml
record: SRD-NR-1601
status: illustrative
subject: "candidate hall, design envelope for three hardware generations"
reviewed: 2026-12-04
review_trigger: "each new rack-scale generation, or 12 months"
selected_class: A               # the book's reading for Nordvik, not a decision
rack_classes:
  - {id: A, cooling: air, max_kw: 41, airflow_cfm: 6400, rule: "nodes per rack = floor(41 / node max kW); 157 cfm per kW, the DGX H100 SuperPOD design minimum"}
  - {id: B, cooling: liquid_to_air, max_kw: 75, rule: "rating of the unit selected; QCT stand-alone 75 kW, E3"}
  - {id: C, cooling: direct_liquid, max_kw: 250, rule: "MGX 1.2 ceiling; VR NVL72 MaxP 227 kW"}
  - {id: D, cooling: reserved_route, max_kw: 1000, price_per_kw: pending, rule: "space, structure, pipes, busbar; announced, not shipping"}
power:
  feed_basis: "cord and breaker ratings of the product ordered; no multiplier"
  feed_kw_per_rack: pending     # from the product's user guide
  in_rack_bus_v_dc: 54
  reserved_paths: ["+/-400 VDC sidecar", "800 VDC row power"]
  ride_through_data: pending    # a transmission system operator may ask
  load_step_mitigation: [firmware_floor, rack_storage]
cooling:
  rack_inlet_c: 45
  cdu_approach_k: 3             # Project Deschutes, E4; replace with the CDU datasheet
  facility_water_supply_c: 42   # rack inlet less CDU approach
  rise_k: 10
  flow_l_min_per_kw_liquid: 1.5
  air_share_of_rack: pending    # product documents; case values 0.129 (QCT, of 132 kW), 0.15 (CoreWeave, no boundary)
  design_ambient_c: pending     # hottest hour in at least 10 years of local hourly data
  dry_cooler_approach_k: pending  # vendor datasheet value
water_and_refrigerant:
  default: closed_loop_dry_cooling
  w_in_metering: "EN 50600-4-9"
  refrigerant_register: true
  chiller_check: "Regulation (EU) 2024/573 Annex IV point 7, from 2027-01-01"
structure:
  rack_mass_kg_max: 1814        # 4,000 lb, Vera Rubin NVL72, source 1612
  floor_load_kg_m2: pending
long_lead:
  - {item: power_transformer, weeks: 128, basis: "US, Q2 2025, E5"}
  - {item: generator, weeks: 110, basis: "Americas, 2026, E5"}
  - {item: switchgear, weeks: 44, basis: "US, Q2 2025, E5"}
reporting: ["Directive (EU) 2023/1791 Art. 12", "Delegated Regulation (EU) 2024/1364 Annexes I and II"]
```

**Definition of done.** The record exists, every `pending` value has an owner and a date, each class traces to a generation in step 1, long-lead dates are in the programme plan, reporting fields map to a data source and the review trigger is in the architecture calendar.

### Across the usage modes

The modes are the demand side; the table is the book's reading, not evidence of rack counts, except Uptime's finding that inference matches training as a driver of dense racks ([1602, Uptime Institute, 2026](29_references.md#source-1602)).

| Mode | How demand reaches the facility | Consequence for rack class (the book's reading) |
|---|---|---|
| Mode 0 Ambient AI | Through providers' services; the buyer sees no rack | A contract question: ask which rack class and cooling mode the provider uses |
| Mode 1 Conversational assistants | Interactive W2 Prefill and W3 Decode at volume | Eight-GPU air-cooled nodes or rack-scale systems, chosen by the provider |
| Mode 2 Embedded workplace assistants | Steady, working-hours load | As Mode 1; the load shape matters for the electrical feed |
| Mode 3 Agentic work tools | Longer sessions with more tokens per task | Sustained rather than bursty load; cooling sized for continuous heat |
| Mode 4 Built AI applications | The organisation chooses hardware and sourcing | The mode in which the readiness check applies directly |
| Mode 5 Autonomous production agents | Continuous, scheduled and event-driven load | Little idle time for maintenance; plan redundancy in cooling and power |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

Nordvik Region has no data centre of its own and runs most work on a regional shared-services platform and a public cloud contract. If it considers its candidate site it runs SRD-NR-1601 first. Its demand is mixed and modest (mostly W2 Prefill and W3 Decode at interactive latency, with W4 Retrieve and embed, W5 Perceive at the edge and little W1 Train), so the likely outcome of step 2 is class A with a reserved route, the book's reading and not a decision. In the book's reading, the facility-water supply chosen in step 4 decides whether a heat pump is needed for the district-heating network near the site; Chapter 25 sets distance and temperature. The heaviest work uses a national or EuroHPC allocation, so the rack, coolant and load-swing questions fall on the host.

Hansa Mutual uses colocation space in Germany for a fixed-size inference estate, commercial cloud inside the Union for its claims and underwriting assistants, and a research cluster for training. For the colocation estate the check becomes a contract schedule: SRD-HM-1601 records the rack class and cooling mode at delivery, the upgrade path to the next generation, the provider's rack inlet and facility-water supply and the data the provider reports under Article 12 of the Energy Efficiency Directive, including water usage and temperatures, obtained by contract. The research cluster runs synchronous training, whose load swings are a described risk (Proposition 7) and not a documented incident, so its host should state ride-through and smoothing arrangements, within Hansa's DORA third-party risk process (Chapter 22). German statutes were not opened; numbers are set in Chapters 24 and 25.

## Summary

This chapter concerned **L4 Facility** and **L5 Energy**, where T0 expects the binding constraint of leading deployments to sit, and tested T3, buildings are slower than chips. Between a surveyed typical rack of 7.8 to 11 kW and rack-scale systems specified at 120 to 227 kW (GB200 NVL72 shipped 2024, GB300 NVL72 2025, Vera Rubin NVL72 in production with no delivery count) lies a factor of 11 to 29, a distance between the installed base and the leading edge; the closest matched AI step, across different boundaries, is about 2.9, most of it GPUs per rack and not chip power. Megawatt racks are announced, not shipping.

Air has a practical ceiling of about 41 kW and 6,400 cfm per rack for a vendor-validated design, conceded for the installed base and eight-GPU nodes but not for rack-scale parts. The rack inlet temperature, 45 °C for the newest rack, couples cooling energy, evaporative water and the quality of heat, at a measured cost in one test on a chip that is not current. Union reporting covers site water, and no source compares two designs on water.

The 2027 date for 800 VDC is *speculation*, a single-vendor roadmap. No grid disturbance attributed to synchronous training swings was found; the documented events are losses of data-centre load after faults and oscillations traced to site controls or a mining load, all in the United States. Power transformers take about 2.5 years in the United States and generators about two. Whether the Nordic advantage is smaller or larger for liquid-cooled sites was not measured.

For the thesis, T3 is open: component lead times are consistent with it and the vendor cadence is annual, not quarterly, but its test needs a chip's replacement cycle and a hall's delivery time, and the chapter found neither. T0 is consistent with the evidence and not measured. T4 is open here: the chapter has rack outlet temperatures (40 to 44 °C at two operating sites, a 65 °C specified maximum return) and no evidence on heat reuse at scale outside heat-network areas or on reuse changing a hall's electricity demand; Chapter 19 tests it. A hall for several generations needs a stated envelope of rack classes up to about 250 kW, a reserved route to one megawatt once priced, and early orders for long-lead equipment; the cost of that envelope was not found. Chapter 17 takes up the sequence from decision to first token.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
3. **Uptime Institute (2026).** *Uptime Institute Global Data Center Survey 2026* (UII Keynote Report 209, July 2026). Uptime Institute. ([1602, Uptime Institute, 2026](29_references.md#source-1602))
4. **NVIDIA.** *Hardware, NVIDIA DGX GB Rack Scale Systems User Guide.* NVIDIA Corporation. ([1603, NVIDIA, n.d.](29_references.md#source-1603))
5. **NVIDIA.** *FAQ, NVIDIA Mission Control Software Administration Guide (version 2.3.0).* NVIDIA Corporation. ([1609, NVIDIA, n.d.](29_references.md#source-1609))
6. **NVIDIA (2026).** *NVIDIA Vera Rubin Datasheet.* NVIDIA Corporation. ([1610, NVIDIA, 2026](29_references.md#source-1610))
7. **Bhargava, R., Allison, T. and Petty, H. (2026).** *NVIDIA Vera Rubin POD: Seven Chips, Five Rack-Scale Systems, One AI Supercomputer.* NVIDIA Technical Blog, 16 March 2026. ([1612, Bhargava et al., 2026](29_references.md#source-1612))
8. **Pitts, S. (2026).** *From Training to Production, NVIDIA and CoreWeave Close the Loop on Agentic AI.* NVIDIA Blog, 30 September 2026. ([1698, Pitts, 2026](29_references.md#source-1698))
9. **NVIDIA (2026).** *NVIDIA and Oracle Expand NVIDIA Vera Rubin to Multi-Gigawatt Scale and Bring NVIDIA Vera CPU to Oracle Cloud Infrastructure.* Press release, 27 October 2026. ([1699, NVIDIA, 2026](29_references.md#source-1699))
10. **NVIDIA (2026).** *NVIDIA Vera Rubin Ramps Into Full Production to Power Agentic AI Factories Worldwide.* NVIDIA Newsroom, 31 May 2026. ([1697, NVIDIA, 2026](29_references.md#source-1697))
11. **NVIDIA.** *Introduction to NVIDIA DGX A100 System, NVIDIA DGX A100 User Guide.* NVIDIA Corporation. ([1691, NVIDIA, n.d.](29_references.md#source-1691))
12. **NVIDIA.** *Introduction to NVIDIA DGX H100/H200 Systems, NVIDIA DGX H100/H200 User Guide.* NVIDIA Corporation. ([1604, NVIDIA, n.d.](29_references.md#source-1604))
13. **NVIDIA.** *Introduction to NVIDIA DGX B200 Systems, NVIDIA DGX B200 User Guide.* NVIDIA Corporation. ([1605, NVIDIA, n.d.](29_references.md#source-1605))
14. **NVIDIA.** *Introduction to NVIDIA DGX B300 System, NVIDIA DGX B300 User Guide.* NVIDIA Corporation. ([1606, NVIDIA, n.d.](29_references.md#source-1606))
15. **NVIDIA (2023).** *NVIDIA DGX SuperPOD: Data Center Design Featuring NVIDIA DGX H100 Systems, Planning a Data Center Deployment.* NVIDIA Corporation. ([1641, NVIDIA, 2023](29_references.md#source-1641))
16. **NVIDIA (2026).** *OCP Global Summit: Amid Ecosystem Adoption, NVIDIA Opens Vera Rubin Architecture to Help Scale AI Factories Worldwide.* NVIDIA Blog, 12 October 2026. ([1613, NVIDIA, 2026](29_references.md#source-1613))
17. **AMD (2026).** *AAI 2026: AMD Delivers Full-Stack Compute for the Agentic AI Era.* Press release, 23 July 2026. AMD. ([1617, AMD, 2026](29_references.md#source-1617))
18. **AMD (2026).** *AMD Launches Helios: The Highest Performing Rackscale AI Infrastructure Solution.* AMD Blog, 23 July 2026. ([1682, AMD, 2026](29_references.md#source-1682))
19. **Lockwood, G. K. (2026).** *GTC 2026 recap.* Glenn K. Lockwood's blog, March 2026. ([1695, Lockwood, 2026](29_references.md#source-1695))
20. **Iyengar, M. & Huffman, A. (2025).** *Enabling 1 MW IT racks and liquid cooling at OCP EMEA Summit.* Google Cloud Blog, 29 April 2025. ([1618, Iyengar & Huffman, 2025](29_references.md#source-1618))
21. **Microsoft, Meta and Google (2026).** *Mt. Diablo Disaggregated Power Rack Specification, version 1.0.0, Base Specification, effective 8 October 2026.* Open Compute Project. ([1649, Microsoft, 2026](29_references.md#source-1649))
22. **Blake, M., Hsu, M., Goldwasser, I., Petty, H. and Huntington, J. (2025).** *NVIDIA 800 VDC Architecture Will Power the Next Generation of AI Factories.* NVIDIA Technical Blog, 20 May 2025 (updated 31 July 2025). ([1614, Blake et al., 2025](29_references.md#source-1614))
23. **Grossner, C., Kelly, J. and Ball, Z. (2026).** *Realizing the OCP Open Data Center Ecosystem Vision.* Open Compute Project Foundation, 12 October 2026. ([1620, Grossner et al., 2026](29_references.md#source-1620))
24. **EUDCA and Pb7 Research (2026).** *State of European Data Centres 2026.* European Data Centre Association. ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683))
25. **NVIDIA.** *NVIDIA Tesla V100 GPU Accelerator* (datasheet). NVIDIA Corporation. ([1690, NVIDIA, n.d.](29_references.md#source-1690))
26. **NVIDIA.** *NVIDIA A100 Tensor Core GPU* (product page). NVIDIA Corporation. ([1688, NVIDIA, n.d.](29_references.md#source-1688))
27. **NVIDIA.** *NVIDIA H100 Tensor Core GPU* (product page). NVIDIA Corporation. ([1689, NVIDIA, n.d.](29_references.md#source-1689))
28. **NVIDIA.** *NVIDIA Blackwell Datasheet.* NVIDIA Corporation. ([1607, NVIDIA, n.d.](29_references.md#source-1607))
29. **NVIDIA.** *NVIDIA Blackwell Ultra Datasheet.* NVIDIA Corporation. ([1608, NVIDIA, n.d.](29_references.md#source-1608))
30. **AMD.** *AMD Instinct MI355X GPUs* (product page and specifications). AMD. ([1615, AMD, n.d.](29_references.md#source-1615))
31. **AMD (2026).** *AMD Helios Rackscale Solution Powered by AMD Instinct MI455X GPUs* (data centre solutions brochure). AMD. ([1616, AMD, 2026](29_references.md#source-1616))
32. **NVIDIA (2024).** *NVIDIA Contributes NVIDIA GB200 NVL72 Designs to Open Compute Project.* NVIDIA Technical Blog, 15 October 2024. ([1692, NVIDIA, 2024](29_references.md#source-1692))
33. **The Register (2026).** *Nvidia embraces optical scale-up as copper reaches limits.* The Register, 5 April 2026. ([1693, The Register, 2026](29_references.md#source-1693))
34. **Dell'Oro Group (2026).** *Inside OCP Global Summit 2026: Cold Plates, 800 Vdc Sidecars, and a Buildout at Full Steam.* Dell'Oro Group. ([1694, Dell'Oro Group, 2026](29_references.md#source-1694))
35. **AMD (2025).** *AMD "Helios": Advancing Openness in AI Infrastructure Built on Meta's 2025 OCP Open Rack for AI Design.* AMD Blog, 14 October 2025. ([1637, AMD, 2025](29_references.md#source-1637))
36. **ASHRAE Technical Committee 9.9 (2021).** *Emergence and Expansion of Liquid Cooling in Mainstream Data Centers (white paper).* ASHRAE. ([1619, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1619))
37. **QCT (2025).** *QCT QoolRack Stand-alone: Advanced Liquid Cooling for NVIDIA GB200 NVL72 Systems.* Quanta Cloud Technology (QCT). ([1626, QCT, 2025](29_references.md#source-1626))
38. **CoreWeave (2025).** *Why You Need Liquid Cooling for AI Performance at Scale.* CoreWeave, blog. ([1687, CoreWeave, 2025](29_references.md#source-1687))
39. **Microsoft (2024).** *Liquid cooling heat exchanger units: Transforming air-cooled datacenters for AI workloads (infographic).* Microsoft Datacenters. ([1632, Microsoft, 2024](29_references.md#source-1632))
40. **Open Compute Project, George, J., Fernandes, J., Cacho Alonso, J. C. and others (2023).** *Evaluating the Limits of Door Heat Exchanger Solutions Optimized for Open Rack V3.* Open Compute Project Foundation. ([1623, Open Compute Project et al., 2023](29_references.md#source-1623))
41. **Open Compute Project, Brink, R. (Promersion), Gullbrand, J. (Intel) and others (2023).** *Immersion Requirements Rev 2.0, first amended, Revision 2.10.* Open Compute Project Foundation. ([1645, Open Compute Project et al., 2023](29_references.md#source-1645))
42. **Uptime Institute (2024).** *Uptime Institute 2024 Cooling Systems Survey: Direct Liquid Cooling Results (May 2024).* Uptime Institute. ([1638, Uptime Institute, 2024](29_references.md#source-1638))
43. **Uptime Institute (2025).** *Uptime Institute Global Data Center Survey 2025* (UII Keynote Report 180, July 2025). Uptime Institute. ([1601, Uptime Institute, 2025](29_references.md#source-1601))
44. **Padilla, J. (2025).** *Evolution of Google's IT Liquid Cooling: From Prototype to 1GW Scale and Beyond.* Hot Chips 2025 tutorial slides (presented at ITherm 2025, Dallas). ([1630, Padilla, 2025](29_references.md#source-1630))
45. **Parker, J. (2026).** *Hotter Than a Hot Tub: The 45°C Breakthrough to Cool AI's Biggest Machines.* NVIDIA Blog, 21 June 2026. ([1624, Parker, 2026](29_references.md#source-1624))
46. **Robertsén, F. (2024).** *Sustainability in HPC, a look at LUMI.* CSC / LUMI consortium, presentation (Brookhaven National Laboratory ModSim 2024 workshop). ([1639, Robertsén, 2024](29_references.md#source-1639))
47. **von St. Vieth, B. (2025).** *JUPITER: State of Matters.* Jülich Supercomputing Centre, presentation at the HPC User Forum, October 2025. ([1674, von St. Vieth, 2025](29_references.md#source-1674))
48. **Wilde, T., Ott, M., Guyan, P. and Martin, S. (2024).** *First analysis on cooling temperature impacts on MI250X exascale nodes (HPE Cray EX235A).* Cray User Group (CUG) 2024, HPE and Leibniz Supercomputing Centre (LRZ). ([1640, Wilde et al., 2024](29_references.md#source-1640))
49. **Kerttula, M. & Heiskanen, E. (2024).** *World-Class Sustainability with Heat Re-Use in LUMI EuroHPC Data Centre.* CSC, presentation at the seminar of the project Konesalien hukkalämmöt hyödyksi, Kajaani University of Applied Sciences, 13 March 2024. ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671))
50. **National Institute of Standards and Technology.** *Isobaric Properties for Water, NIST Chemistry WebBook, SRD 69.* NIST. ([1643, NIST, n.d.](29_references.md#source-1643))
51. **Dow (2019).** *DOWFROST Heat Transfer Fluid, Technical Data Sheet (Form No. 180-01314-1019).* The Dow Chemical Company. ([1644, Dow, 2019](29_references.md#source-1644))
52. **Open Compute Project, OAI Cooling workstream (Chen, C., Trieu, D., Shah, T. and others) (2023).** *OCP OAI System Liquid Cooling Guidelines.* Open Compute Project Foundation. ([1622, Open Compute Project et al., 2023](29_references.md#source-1622))
53. **Mann, T. (2024).** *One rack. 120kW of compute. Taking a closer look at Nvidia's DGX GB200 NVL72 beast.* The Register, 21 March 2024. ([1625, Mann, 2024](29_references.md#source-1625))
54. **NVIDIA (2026).** *NVIDIA DGX VR NVL72 User Guide* (5 November 2026). NVIDIA Corporation. ([1611, NVIDIA, 2026](29_references.md#source-1611))
55. **European Parliament and Council of the European Union (2023).** *Directive (EU) 2023/1791 of 13 September 2023 on energy efficiency and amending Regulation (EU) 2023/955 (recast).* Official Journal of the European Union, L 231, 20.9.2023. ([1669, European Union, 2023](29_references.md#source-1669))
56. **European Commission (2024).** *Commission Delegated Regulation (EU) 2024/1364 of 14 March 2024 on the first phase of the establishment of a common Union rating scheme for data centres.* Official Journal of the European Union, L series, 17.5.2024. ([1668, European Commission, 2024](29_references.md#source-1668))
57. **European Parliament and Council of the European Union (2024).** *Regulation (EU) 2024/573 of 7 February 2024 on fluorinated greenhouse gases.* Official Journal of the European Union, L series, 20.2.2024. ([1670, European Union, 2024](29_references.md#source-1670))
58. **Shehabi, A., Smith, S., Hubbard, A., Newkirk, A., Lei, N., Siddik, M. A. B., Holecek, B., Koomey, J., Masanet, E. and Sartor, D. (2024).** *2024 United States Data Center Energy Usage Report (LBNL-2001637).* Lawrence Berkeley National Laboratory. ([1635, Shehabi et al., 2024](29_references.md#source-1635))
59. **Meta (2025).** *Advancing Water Stewardship in Our Data Center Communities.* Meta Newsroom, 17 December 2025. ([1681, Meta, 2025](29_references.md#source-1681))
60. **Huntington, J. & Tu, M. (2025).** *800 VDC Architecture for Next-Generation AI Infrastructure.* NVIDIA white paper (PDF metadata creation date 9 October 2025; the document carries no printed date). ([1647, Huntington & Tu, 2025](29_references.md#source-1647))
61. **Wood Mackenzie (2025).** *Mind the gap: tackling supply-chain challenges in the electric T&D sector.* Wood Mackenzie, 15 October 2025. ([1659, Wood Mackenzie, 2025](29_references.md#source-1659))
62. **Joint Research Centre (2025).** *Clean Energy Technology Observatory: Electricity Grids in the European Union, 2025 Status Report on Technology Development, Trends, Value Chains and Markets.* Publications Office of the European Union, Luxembourg, JRC144103, doi:10.2760/7561135. ([1660, Joint Research Centre, 2025](29_references.md#source-1660))
63. **Linesight (2026).** *Supply chain, Industry trends and supply chain dynamics 2026: Americas.* Linesight (Q2 2026 survey; URL path 'cmi-2026-june'). ([1661, Linesight, 2026](29_references.md#source-1661))
64. **Linesight (2026).** *Supply chain, Industry trends and supply chain dynamics 2026: Europe.* Linesight (Q2 2026 survey; URL path 'cmi-2026-june'). ([1662, Linesight, 2026](29_references.md#source-1662))
65. **Choukse, E. et al. (2025).** *Power Stabilization for AI Training Datacenters.* arXiv:2508.14318v2 [cs.AR], 21 August 2025 (authors from Microsoft, OpenAI and NVIDIA). ([1654, Choukse et al., 2025](29_references.md#source-1654))
66. **NERC (2025).** *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions.* NERC (PDF creation date 8 January 2025). ([1655, NERC, 2025](29_references.md#source-1655))
67. **PJM (2026).** *PJM, Dominion Review Large Load Transfer Event.* PJM Inside Lines, 11 August 2026. ([1696, PJM, 2026](29_references.md#source-1696))
68. **NERC Large Loads Task Force (2025).** *Characteristics and Risks of Emerging Large Loads (white paper, July 2025).* North American Electric Reliability Corporation. ([1621, NERC Large Loads Task Force, 2025](29_references.md#source-1621))
69. **Chatterjee, K., Follum, J., Varghese, A., Biswas, S., Farantatos, E. and Zhu, L. (2026).** *Measurement Adequacy for Monitoring Data Center Oscillations (PNNL-39191, April 2026).* Pacific Northwest National Laboratory, published through NASPI. ([1629, Chatterjee et al., 2026](29_references.md#source-1629))
70. **NERC (2026).** *Essential Action to Industry: Computational Load Modeling, Studies, Instrumentation, Commissioning, Operations, Protection, and Control (Level 3 Alert, initial distribution 4 May 2026).* North American Electric Reliability Corporation. ([1646, NERC, 2026](29_references.md#source-1646))
71. **ENTSO-E (2025).** *ENTSO-E position on the need for national connection requirements to ensure EU power system stability.* ENTSO-E, 22 December 2025. ([1658, ENTSO-E, 2025](29_references.md#source-1658))
72. **Dimitrov, R., Petty, H., Srivastava, N. and Blake, M. (2025).** *How New GB300 NVL72 Features Provide Steady Power for AI.* NVIDIA Technical Blog, 28 July 2025 (updated 27 August 2025). ([1653, Dimitrov et al., 2025](29_references.md#source-1653))
73. **Green Mountain (2026).** *Cooling.* Green Mountain AS, Technology pages. ([1676, Green Mountain, 2026](29_references.md#source-1676))
74. **Google (2026).** *Hamina, Finland.* Google Data Centers, location page. ([1677, Google, 2026](29_references.md#source-1677))
75. **Google (2026).** *Data center efficiency: power usage effectiveness.* Google Data Centers. ([1679, Google, 2026](29_references.md#source-1679))
76. **SMHI (2026).** *Lufttemperatur, Stockholm-Observatoriekullen A (station 98230), hourly corrected archive 1996-10-01 to 2026.* Swedish Meteorological and Hydrological Institute, open data. ([1666, SMHI, 2026](29_references.md#source-1666))
77. **SMHI (2026).** *Lufttemperatur, Luleå-Kallax Flygplats (station 162860), corrected archive 1945 to 2026.* Swedish Meteorological and Hydrological Institute, open data. ([1667, SMHI, 2026](29_references.md#source-1667))
78. **Kabbani, H. (2025).** *Project Deschutes: A 2MW CDU.* Invited presentation, ARPA-E COOLERCHIPS meeting, St Louis, 20 to 21 November 2025. ([1631, Kabbani, 2025](29_references.md#source-1631))
