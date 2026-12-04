# Power and cooling: from air to liquid {#power-and-cooling}

A hall that houses AI hardware is limited by what its electrical and cooling systems can deliver to one rack, and between the typical rack of the installed base and the rack-scale systems that began shipping in 2024 that limit moved by an order of magnitude. This chapter concerns **L4 Facility** and **L5 Energy**, where the thesis (T0) expects the binding constraint of leading deployments to sit at present. It tests T3, buildings are slower than chips, by asking what a facility designer must assume about rack power, coolant temperature and electrical equipment when several chip generations will pass through one hall, and it touches T4 where heat leaves the rack (Chapter 19). The token ledger enters only at its boundary: joules per token at the wall include the cooling and conversion losses described here (Chapters 2 and 15). Every figure carries an evidence grade, E1 to E5, and every statement about the future carries one of the three labels, *observable*, *expected* or *speculation*, of *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)).

*Research question: How far has rack power risen, what does each step of cooling and power distribution cost in temperature, water and lead time, and what does that leave for the facility designer who must serve several chip generations?*

*Answer in brief: Rack power has risen by roughly one order of magnitude, from a surveyed typical rack of 7.8 to 11 kW to 120 to 227 kW for rack-scale systems shipped from 2024 to 2026, because chips draw more and the scale-up domain is kept inside one rack; megawatt racks are announced, not shipping. Air stays adequate for the installed base and for eight-GPU nodes of 10 to 15 kW, not for rack-scale parts. The coolant supply class, more than the climate, decides water use and the quality of heat, and the Nordic advantage is smaller for liquid-cooled and hyperscale sites than is assumed. Large transformers take two to three years, longer than a chip generation. A hall for several generations needs a stated envelope of rack classes up to about 250 kW and a reserved route to one megawatt.*

![Temperatures from chip to outdoor air, with the heat-reuse branch](images/diagram_16_power_cooling.png)

*Figure 16.1: The temperature budget between chip and air. Case limit: ASHRAE TC 9.9 (2021). Rack outlet: NVIDIA's roughly 55 °C to QCT's 65 °C maximum. Facility water: LUMI's 32 °C to the 45 °C class of the Vera Rubin NVL72. Approach: Google's Project Deschutes CDU. Hottest hour: SMHI, Stockholm-Observatoriekullen, 2015 to 2025. 80 °C: LUMI's heat network.*

### How to read the figures

A chip figure is a configurable ceiling (thermal design power, TDP, or typical board power, TBP), not measured draw. A node or rack figure is a maximum or designed power at the vendor's stated boundary, and a shelf rating is installed capacity with redundancy, not load. The evidence is mostly vendor documentation (E3) and operator statements (E4); independent measurement of rack power in service is almost absent from the sources opened, which is itself a finding. The series' treatment of data centres in Europe is in *AI Environment*, Chapter 18 ([14, Nordqvist, 2026](29_references.md#source-14)); the grid connection (Chapter 17), electricity supply (Chapter 18), PUE, WUE and ERE (Chapter 19) and equipment security (Chapter 23) belong to their chapters.

## Proposition 1: rack power has risen by an order of magnitude, and megawatt racks are announced, not shipping

The installed base is far from the leading edge. Uptime Institute's 2026 survey reports that the average of operators' modal, that is most typical, rack densities passed 11 kW for the first time, after 9 kW in 2025. A few new high-density facilities pull it up; without them the average is 7.8 kW, against 7.5 kW in 2025, and that like-for-like series is the better indicator of trend. The most common design density remains 4 to 5 kW, and 24 per cent of respondents have some racks of 30 kW or more, up from 19 per cent, about one in seven having racks of 50 kW or more (the highest rack per facility, not the typical one) ([1602, Uptime Institute, 2026](29_references.md#source-1602)).

At the other end NVIDIA specifies about 120 kW for the GB200 NVL72 ([1603, NVIDIA, n.d.](29_references.md#source-1603)), a designed 135 kW for the GB300 NVL72 ([1609, NVIDIA, n.d.](29_references.md#source-1609)) and, for the Vera Rubin NVL72, three operating profiles of one rack: 156 kW (MaxLPS), 187 kW (MaxQ) and 227 kW (MaxP) ([1610, NVIDIA, 2026](29_references.md#source-1610)). All are E3 vendor specifications, and the datasheet does not say whether they include the rack's air-cooled parts and conversion losses. NVIDIA states that it shipped the GB200 NVL72 in 2024 and the GB300 NVL72 in 2025 ([1612, Bhargava et al., 2026](29_references.md#source-1612)). For the Vera Rubin NVL72, CoreWeave announced availability and a first customer in production on 30 September 2026 ([1698, Pitts, 2026](29_references.md#source-1698)) and Oracle announced general availability on 27 October 2026 ([1699, NVIDIA, 2026](29_references.md#source-1699)) (read through a summarising extract), after NVIDIA's statement of 31 May 2026 that production shipments would begin "this fall" ([1697, NVIDIA, 2026](29_references.md#source-1697)). No source opened gives a delivery count.

*Table 16.1: Rack and node power as of 2026-12-04. Figures are maxima or designed power at the stated boundary, not measured loads.*

| System or case | Status | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Surveyed typical rack, all workloads | Survey, July 2026 | 11 kW (7.8 kW without a few new sites) | E2 | ([1602, Uptime Institute, 2026](29_references.md#source-1602)) | Mean of modal values, self-selected respondents |
| DGX A100 node, air-cooled | Shipped | 6.5 kW max | E3 | ([1691, NVIDIA, n.d.](29_references.md#source-1691)) | One node, at the supply limit |
| DGX H100/H200 node, air-cooled | Shipped | 10.2 kW max | E3 | ([1604, NVIDIA, n.d.](29_references.md#source-1604)) | One node |
| DGX B200 node, air-cooled | Shipped | 14.3 kW max | E3 | ([1605, NVIDIA, n.d.](29_references.md#source-1605)) | One node |
| DGX B300 node, air-cooled | Shipped | 15 kW system max | E3 | ([1606, NVIDIA, n.d.](29_references.md#source-1606)) | One node |
| Four DGX H100 in one rack | Vendor design guide | 40.8 kW | E3 | ([1641, NVIDIA, 2023](29_references.md#source-1641)) | Four nodes at maximum |
| GB200 NVL72 rack | Shipped 2024 (NVIDIA) | About 120 kW | E3 | ([1603, NVIDIA, n.d.](29_references.md#source-1603)) | "Approximately"; OEM sheets quote more (not opened) |
| GB300 NVL72 rack | Shipped 2025 (NVIDIA) | 135 kW designed | E3 | ([1609, NVIDIA, n.d.](29_references.md#source-1609)) | Software guide's design figure |
| Vera Rubin NVL72 rack | Production shipment; first customer 30 Sept 2026 | 156, 187 or 227 kW by profile | E3 | ([1610, NVIDIA, 2026](29_references.md#source-1610)) | Profiles undefined in the datasheet |
| MGX 1.2 architecture | Specified 12 Oct 2026 | Up to 250 kW | E3 | ([1613, NVIDIA, 2026](29_references.md#source-1613)) | A ceiling, not a load |
| AMD Helios, 72 MI455X GPUs | In production; first deployment expected Q4 2026 | No rack kW public | E3/E4 | ([1617, AMD, 2026](29_references.md#source-1617)) | Power given under non-disclosure |
| NVIDIA Kyber | Announced, no date | 600 kW reported at GTC 2025, not restated | E5 | ([1695, Lockwood, 2026](29_references.md#source-1695)) | No NVIDIA document opened gives kW |
| Google ±400 VDC rack | Announced | Up to 1 MW | E4 | ([1618, Iyengar, 2025](29_references.md#source-1618)) | Design direction, no date |
| Mt. Diablo power rack | Specification effective 8 Oct 2026 | 800 kW to 1 MW or more | E2 | ([1649, Microsoft, 2026](29_references.md#source-1649)) | A sidecar rack, not an IT rack |

The ratio between the rack-scale systems and the surveyed typical rack is roughly 11 to 29 (120 kW against 11 kW, 227 kW against 7.8 kW; the book's arithmetic). It compares a modal rack with the maximum of a flagship system, so it describes the design envelope and not the average.

Beyond 227 kW the evidence turns from shipped to announced. NVIDIA describes Kyber as the next MGX NVL rack, doubling the NVLink domain to 144 GPUs, with no kW figure or date in its March 2026 post ([1612, Bhargava et al., 2026](29_references.md#source-1612)). The 600 kW figure dates from GTC 2025, when Kyber was a 576-GPU rack, and NVIDIA did not restate it for the redesigned rack ([1695, Lockwood, 2026](29_references.md#source-1695)). Google forecasts more than 500 kW per machine-learning rack before 2030 and introduces ±400 VDC delivery for up to 1 MW per rack ([1618, Iyengar, 2025](29_references.md#source-1618)); the forecast is *expected* on Google's own projection and the design *announced*. NVIDIA plans 800 VDC for 1 MW racks "starting in 2027" ([1614, Blake et al., 2025](29_references.md#source-1614)), which is *expected* on its roadmap, and the OCP Foundation says densities are on track to pass 1 MW per rack while the busway and layout designs for 800 VDC to the rack are still incomplete ([1620, Grossner et al., 2026](29_references.md#source-1620)) (the page was read through a summarising extract and is to be re-checked before quotation). The megawatt rack is announced, not shipping, as of 2026-12-04.

**The counter-position at its best.** The order of magnitude compares a typical rack with a flagship. Most operators have no rack above 30 kW, the typical design density has not moved for a decade, and AI capacity sits in few sites, so the hall most readers will manage is the 7.8 kW one. That is correct for the installed base. The claim here concerns a hall designed now for a long life, which must receive systems that vendors specify at 120 to 250 kW. The EUDCA survey supports the point at the margin: of 69 high-end European operators, 33.9 per cent report average AI-rack power of 50 kW or more (derived; E5, a share of respondents, not of racks) ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)).

## Proposition 2: density rose because the GPUs draw more and because the scale-up domain is kept in one rack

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

Within NVIDIA's line the ceiling rose from 300 W to 1,400 W, a factor of 4.7 (the book's arithmetic).

Chip power does not explain the rack alone. Four DGX H100 nodes in a rack (32 GPUs, 40.8 kW) and a GB200 NVL72 (72 GPUs, about 120 kW) differ in rack power by a factor of 2.9. GPU count differs by 2.25 and rack-level power per GPU, 1.28 kW against 1.67 kW, by 1.31; 2.25 times 1.31 is 2.9. On this arithmetic, which mixes a node maximum with a designed rack figure and counts CPUs, network cards and NVL72 switch trays in the rack, most of the step came from putting more GPUs into one rack.

NVIDIA states that the 72-GPU NVLink domain of the GB200 NVL72 required rack reinforcement with over 100 lb of steel, a busbar for 1,400 A, four NVLink cartridges with over 5,000 copper cables and liquid-cooled trays, because the weight, mating force and cooling requirements of such a domain in one rack need careful electrical and mechanical modification (E3) ([1692, NVIDIA, 2024](29_references.md#source-1692)). NVIDIA does not write there that the reach of copper forces the single rack. That argument comes from the trade press and an analyst: at 1.8 TB/s per GPU the cables could stretch only a few feet before the signal degraded, so as many GPUs as possible went into one rack (E5) ([1693, The Register, 2026](29_references.md#source-1693)) ([1694, Dell'Oro Group, 2026](29_references.md#source-1694)). The book gives it as reported, not as established. The same press reports a move to optics between racks for the NVL576 configuration, which NVIDIA describes as eight MGX NVL racks with copper inside each rack and optics between them ([1612, Bhargava et al., 2026](29_references.md#source-1612)). That optics relieve the pressure towards ever denser racks is *expected*, on those reports.

The rack that results is heavy: NVIDIA gives roughly 4,000 lb (about 1.8 tonnes, converted by the book) for the Vera Rubin NVL72, with liquid-cooled busbars supporting up to 5,000 A (E3) ([1612, Bhargava et al., 2026](29_references.md#source-1612)), and EcoDataCenter in Falun reports reinforcing floors from 2,200 to 8,000 kg/m² for compact GB200 clusters (E4, marketing page) ([1686, EcoDataCenter, 2026](29_references.md#source-1686)). Floor loading is a design input beside power and cooling.

**The counter-position at its best.** Density is a vendor's choice, not physics: nothing in the ledger shows that a 72-GPU domain must sit in one rack except an E5 argument about cables, and AMD's Helios also places 72 GPUs in one rack, though a double-wide one ([1616, AMD, 2026](29_references.md#source-1616)), and AMD publishes no rack power ([1617, AMD, 2026](29_references.md#source-1617)). The point is conceded as far as physics goes. The design inference rests on a narrower claim: the two vendors whose rack-scale systems ship or are in production in 2026 chose the 72-GPU rack, and a hall is built for products that exist.

## Proposition 3: air has a practical ceiling, and the ceiling is a property of the rack, not of AI

ASHRAE Technical Committee 9.9 states the constraint in airflow and fan power. A rack of 40 to 50 kW could need up to 5,000 cfm where the best floor tile delivers 1,900 cfm; fan power of 10 to 20 per cent of server power is not uncommon in denser servers; and in a 50 kW rack the fans take at least 5 kW from the same UPS as the IT load (E2) ([1621, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1621)), in a 2021 paper that gives constraints for raised-floor supply and no single cut-off in kW. Operators hold opinions: asked in 2024 at what density air becomes so costly or inadequate that direct liquid cooling is necessary (n=820), 29 per cent answered 20 to 29 kW and 19 per cent 30 to 39 kW (E2, an opinion and not a measurement) ([1638, Uptime Institute, 2024](29_references.md#source-1638)).

Vendor practice supports a higher figure for air-cooled eight-GPU nodes: NVIDIA's design guide puts four DGX H100 systems, 40.8 kW, in an air-cooled rack, requires 157 ft³/min per kilowatt and warns that cooling capacity could constrain rack power density (E3) ([1641, NVIDIA, 2023](29_references.md#source-1641)). Node power has since risen to 14.3 kW (B200) and 15 kW (B300), so four B200 nodes at maximum draw 57 kW: an air-cooled hall with a 40 kW limit must accept two nodes per rack of the later generations (28.6 to 30 kW) or move to liquid (the book's arithmetic; the design guide for those generations was not opened).

The rack-scale products depart from air. Every NVL72 product has liquid-cooled compute and switch trays: the GB200 ([1603, NVIDIA, n.d.](29_references.md#source-1603)), the GB300 ([1608, NVIDIA, n.d.](29_references.md#source-1608)) and the Vera Rubin ([1612, Bhargava et al., 2026](29_references.md#source-1612)). A liquid-cooled rack still rejects heat to air. In the GB200 the networking and storage stay air-cooled ([1603, NVIDIA, n.d.](29_references.md#source-1603)); QCT's implementation at 35 °C ambient puts 17 kW to air and 115 kW to liquid (E3) ([1626, QCT, 2025](29_references.md#source-1626)); CoreWeave states that its GB200 clusters are 85 per cent liquid and 15 per cent air (E4) ([1687, CoreWeave, 2025](29_references.md#source-1687)). The share of heat that liquid removes is 70 to 75 per cent in Vertiv's 2021 white paper (E3) ([1628, Vertiv, 2021](29_references.md#source-1628)), 87 per cent in QCT's split (115 of 132 kW, derived) and up to 98 per cent in Supermicro's DLC-2 claim (E4) ([1627, Supermicro, 2025](29_references.md#source-1627)): different designs and years, so a single figure must be dated and attached to a design.

Liquid-to-air units let cold-plate servers run in legacy halls (E4) ([1632, Microsoft, 2024](29_references.md#source-1632)) but deliver their heat to the room's air system, so they relocate the limit and do not remove it (the book's reading). Immersion is specified by OCP ([1645, Open Compute Project et al., 2023](29_references.md#source-1645)) and used by a minority: 22 per cent of Uptime's 2024 respondents use some direct liquid cooling ([1638, Uptime Institute, 2024](29_references.md#source-1638)) and 5.6 per cent of EUDCA respondents immersion for high-power racks ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)).

**The counter-position at its best: air cooling will remain adequate for most inference.** More than 80 per cent of operators in the 2025 survey had no rack above 30 kW ([1601, Uptime Institute, 2025](29_references.md#source-1601)), and in 2026 76 per cent were below 30 kW at their highest rack ([1602, Uptime Institute, 2026](29_references.md#source-1602)). Of the European colocation and hyperscale operators in the EUDCA survey, 83.0 per cent use air cooling for high-power racks (multiple answers) and 57.3 per cent report average AI-rack power below 30 kW (derived; E5, N=69) ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)). NVIDIA sells air-cooled eight-GPU Blackwell nodes at 14.3 to 15 kW ([1605, NVIDIA, n.d.](29_references.md#source-1605)) ([1606, NVIDIA, n.d.](29_references.md#source-1606)). Uptime finds that inference now matches training, at 21 per cent each, as a driver of the highest-density racks ([1602, Uptime Institute, 2026](29_references.md#source-1602)); that cuts both ways.

The position is conceded in part, with an exact scope. Air cooling is adequate for the installed base and for inference served on eight-GPU nodes of 10 to 15 kW each, at up to about 40 kW per rack, the vendor-supported point for four DGX H100, if the hall delivers the airflow that point requires. It is not adequate by design for the rack-scale NVL72 products, all liquid-cooled. No source opened measures the share of inference racks that are air-cooled, so the book states none, and "most inference" is neither supported nor refuted as a share. The boundary is moving: facilities with racks of 30 kW or more rose from 19 to 24 per cent between the 2025 and 2026 surveys ([1602, Uptime Institute, 2026](29_references.md#source-1602)).

## Proposition 4: coolant temperature is a design choice that couples cooling, water use and the quality of heat

ASHRAE's Fifth Edition names its liquid-cooling classes after the upper facility-water temperature, W17, W27, W32, W40, W45 and W+, and counts a server as in a class only if it performs fully over the whole class range ([1621, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1621)). TC 9.9 expected in 2021 that case temperature limits would fall from 80 to 90 °C towards the low 70s °C for processors with high-bandwidth memory (E2, a trend assertion) ([1621, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1621)). OCP groups the supply temperatures that hyperscale users have or want into three bands, 40 to 45 °C, 30 to 37 °C and 15 to 25 °C ([1622, Open Compute Project et al., 2023](29_references.md#source-1622)).

Products now sit in the top band. The Vera Rubin NVL72 datasheet specifies a 45 °C inlet ([1610, NVIDIA, 2026](29_references.md#source-1610)). An NVIDIA blog says coolant enters the chip at 45 °C and leaves at roughly 55 °C, that chillers may run only a few days a year and that each degree of higher chiller-plant temperature cuts cooling energy by about 4 per cent, with no method or baseline given (E4) ([1624, Parker, 2026](29_references.md#source-1624)). QCT specifies a 45 °C maximum inlet and a 65 °C maximum return for its GB200 NVL72 rack (E3) ([1626, QCT, 2025](29_references.md#source-1626)). At the European supercomputing centres the supply is lower: LUMI uses 32 °C ([1639, Robertsén, 2024](29_references.md#source-1639)) and JUPITER 36 °C in and 42 to 44 °C out ([1674, von St. Vieth, 2025](29_references.md#source-1674)), both E4.

Warm water is not free. HPE and the Leibniz Supercomputing Centre raised the inlet of a four-node Cray EX2500 test system (EX235A blades) from 25 to 40 °C. Average node power under the HPL benchmark rose from 2,582 to 2,651 W, 2.7 per cent (the book's arithmetic), HPL performance fell 1.4 per cent and HPL efficiency 4.0 per cent. The authors give a cooling efficiency ratio of 12 for chiller-supported cold water and 59 for chiller-less warm water ([1640, Wilde et al., 2024](29_references.md#source-1640)). The grade is E4: vendor and user site together, four nodes, constant flow, two benchmarks. It neither shows that 45 °C is costly for current accelerators nor supports the claim that it is free; the cost is paid in chip behaviour and weighed against chiller energy and refrigerant.

The return temperature decides what heat can be reused (Chapter 19). LUMI's outlet is around 40 °C ([1639, Robertsén, 2024](29_references.md#source-1639)) or, in a CSC process diagram, +44 °C; district heating is far above that, so heat pumps lift the heat from 58 °C to 80 °C at the network, with a reported coefficient of performance of 4, and reuse covers about nine months a year because network demand varies ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671)). The heat is low-grade: even the 45 °C class returns at about 55 to 65 °C.

Supply temperature therefore sets the hours of mechanical cooling, and so refrigerant and electricity; whether evaporative water is needed on the hottest hours (Proposition 5); and the quality of the heat. The rise across the rack is the second parameter and sets the flow.

### Worked example: heat and coolant flow for a stated rack

*Illustrative. The case is a GB200 NVL72 in QCT's QoolRack design at 35 °C ambient, which gives 17 kW to air and 115 kW to liquid, 132 kW in total ([1626, QCT, 2025](29_references.md#source-1626)). The 132 kW is a power-shelf rating, and NVIDIA's own figure for rack consumption is approximately 120 kW ([1603, NVIDIA, n.d.](29_references.md#source-1603)). QCT's is the only split opened that divides the heat between air and liquid.*

The heat balance is Q = ṁ · cp · ΔT. For water at 310 K, NIST gives cp 4.1792 kJ/(kg·K) and density 993.38 kg/m³ ([1643, NIST, n.d.](29_references.md#source-1643)). For an inhibited propylene glycol fluid at 30 per cent by volume and 40 °C the data sheet gives 3.903 kJ/(kg·K) and 1,019.56 kg/m³ ([1644, Dow, 2019](29_references.md#source-1644)); OCP's guideline names a 25 per cent mix without values ([1622, Open Compute Project et al., 2023](29_references.md#source-1622)).

At a 10 K rise with water, ṁ = 115 kW ÷ (4.1792 kJ/(kg·K) × 10 K) = 2.752 kg/s, which is 2.752 kg/s ÷ 0.99338 kg/L = 2.770 L/s, or 166.2 L/min, 1.45 L/min per kW. At 20 K the flow halves: 1.376 kg/s, 83.1 L/min, 0.72 L/min per kW. The glycol mix needs 2.946 kg/s and 173.4 L/min at 10 K, 86.7 L/min at 20 K. OCP's typical target is a 10 K rise and 1.5 L/min per kW, within a recommended 7.5 to 12 K ([1622, Open Compute Project et al., 2023](29_references.md#source-1622)); the arithmetic gives 1.45 to 1.51 and agrees.

Two sources disagree about this rack's flow. QCT states flow of up to 130 L/min per rack ([1626, QCT, 2025](29_references.md#source-1626)). At 115 kW that gives a rise of 12.8 K for water and 13.3 K for the glycol mix, so a 45 °C inlet returns at about 58 °C, not at QCT's maximum of 65 °C; at 130 L/min and 20 K the water would carry about 180 kW, so 130 L/min is a ceiling and not the design point for 115 kW. The press account of the GTC 2024 keynote says coolant enters at 25 °C at 2 L/s and leaves 20 K warmer (E5) ([1625, Mann, 2024](29_references.md#source-1625)). Two litres per second of water at 20 K carries 166 kW, 38 per cent above the 120 kW rack; at 120 kW the rise would be 14.5 K. The figures describe different operating points, or the keynote is rounded. The book treats QCT's as an integrator's specification (E3) and the keynote as press-reported (E5), and uses neither as a design value.

Air still has work to do. If the DGX H100 requirement of 157 cfm per kW applied to this rack (an assumption, to size the order of magnitude), 17 kW would need 2,669 cfm, more than the 1,900 cfm ASHRAE gives for a best-in-class floor tile ([1621, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1621)), for a rack that is 87 per cent liquid-cooled. For the Vera Rubin NVL72 at MaxP, assuming all 227 kW goes to water (NVIDIA states 100 per cent liquid cooling) ([1612, Bhargava et al., 2026](29_references.md#source-1612)), the flow is 328 L/min at 10 K and 164 L/min at 20 K; a 1 MW rack at 10 K would need about 1,445 L/min.

```yaml
record: CALC-16-01
status: illustrative
rack:
  system: "GB200 NVL72, QCT QoolRack design case, 35 degC ambient"
  heat_to_liquid_kw: 115        # E3, source 1626
  heat_to_air_kw: 17            # E3, source 1626; the 132 kW sum is a shelf rating
  nvidia_stated_rack_kw: 120    # E3, source 1603
fluids:
  water_310k: {cp_kj_per_kg_k: 4.1792, density_kg_per_m3: 993.38}    # NIST, source 1643
  pg30_40c: {cp_kj_per_kg_k: 3.903, density_kg_per_m3: 1019.56}      # Dow, source 1644
method: "m_dot = Q / (cp * dT); l_min = m_dot / density * 60000"
results:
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
  assumption: "all 227 kW (MaxP, source 1610) goes to a water loop"
  water_l_min: {rise_10_k: 328.1, rise_20_k: 164.0}
air_side_assumption: "157 cfm per kW (DGX H100, source 1641) x 17 kW = 2669 cfm"
```

## Proposition 5: water use is set by the heat-rejection design, and Europe now requires it to be reported

Water usage effectiveness, WUE, is Chapter 19's concept. The Union rating scheme defines it, in Annex III of Delegated Regulation (EU) 2024/1364, as total water input divided by IT energy in MWh, which equals litres per kWh numerically ([1668, European Commission, 2024](29_references.md#source-1668)).

The reporting duties are Union law as of 2026-12-04, stated as organisational implications and not as legal advice. Article 12(1) of Directive (EU) 2023/1791 requires Member States to make owners and operators of data centres with installed IT power of at least 500 kW publish the Annex VII information by 15 May 2024 and annually, trade secrets excepted; the indicators include temperature set points, waste-heat utilisation and water usage ([1669, European Union, 2023](29_references.md#source-1669)). Delegated Regulation (EU) 2024/1364 requires such operators to report to the European database by 15 September 2024, by 15 May 2025 and annually after (Articles 1 and 3). Annex II asks, among other items, for total and IT energy, total water input under EN 50600-4-9, reused energy, the average waste-heat temperature, the average setpoint of IT-equipment intake air temperature, refrigerant types and cooling degree days at base 21 °C ([1668, European Commission, 2024](29_references.md#source-1668)).

Two implications follow. The Regulation measures intake air temperature, an air-side concept; a liquid-cooled hall has coolant supply and return temperatures that it does not ask for, so the hall should record them itself. And Regulation (EU) 2024/573 bears on the heat-rejection plant: Annex IV point 7 prohibits placing on the market, from 1 January 2027, chillers above 12 kW that contain fluorinated greenhouse gases with a GWP of 750, except where required to meet safety requirements at the site ([1670, European Union, 2024](29_references.md#source-1670)). The text as retrieved reads "with a GWP of 750", and the threshold wording should be checked in the Official Journal before it is relied on. The Regulation does not mention data centres; that dry coolers need no refrigerant and mechanical chillers do is the book's inference. Whether the Commission's report under Directive (EU) 2023/1791 Article 12(5), due 15 May 2025, led to minimum performance standards was not checked.

The evidence on water use is modelled or operator-reported. The Lawrence Berkeley National Laboratory estimates that United States data centres directly consumed about 66 billion litres in 2023 at a modelled average site WUE just over 0.36 L/kWh, and that the indirect footprint from electricity generation is nearly 800 billion litres, 4.52 L/kWh; the two must not be added without saying that indirect water is consumed at power plants (E2, United States only). A low site WUE is not necessarily good, because air-cooled chillers use no water but more energy ([1635, Shehabi et al., 2024](29_references.md#source-1635)). The EUDCA survey gives about 0.31 L/kWh for colocation in Europe (E5, N=69) ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)).

Designs span the range. Meta states that its typical design is direct-to-chip, closed-loop, with dry coolers and no operational water use in cooling ([1681, Meta, 2025](29_references.md#source-1681)). Microsoft announced in December 2024 a design that consumes no water for cooling and avoids more than 125 million litres a year per data centre, at the price of mechanical cooling that raises PUE; pilots were set for 2026 and online dates for late 2027, so it is announced, not demonstrated ([1634, Solomon, 2024](29_references.md#source-1634)). JUPITER uses free-cooling towers and one chiller, with up to 30 m³/h of river water as a worst-case top-up ([1674, von St. Vieth, 2025](29_references.md#source-1674)).

**The counter-position at its best.** Chasing zero site water moves the water elsewhere: if mechanical cooling raises electricity use and generation consumes more water per kWh than the site does, the net may rise. The modelled figures support the premise, 4.52 L/kWh at power plants against 0.36 L/kWh on site, though for the United States. The point is conceded as a warning about the metric. The Union duty reports site water, not source water, so a designer comparing designs should ask the electricity supplier for an indirect figure and record it beside total water input.

## Proposition 6: electrical distribution is moving towards higher-voltage DC, load swings reach the grid and equipment lead times set the schedule

### Distribution

Google reports that 48 V delivery has served racks scaling from 10 kW to 100 kW ([1618, Iyengar, 2025](29_references.md#source-1618)). NVIDIA argues that 54 V distribution, designed for kilowatt-scale racks, hits physical limits above 200 kW and would need up to 200 kg of copper busbar for a 1 MW rack ([1614, Blake et al., 2025](29_references.md#source-1614)); the arithmetic is direct, since 1 MW at 54 V is 18.5 kA and at 800 V 1.25 kA. In current racks the installed shelf capacity is about twice the load: the GB200 NVL72 has eight shelves of 33 kW input with N+N redundancy ([1603, NVIDIA, n.d.](29_references.md#source-1603)), and the DGX Vera Rubin NVL72 four shelves rated 110 kW, redundancy not stated ([1611, NVIDIA, 2026](29_references.md#source-1611)). That is 264 kW against about 120 kW, and 440 kW against a MaxP of 227 kW (the book's arithmetic).

Two higher-voltage designs compete. Google proposes ±400 VDC with a sidecar and claims about 3 per cent better end-to-end efficiency ([1618, Iyengar, 2025](29_references.md#source-1618)); NVIDIA proposes single-ended 800 VDC, claims up to 5 per cent against current 54 V systems and says full-scale production coincides with Kyber in 2027 ([1614, Blake et al., 2025](29_references.md#source-1614)). The baselines differ and neither states a method, so the book does not average them. The OCP Mt. Diablo specification, by Microsoft, Meta and Google and effective 8 October 2026, defines a sidecar power rack with nominal ±400 VDC out and an option of differential 800 VDC, for 800 kW to 1 MW or more ([1649, Microsoft, 2026](29_references.md#source-1649)). NVIDIA argues for single-ended 800 VDC because bipolar designs need three-pole breakers that are not widely available ([1647, Huntington & Tu, 2025](29_references.md#source-1647)), and its October 2026 post says the Vera Rubin design phases in 800 VDC where it delivers most benefit, with no ship date ([1613, NVIDIA, 2026](29_references.md#source-1613)). As of 2026-12-04 no source opened documents a native 800 VDC rack shipping. A move to 800 VDC is *expected* on NVIDIA's roadmap for 2027, with the topology unsettled (*observable*: one specification carries both a bipolar and a differential option).

### Load swings

Synchronous training swings between compute-heavy and communication-heavy phases. A paper by Microsoft, OpenAI and NVIDIA staff reports power falling close to idle in the communication phase, swings of tens or hundreds of megawatts and energy concentrated between 0.2 and 3 Hz, close to resonant modes of turbine-generator shafts and long transmission lines (E2, a preprint, on training and not inference) ([1654, Choukse et al., 2025](29_references.md#source-1654)). NVIDIA reports that a GB300 NVL72 shelf with 65 J per GPU of storage cut the peak demand seen by the grid by 30 per cent in one training run (E4) ([1653, Dimitrov et al., 2025](29_references.md#source-1653)); a GB200 firmware floor costs a simulated 10.5 per cent in energy ([1654, Choukse et al., 2025](29_references.md#source-1654)).

The grid side is documented. NERC reviews a 230 kV fault on 10 July 2024 after which about 1,500 MW of data-centre load, customer-initiated and not disconnected by utility equipment, was lost in an area of high concentration; it explains the mechanism with typical designs, in which UPS systems take over during a voltage disturbance ([1655, NERC, 2025](29_references.md#source-1655)). Texas RE reports roughly 3,000 MW lost on 22 July 2026 after a fault in Northern Virginia, with a rapid frequency spike (E2, secondary to NERC; another summary gave 3,800 MW and the difference is not resolved) ([1657, Texas RE, 2026](29_references.md#source-1657)). ENTSO-E recommended on 22 December 2025 that transmission operators update national connection requirements and adopt a minimum common set for data centres ([1658, ENTSO-E, 2025](29_references.md#source-1658)). That is a position and not a rule, and it is *expected* to lead to ride-through and load-step data being requested of new halls.

### Lead times

*Table 16.3: Electrical and heat-rejection equipment lead times as of 2026-12-04. Analyst and consultancy figures are E5.*

| Item | Figure | Region and date | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Power transformers | 128 weeks average (10 weeks down on the quarter) | United States, Q2 2025 | E5 | ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)) | Analyst survey |
| Generator step-up transformers; switchgear | 143 weeks; 44 weeks | United States, Q2 2025 | E5 | ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)) | As above |
| Cables and transformers, grid scale | 2 to 3 years | European Union, 2025 | E2 | ([1660, Joint Research Centre, 2025](29_references.md#source-1660)) | Transmission items, not data-centre units |
| Large generators | About 100 to 105 weeks through 2025, 110 in 2026 | Americas, 2026 | E5 | ([1661, Linesight, 2026](29_references.md#source-1661)) | Consultancy survey |
| Generators and transformers | "Primary bottleneck"; generators over 100 weeks | Europe, 2026 | E5 | ([1662, Linesight, 2026](29_references.md#source-1662)) | No transformer figure in the text |
| Switchgear, UPS, STS, PDUs | Low 30s to 40 weeks by 2026 | Americas, 2026 | E5 | ([1661, Linesight, 2026](29_references.md#source-1661)) | Grouped figure |
| Air-cooled chillers | About 42 weeks through 2025, 36 to 40 in 2026 | Europe, 2026 | E5 | ([1662, Linesight, 2026](29_references.md#source-1662)) | No country detail |

The pattern is by class: large transformers and generators take two to three years (128 weeks is 2.5 years, converted by the book), while standardised switchgear, UPS and chillers take 30 to 46 weeks and show signs of stabilising ([1661, Linesight, 2026](29_references.md#source-1661)); the Union's science service also puts cables and transformers at two to three years ([1660, Joint Research Centre, 2025](29_references.md#source-1660)). NVIDIA states that it shipped the GB200 NVL72 in 2024 and the GB300 NVL72 in 2025 ([1612, Bhargava et al., 2026](29_references.md#source-1612)), and the Vera Rubin NVL72 reached a first production customer on 30 September 2026 ([1698, Pitts, 2026](29_references.md#source-1698)). At a cadence of about a year, a 128-week transformer order spans more than two rack generations (the book's arithmetic; the figure is for the United States). This is evidence for T3 and not a test of it: T3 would fail if facilities were delivered faster than the replacement cycle of their chips, and no source opened measures the delivery time of a complete hall (Chapter 17).

In the Union, backup generation can fall under Directive (EU) 2015/2193 on medium combustion plants, which applies to plants of at least 1 MW and below 50 MW rated thermal input irrespective of fuel (Article 2(1)) and lets Member States exempt new plants running at most 500 hours a year (Article 6(8)) ([1664, European Union, 2015](29_references.md#source-1664)). It does not name data centres, and applying it to a generator park is the book's reading.

**The counter-position at its best.** Lead times are easing and standard designs shorten them: power-transformer lead times fell by 10 weeks in one quarter ([1659, Wood Mackenzie, 2025](29_references.md#source-1659)), switchgear and chillers take 30 to 46 weeks, and 800 VDC may not arrive on schedule, since the two topologies disagree. The position is conceded for standard items, as the table shows. It does not reach large transformers and generators, and the designer's answer to an unsettled topology is a reserved path, not a bet.

## Proposition 7: the Nordic climate is an advantage, but a smaller one for liquid-cooled and hyperscale sites than is assumed

The case for the advantage rests on documented sites. CSC reports for Kajaani, the site of LUMI, an average of 3.6 °C in 2022, a highest of 26.2 °C in 2023, free cooling around the year and a free-cooling PUE below 1.05 for 2023, its boundary undefined (E4) ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671)). Green Mountain cools a Rennesøy hall with fjord water at a constant 8 °C and states a design PUE of 1.2 or below (E4, marketing page) ([1676, Green Mountain, 2026](29_references.md#source-1676)); Meta said in 2015 that Luleå's climate let outside air cool its servers ([1680, Meta, 2015](29_references.md#source-1680)); and Uptime ascribes the PUEs of 1.3 or better that 15 per cent of respondents report to many new high-latitude facilities (E5, qualitative) ([1601, Uptime Institute, 2025](29_references.md#source-1601)).

Three findings reduce the advantage. Operator data do not separate Nordic hyperscale from temperate: Google's table lists Hamina in Finland at 1.09 to 1.10, against 1.08 for Dublin, 1.07 to 1.08 for Eemshaven and 1.06 to 1.07 for Fredericia, with a fleet average of 1.09 for 2025 (E4, operator-reported, trailing twelve months) ([1679, Google, 2026](29_references.md#source-1679)). The design that Meta now calls typical, direct-to-chip with closed-loop dry coolers ([1681, Meta, 2025](29_references.md#source-1681)), works in any climate the coolant temperature allows, and JUPITER at Jülich, not Nordic, uses 36 °C in, 14 free-cooling towers and one chiller (E4) ([1674, von St. Vieth, 2025](29_references.md#source-1674)). And the extremes, not the mean, set the design ambient.

The last point is the book's computation from SMHI hourly data (E1 inputs, counted by the book, dry-bulb only). At Stockholm-Observatoriekullen over 2015 to 2025 the hours above 25 °C ranged from 20 (2017) to 383 (2018), hours above 30 °C were zero in six of eleven years and at most 46 (2018), and the hottest hour was 34.0 °C (2022); in every year at least 86 per cent of hours were at or below 20 °C ([1666, SMHI, 2026](29_references.md#source-1666)). At Luleå-Kallax hours above 20 °C ranged from 58 (2017) to 538 (2018), with 478 in 2025, and the hottest hour was 31.4 °C (2025) ([1667, SMHI, 2026](29_references.md#source-1667)). The margin is not fixed, but two hot summers make no trend and the book claims none. The limits are one station each (an airport at Luleå), no wet-bulb data, which evaporative systems need, and city heat-island effects.

The inference is the book's own and rests on one figure not verified. A dry cooler delivers coolant only above outdoor air by its approach temperature. With a 32 °C supply as at LUMI, Stockholm's hottest hour of 34.0 °C lies above it before any approach, so a 32 °C design needs trim cooling in some hours, and Luleå's 31.4 °C leaves no margin. With a 45 °C supply, as for the Vera Rubin NVL72, the margin at 34.0 °C is 11 K before the approach. No primary source opened gives a dry-cooler approach (Project Deschutes' 3 K is a liquid-to-liquid CDU) ([1631, Kabbani, 2025](29_references.md#source-1631)), so the margin is a bound and not a result. The coolant supply class matters more than latitude for the hours of mechanical cooling, and the climate sets the extremes against which the class is tested. For small, older, air-cooled halls climate matters more, and the EUDCA report finds higher PUE in older facilities without water-based cooling ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683)). The proposition concerns cooling energy and water, not electricity price or carbon intensity (Chapter 18) or heat demand (Chapter 19).

LUMI and JUPITER are the documented European cases, both operator presentations (E4). CSC and the heat company announced in 2020 that LUMI would supply about 20 per cent of Kajaani's district heat ([1672, CSC and Loiste Lämpö, 2020](29_references.md#source-1672)); the 26.7 GWh reported for 2023 is about 9.5 per cent of the 282 GWh sold in 2019 (the book's arithmetic across different years), so 20 per cent is a projection and not an outcome ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671)). JUPITER's booster draws 17 MW at peak and 9 to 11 MW on average ([1674, von St. Vieth, 2025](29_references.md#source-1674)); the operator's slide names H100 GPUs and the specialist press GH200 superchips, and the book follows the press ([1675, Schöne, 2025](29_references.md#source-1675)). Heat reuse there is described as intended, not achieved, and no JUPITER PUE was found.

**The counter-position at its best.** A cold climate lowers the hours of mechanical cooling, and a few extreme hours do not remove the saving. That is conceded for halls that use outside air and for the mean of the year. It does not carry to liquid-cooled halls with warm supply, where the Hamina comparison shows a small difference in PUE and the extreme hours decide the design.

## What this means

*This section draws the book's own conclusions from the seven propositions.*

A hall for several generations cannot be specified by one rack density. It needs an envelope of classes, each with power, cooling and structure: an air class at about 40 kW, a hybrid class at the rating of its liquid-to-air unit, a direct-liquid class to about 250 kW (the Vera Rubin NVL72's 227 kW MaxP and the MGX 1.2 ceiling) and a reserved route to one megawatt with space, structure, pipe and busbar routes and no equipment. The decision of highest leverage is the coolant supply class and not the cooling technology: it fixes the hours of mechanical cooling, the need for evaporative water, the refrigerant plant and the quality of the heat, and it should be set against the warmest class the hardware to be hosted supports. The schedule risk is the electrical shell, because large transformers and generators take two to three years and must be ordered against generations that will arrive after the order.

For the thesis, the chapter supports T3 in direction and leaves its test open: rack power, coolant temperature and equipment lead times move at the pace of the chip generations or slower, but no source opened measures a complete hall against a chip cycle. For T0 it shows that vendors specify the rack by power and coolant, which is consistent with a binding constraint at L4 and L5 but does not measure it across deployments (Chapter 26 judges). For T4 it shows that rack outlet temperatures of 55 to 65 °C stay below heat-network temperatures. Almost every rack and chip figure is a vendor ceiling, and 800 VDC, Kyber and megawatt racks are announced, with no shipped system documented.

### Practical guide: a rack-density and cooling-readiness check

**Purpose.** Decide, before a hall is designed or a colocation contract signed, which rack classes the hall must host over its life, and record the answer so that it can be re-run when a generation turns.

**Roles.** The facility architect owns the check. The hardware demand owner supplies the hardware profile. Mechanical and electrical engineers supply plant limits. The reporting lead maps the duties. Procurement puts the results into the tender or contract.

**Steps.**

1. List the hardware generations expected in the hall's life: the one shipping today and the next two announced. Record each rack figure at its maximum profile, each air-cooled node figure and each cooling mode, marked shipped, announced or expected.
2. Fix the rack classes. Defaults: A, air, 40 kW per rack, nodes per rack equal to 40 kW divided by the node maximum, rounded down; B, liquid-to-air, the rating of the unit chosen (QCT's stand-alone unit removes 75 kW); C, direct liquid, 250 kW; D, a reserved route to 1 MW, no equipment.
3. Set the electrical feed per class at twice the rack load, since NVL72 shelf capacity is about twice the load. Keep the in-rack bus at 54 V DC, reserve conduit and floor space for a ±400 VDC sidecar or 800 VDC row power, and obtain the ride-through and load-step data a grid operator may require.
4. Choose the facility-water supply class. Default: the highest supply temperature the hardware supports (45 °C for the Vera Rubin NVL72), dry cooling at that class and a separate loop for cooler classes. Size pipes and CDUs for 1.5 L/min per kW (a 10 K rise), and for 0.75 L/min per kW only where the hardware permits 20 K. Design the air side for at least 15 per cent of liquid-class rack power, since the cases above show 13 to 15 per cent.
5. Test the climate with local hourly data: take the hottest hour of at least ten years as the design ambient, count the hours above the supply temperature less the approach, and record the approach and its source. Do not use a mean.
6. Settle water and refrigerant. Default: closed loop with dry coolers; if evaporative top-up stays, size the source for the worst case and meter total water input as Annex II of Delegated Regulation (EU) 2024/1364 requires. Keep a refrigerant register and check any chiller above 12 kW against Regulation (EU) 2024/573, Annex IV point 7.
7. Check structure (a rack of about 1.8 tonnes) and order or reserve long-lead items above 40 weeks at design freeze, with the date by which each must be ordered to meet the opening.
8. Map the record to Article 12 of Directive (EU) 2023/1791 and Annexes I and II of Delegated Regulation (EU) 2024/1364, adding coolant supply and return temperatures to the intake air setpoint the Regulation asks for, and re-run the check at each new rack-scale generation and at least every twelve months.

**Artefact.** A site-readiness record under version control. The values are defaults or assumptions and must be adapted.

```yaml
record: SRD-NR-1601
status: illustrative
subject: "candidate hall, design envelope for three hardware generations"
reviewed: 2026-12-04
review_trigger: "each new rack-scale generation, or 12 months"
rack_classes:
  - {id: A, cooling: air, max_kw: 40, rule: "nodes per rack = floor(40 / node max kW)"}
  - {id: B, cooling: liquid_to_air, max_kw: 75, rule: "rating of the unit selected"}
  - {id: C, cooling: direct_liquid, max_kw: 250, rule: "MGX 1.2 ceiling; VR NVL72 MaxP 227 kW"}
  - {id: D, cooling: reserved_route, max_kw: 1000, rule: "space, structure, pipes, busbar; announced, not shipping"}
power:
  feed_factor: 2.0              # shelf capacity over load: 264/120 and 440/227
  in_rack_bus_v_dc: 54
  reserved_paths: ["+/-400 VDC sidecar", "800 VDC row power"]
  ride_through_data: pending    # a transmission system operator may ask
  load_step_mitigation: [firmware_floor, rack_storage]
cooling:
  facility_water_class: W45
  supply_c: 45
  rise_k: 10
  flow_l_min_per_kw: 1.5
  air_share_of_rack: 0.15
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

**Definition of done.** The record exists, every `pending` value has an owner and a date, each class traces to a generation listed in step 1, the long-lead dates are in the programme plan, the reporting fields are mapped to a data source and the review trigger is in the architecture calendar. Adapt the defaults to the contract, the site and the organisation's risk appetite.

### Across the usage modes

The modes are the demand side. The table is the book's reading and not evidence of rack counts; the one measured link is Uptime's finding that inference matches training as a driver of the highest-density racks ([1602, Uptime Institute, 2026](29_references.md#source-1602)).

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

Nordvik Region has no data centre of its own and runs most work on a regional shared-services platform and a public cloud contract. If it considers its candidate site it runs SRD-NR-1601 before any commitment. Its demand is mixed and modest (W2 Prefill and W3 Decode at interactive latency, W4 Retrieve and embed, W5 Perceive at the edge, small W1 Train), so the likely outcome of step 2 is class A with a reserved route and not class C; that is the book's reading and not a decision. The supply class chosen in step 4 sets whether a heat pump is needed to serve the district-heating network within reach of the site; distance and temperature are set in Chapter 25 and nowhere else. The heaviest work uses a national or EuroHPC allocation, so the rack, coolant and load-swing questions fall on the host, and LUMI and JUPITER show what such hosts run: warm-water direct liquid cooling with dry coolers or free-cooling towers.

Hansa Mutual uses colocation space in Germany for a fixed-size inference estate, commercial cloud inside the Union for its claims and underwriting assistants, and a research cluster for training. For the colocation estate the check becomes a contract schedule: SRD-HM-1601 records the rack class and cooling mode at delivery, the upgrade path to the next generation, the provider's coolant supply class and the data the provider reports under Article 12 of the Energy Efficiency Directive, including water usage and temperatures, which the tenant should obtain by contract. The research cluster carries the load-swing risk of synchronous training, so its host should state ride-through and smoothing arrangements. These sit within Hansa's DORA third-party risk process (Chapter 22). German statutes were not opened, and numbers for either organisation are set in Chapters 24 and 25.

## Summary

This chapter concerned **L4 Facility** and **L5 Energy**, where T0 expects the binding constraint of leading deployments to sit, and tested T3, buildings are slower than chips. Rack power has risen by roughly an order of magnitude, from a surveyed typical rack of 7.8 to 11 kW to rack-scale systems of 120 to 227 kW shipped from 2024 to 2026; megawatt racks are announced, not shipping. The rise comes from chip power, a factor of 4.7 within NVIDIA's line, and more from keeping 72 GPUs in one rack, for a reason that the trade press gives and NVIDIA does not state.

Air cooling has a practical ceiling set by airflow and fan power. The counter-position is conceded for the installed base and for eight-GPU nodes at up to about 40 kW per rack, not for rack-scale parts, which are liquid-cooled by design. The coolant supply class, 45 °C for the newest rack, couples cooling energy, evaporative water and the quality of heat, and it is not free: one test shows a performance cost when the inlet rises from 25 to 40 °C. The heat leaves at 55 to 65 °C and stays low-grade for reuse (Chapter 19). Union reporting covers site water, not the water at the power plant.

On the electrical side, 54 V distribution is *expected* to give way from 2027, on NVIDIA's roadmap, to higher-voltage DC whose topology is unsettled; load swings from synchronous training reach the grid; and large transformers and generators take two to three years against a chip cadence of about one. For T3 the chapter supports the direction and leaves the test open, since no source measures a complete hall; for T0 it is consistent with a binding constraint at L4 and L5 without measuring it; for T4 it shows that the heat leaves below network temperature. The Nordic climate lowers cooling energy for halls that use outside air, but for liquid-cooled and hyperscale sites the evidence shows a small difference in PUE, and the extreme hours decide the design. A hall for several generations needs a stated envelope of rack classes up to about 250 kW, a reserved route to one megawatt and an early order for long-lead equipment. Chapter 17 takes up the sequence from decision to first token.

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
18. **Lockwood, G. K. (2026).** *GTC 2026 recap.* Glenn K. Lockwood's blog, March 2026. ([1695, Lockwood, 2026](29_references.md#source-1695))
19. **Iyengar, M. (2025).** *Enabling 1 MW IT racks and liquid cooling at OCP EMEA Summit.* Google Cloud Blog, 29 April 2025. ([1618, Iyengar, 2025](29_references.md#source-1618))
20. **Microsoft, Meta and Google (2026).** *Mt. Diablo Disaggregated Power Rack Specification, version 1.0.0, Base Specification, effective 8 October 2026.* Open Compute Project. ([1649, Microsoft, 2026](29_references.md#source-1649))
21. **Blake, M., Hsu, M., Goldwasser, I., Petty, H. and Huntington, J. (2025).** *NVIDIA 800 VDC Architecture Will Power the Next Generation of AI Factories.* NVIDIA Technical Blog, 20 May 2025 (updated 31 July 2025). ([1614, Blake et al., 2025](29_references.md#source-1614))
22. **Grossner, C., Kelly, J. and Ball, Z. (2026).** *Realizing the OCP Open Data Center Ecosystem Vision.* Open Compute Project Foundation, 12 October 2026. ([1620, Grossner et al., 2026](29_references.md#source-1620))
23. **EUDCA and Pb7 Research (2026).** *State of European Data Centres 2026.* European Data Centre Association. ([1683, EUDCA and Pb7 Research, 2026](29_references.md#source-1683))
24. **NVIDIA.** *NVIDIA Tesla V100 GPU Accelerator* (datasheet). NVIDIA Corporation. ([1690, NVIDIA, n.d.](29_references.md#source-1690))
25. **NVIDIA.** *NVIDIA A100 Tensor Core GPU* (product page). NVIDIA Corporation. ([1688, NVIDIA, n.d.](29_references.md#source-1688))
26. **NVIDIA.** *NVIDIA H100 Tensor Core GPU* (product page). NVIDIA Corporation. ([1689, NVIDIA, n.d.](29_references.md#source-1689))
27. **NVIDIA.** *NVIDIA Blackwell Datasheet.* NVIDIA Corporation. ([1607, NVIDIA, n.d.](29_references.md#source-1607))
28. **NVIDIA.** *NVIDIA Blackwell Ultra Datasheet.* NVIDIA Corporation. ([1608, NVIDIA, n.d.](29_references.md#source-1608))
29. **AMD.** *AMD Instinct MI355X GPUs* (product page and specifications). AMD. ([1615, AMD, n.d.](29_references.md#source-1615))
30. **AMD (2026).** *AMD Helios Rackscale Solution Powered by AMD Instinct MI455X GPUs* (data centre solutions brochure). AMD. ([1616, AMD, 2026](29_references.md#source-1616))
31. **NVIDIA (2024).** *NVIDIA Contributes NVIDIA GB200 NVL72 Designs to Open Compute Project.* NVIDIA Technical Blog, 15 October 2024. ([1692, NVIDIA, 2024](29_references.md#source-1692))
32. **The Register (2026).** *Nvidia embraces optical scale-up as copper reaches limits.* The Register, 5 April 2026. ([1693, The Register, 2026](29_references.md#source-1693))
33. **Dell'Oro Group (2026).** *Inside OCP Global Summit 2026: Cold Plates, 800 Vdc Sidecars, and a Buildout at Full Steam.* Dell'Oro Group. ([1694, Dell'Oro Group, 2026](29_references.md#source-1694))
34. **EcoDataCenter (2026).** *No. 1 in Europe: first liquid-cooled DGX GB200 deployment in Europe.* EcoDataCenter AB. ([1686, EcoDataCenter, 2026](29_references.md#source-1686))
35. **ASHRAE Technical Committee 9.9 (2021).** *Emergence and Expansion of Liquid Cooling in Mainstream Data Centers (white paper).* ASHRAE. ([1621, ASHRAE Technical Committee 9.9, 2021](29_references.md#source-1621))
36. **Uptime Institute (2024).** *Uptime Institute 2024 Cooling Systems Survey: Direct Liquid Cooling Results (May 2024).* Uptime Institute. ([1638, Uptime Institute, 2024](29_references.md#source-1638))
37. **QCT (2025).** *QCT QoolRack Stand-alone: Advanced Liquid Cooling for NVIDIA GB200 NVL72 Systems.* Quanta Cloud Technology (QCT). ([1626, QCT, 2025](29_references.md#source-1626))
38. **CoreWeave (2025).** *Why You Need Liquid Cooling for AI Performance at Scale.* CoreWeave, blog. ([1687, CoreWeave, 2025](29_references.md#source-1687))
39. **Vertiv (2021).** *Understanding Data Center Liquid Cooling Options and Infrastructure Requirements (white paper).* Vertiv Group Corp. ([1628, Vertiv, 2021](29_references.md#source-1628))
40. **Supermicro (2025).** *Supermicro's DLC-2, the Next-Generation Direct Liquid Cooling Solutions, Aims to Reduce Data Center Power, Water, Noise, and Space (press release, 14 May 2025).* Super Micro Computer, Inc. ([1627, Supermicro, 2025](29_references.md#source-1627))
41. **Microsoft (2024).** *Liquid cooling heat exchanger units: Transforming air-cooled datacenters for AI workloads (infographic).* Microsoft Datacenters. ([1632, Microsoft, 2024](29_references.md#source-1632))
42. **Open Compute Project, Brink, R. (Promersion), Gullbrand, J. (Intel) and others (2023).** *Immersion Requirements Rev 2.0, first amended, Revision 2.10.* Open Compute Project Foundation. ([1645, Open Compute Project et al., 2023](29_references.md#source-1645))
43. **Uptime Institute (2025).** *Uptime Institute Global Data Center Survey 2025* (UII Keynote Report 180, July 2025). Uptime Institute. ([1601, Uptime Institute, 2025](29_references.md#source-1601))
44. **Open Compute Project, OAI Cooling workstream (Chen, C., Trieu, D., Shah, T. and others) (2023).** *OCP OAI System Liquid Cooling Guidelines.* Open Compute Project Foundation. ([1622, Open Compute Project et al., 2023](29_references.md#source-1622))
45. **Parker, J. (2026).** *Hotter Than a Hot Tub: The 45°C Breakthrough to Cool AI's Biggest Machines.* NVIDIA Blog, 21 June 2026. ([1624, Parker, 2026](29_references.md#source-1624))
46. **Robertsén, F. (2024).** *Sustainability in HPC, a look at LUMI.* CSC / LUMI consortium, presentation (Brookhaven National Laboratory ModSim 2024 workshop). ([1639, Robertsén, 2024](29_references.md#source-1639))
47. **von St. Vieth, B. (2025).** *JUPITER: State of Matters.* Jülich Supercomputing Centre, presentation at the HPC User Forum, October 2025. ([1674, von St. Vieth, 2025](29_references.md#source-1674))
48. **Wilde, T., Ott, M., Guyan, P. and Martin, S. (2024).** *First analysis on cooling temperature impacts on MI250X exascale nodes (HPE Cray EX235A).* Cray User Group (CUG) 2024, HPE and Leibniz Supercomputing Centre (LRZ). ([1640, Wilde et al., 2024](29_references.md#source-1640))
49. **Kerttula, M. & Heiskanen, E. (2024).** *World-Class Sustainability with Heat Re-Use in LUMI EuroHPC Data Centre.* CSC, presentation at the seminar of the project Konesalien hukkalämmöt hyödyksi, Kajaani University of Applied Sciences, 13 March 2024. ([1671, Kerttula & Heiskanen, 2024](29_references.md#source-1671))
50. **National Institute of Standards and Technology.** *Isobaric Properties for Water, NIST Chemistry WebBook, SRD 69.* NIST. ([1643, NIST, n.d.](29_references.md#source-1643))
51. **Dow (2019).** *DOWFROST Heat Transfer Fluid, Technical Data Sheet (Form No. 180-01314-1019).* The Dow Chemical Company. ([1644, Dow, 2019](29_references.md#source-1644))
52. **Mann, T. (2024).** *One rack. 120kW of compute. Taking a closer look at Nvidia's DGX GB200 NVL72 beast.* The Register, 21 March 2024. ([1625, Mann, 2024](29_references.md#source-1625))
53. **European Commission (2024).** *Commission Delegated Regulation (EU) 2024/1364 of 14 March 2024 on the first phase of the establishment of a common Union rating scheme for data centres.* Official Journal of the European Union, L series, 17.5.2024. ([1668, European Commission, 2024](29_references.md#source-1668))
54. **European Parliament and Council of the European Union (2023).** *Directive (EU) 2023/1791 of 13 September 2023 on energy efficiency and amending Regulation (EU) 2023/955 (recast).* Official Journal of the European Union, L 231, 20.9.2023. ([1669, European Union, 2023](29_references.md#source-1669))
55. **European Parliament and Council of the European Union (2024).** *Regulation (EU) 2024/573 of 7 February 2024 on fluorinated greenhouse gases.* Official Journal of the European Union, L series, 20.2.2024. ([1670, European Union, 2024](29_references.md#source-1670))
56. **Shehabi, A., Smith, S., Hubbard, A., Newkirk, A., Lei, N., Saddik, A. B., Holecek, B., Koomey, J., Masanet, E. and Sartor, D. (2024).** *2024 United States Data Center Energy Usage Report (LBNL-2001637).* Lawrence Berkeley National Laboratory. ([1635, Shehabi et al., 2024](29_references.md#source-1635))
57. **Meta (2025).** *Advancing Water Stewardship in Our Data Center Communities.* Meta Newsroom, 17 December 2025. ([1681, Meta, 2025](29_references.md#source-1681))
58. **Solomon, S. (2024).** *Sustainable by design: Next-generation datacenters consume zero water for cooling.* Microsoft Cloud Blog, 9 December 2024. ([1634, Solomon, 2024](29_references.md#source-1634))
59. **NVIDIA (2026).** *NVIDIA DGX VR NVL72 User Guide* (5 November 2026). NVIDIA Corporation. ([1611, NVIDIA, 2026](29_references.md#source-1611))
60. **Huntington, J. & Tu, M. (2025).** *800 VDC Architecture for Next-Generation AI Infrastructure.* NVIDIA white paper (PDF metadata creation date 9 October 2025; the document carries no printed date). ([1647, Huntington & Tu, 2025](29_references.md#source-1647))
61. **Choukse, E. et al. (2025).** *Power Stabilization for AI Training Datacenters.* arXiv:2508.14318v2 [cs.AR], 21 August 2025 (authors from Microsoft, OpenAI and NVIDIA). ([1654, Choukse et al., 2025](29_references.md#source-1654))
62. **Dimitrov, R., Petty, H., Srivastava, N. and Blake, M. (2025).** *How New GB300 NVL72 Features Provide Steady Power for AI.* NVIDIA Technical Blog, 28 July 2025 (updated 27 August 2025). ([1653, Dimitrov et al., 2025](29_references.md#source-1653))
63. **NERC (2025).** *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions.* NERC (PDF creation date 8 January 2025). ([1655, NERC, 2025](29_references.md#source-1655))
64. **Texas RE (2026).** *Large Load Risk.* Texas Reliability Entity newsletter, August 2026. ([1657, Texas RE, 2026](29_references.md#source-1657))
65. **ENTSO-E (2025).** *ENTSO-E position on the need for national connection requirements to ensure EU power system stability.* ENTSO-E, 22 December 2025. ([1658, ENTSO-E, 2025](29_references.md#source-1658))
66. **Wood Mackenzie (2025).** *Mind the gap: tackling supply-chain challenges in the electric T&D sector.* Wood Mackenzie, 15 October 2025. ([1659, Wood Mackenzie, 2025](29_references.md#source-1659))
67. **Joint Research Centre (2025).** *Clean Energy Technology Observatory: Electricity Grids in the European Union, 2025 Status Report on Technology Development, Trends, Value Chains and Markets.* Publications Office of the European Union, Luxembourg, JRC144103, doi:10.2760/7561135. ([1660, Joint Research Centre, 2025](29_references.md#source-1660))
68. **Linesight (2026).** *Supply chain, Industry trends and supply chain dynamics 2026: Americas.* Linesight (Q2 2026 survey; URL path 'cmi-2026-june'). ([1661, Linesight, 2026](29_references.md#source-1661))
69. **Linesight (2026).** *Supply chain, Industry trends and supply chain dynamics 2026: Europe.* Linesight (Q2 2026 survey; URL path 'cmi-2026-june'). ([1662, Linesight, 2026](29_references.md#source-1662))
70. **European Parliament and Council (2015).** *Directive (EU) 2015/2193 of 25 November 2015 on the limitation of emissions of certain pollutants into the air from medium combustion plants.* Official Journal of the European Union. ([1664, European Union, 2015](29_references.md#source-1664))
71. **Green Mountain (2026).** *Cooling.* Green Mountain AS, Technology pages. ([1676, Green Mountain, 2026](29_references.md#source-1676))
72. **Meta (2015).** *Lulea Facebook Data Center Cooling Fans* (media gallery, 21 May 2015). Meta Newsroom. ([1680, Meta, 2015](29_references.md#source-1680))
73. **Google (2026).** *Data center efficiency: power usage effectiveness.* Google Data Centers. ([1679, Google, 2026](29_references.md#source-1679))
74. **SMHI (2026).** *Lufttemperatur, Stockholm-Observatoriekullen A (station 98230), hourly corrected archive 1996-10-01 to 2026.* Swedish Meteorological and Hydrological Institute, open data. ([1666, SMHI, 2026](29_references.md#source-1666))
75. **SMHI (2026).** *Lufttemperatur, Luleå-Kallax Flygplats (station 162860), corrected archive 1945 to 2026.* Swedish Meteorological and Hydrological Institute, open data. ([1667, SMHI, 2026](29_references.md#source-1667))
76. **Kabbani, H. (2025).** *Project Deschutes: A 2MW CDU.* Invited presentation, ARPA-E COOLERCHIPS meeting, St Louis, 20 to 21 November 2025. ([1631, Kabbani, 2025](29_references.md#source-1631))
77. **CSC and Loiste Lämpö (2020).** *The waste energy of LUMI supercomputer produces 20 percent of the district heat of the city of Kajaani.* LUMI supercomputer, news, 20 May 2020. ([1672, CSC and Loiste Lämpö, 2020](29_references.md#source-1672))
78. **Schöne, B. (2025).** *Jülich supercomputer Jupiter starts trial operation.* heise online (iX Magazin), 4 April 2025. ([1675, Schöne, 2025](29_references.md#source-1675))
