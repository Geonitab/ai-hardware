# Establishing a data centre: site, grid, permits and time {#establishing-a-data-centre}

A data centre serves its first production workload when a building, a power connection, cooling plant, network and chips exist at the same time, and the slowest of them sets the date. This chapter works on **L4 Facility** and **L5 Energy**: the shell, plant and permits are L4, and the grid connection and its queue are L5, which is where the thesis of this book places the **binding constraint** (Chapter 2) at present. It tests **T3**, buildings are slower than chips, and bears on **T0**, the claim that the binding constraint moves. Two terms are the chapter's own. *Time to service* is the number of years from the decision to establish capacity to the first production workload on it; it is not the serving latency of Chapter 14. A *system generation* is a rack-scale system named in a vendor's roadmap, such as GB200 NVL72, GB300 NVL72 and Vera Rubin NVL72; GB300 is a refresh within the Blackwell architecture, so counting architectures alone gives about half as many generations. Grades are those of the book (Chapter 2): statutes and regulators' texts E2, operator-stated times and vendor-reported statements E4, broker, press and third-party estimates E5. Statements about the future carry *observable*, *expected* or *speculation*, as in *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)). Law is stated as of 2026-12-04 and 2027-01-01 as organisational and architectural implications, not legal advice.

*Research question: In Sweden and in six comparison countries (Norway, Finland, Denmark, Ireland, the Netherlands and Germany), which step sets the time to service of a new data centre, and how does that time compare with the turnover of chips?*

*Answer in brief: Where a connection needs a new station on the Swedish transmission grid (a combined need of at least 100 MW), the operator-stated phases sum to about 4.5 to 7.5 years, against a shell with permit at about 1.5 to 3.4 years. The intervals start at different events, so this compares ranges and not one project, and two Nordic sites announced at 9 to 21 and 17 months leave open whether their connections existed beforehand. For regional connections above 5 MW the ranges overlap and either can set the time; below 5 MW no published time was found. Queue rules for large loads are being rewritten in every country examined, at different legal stages and not in one direction. Published permit figures are statutory limits or averages and the detaljplan is unmeasured, so permits are not ranked. Vendors state an annual cadence of system generations (expected) and buyers account for equipment over longer periods, so T3 is supported against the vendor cadence at the connection and weakened for the building and against buyer replacement. The chapter does not measure the time to service of rented capacity.*

![Time from the decision to build to the first production workload, with the operator-stated Swedish transmission path and the number of system generations that pass on it](images/diagram_17_site_to_first_token.png)

*Figure 17.1: From decision to first production workload. The right-hand path is the Swedish transmission path as Svenska kraftnät states its phases, from the start of its investigation; the queue wait is not measured by any operator. The sum of 4.5 to 7.5 years and the count of generations (at an assumed cadence of one a year) are this book's arithmetic. The shell range is a broker and press estimate (E5) and starts at a different event.*

## The sequence and its record

The sequence has seven stages: site and plan, connection request and queue, permits, grid construction, shell and plant, fit-out and commissioning, and first production workload. Most run in parallel; the gates are that nothing is energised before the grid works finish and nothing is built before its permit. Table 17.1 gives the duration each source states. A blank is a finding: no national figure for a Swedish *detaljplan* (detailed development plan) was found in a primary source, and the chapter supplies none.

*Table 17.1: Time per stage, as stated by the sources (as of 2026-12-04).*

| Stage | Duration stated | Source and date | Grade | Limitation |
|---|---|---|---|---|
| Detaljplan | No national figure found | PBL 4 kap. 2 § ([1721, Sveriges riksdag, 2026](29_references.md#source-1721)) | E2 | The statute sets no time; whether a site needs a new plan is for the municipality |
| Bygglov (building permit) | Ten weeks from a complete application, extendable once by at most ten weeks | PBL 9 kap. 99 § ([1721, Sveriges riksdag, 2026](29_references.md#source-1721)) | E2 | A statutory limit, not a realised time; the clock starts at a complete application |
| Environmental notification | Start no earlier than six weeks after notification | Miljöbalken 9 kap. 6 c § ([1722, Sveriges riksdag, 2026](29_references.md#source-1722)) | E2 | A minimum wait, not a decision time |
| Concession for a new line (Ei) | 9 to 20 months on average (2024); average handling cut from 17 to 10 months over 2020 to 2025 | Ei ([1725, Energimarknadsinspektionen, 2026](29_references.md#source-1725)) ([1726, Energimarknadsinspektionen, 2026](29_references.md#source-1726)) | E2, E4 | All concession cases; the two figures cover different cases and years |
| Svk preliminary notice | Typically within 12 months of the start of the investigation; mean 23 months from an approved application in 2025 (median 20; quartiles 11 and 38) | Svk ([1709, Svenska kraftnät, 2025](29_references.md#source-1709)) ([1727, Affärsverket svenska kraftnät, 2026](29_references.md#source-1727)) | E4 | Different starting points; all customer types; queue wait excluded; "within" is a ceiling |
| Regional grid (Ellevio, above 5 MW) | Indication 3 to 6 months; investigation starts 3 to 6 months later; notice 3 to 12 months after that; construction 1.5 to 4 years | Ellevio ([1717, Ellevio, 2026](29_references.md#source-1717)) | E4 | All connections above 5 MW, not data centres; page undated; nothing published below 5 MW |
| Svk station | Project and procurement 1.5 to 2.5 years (4 to 5 with new lines); construction 2 to 4 years | Svk ([1709, Svenska kraftnät, 2025](29_references.md#source-1709)) | E4 | A typical example for a medium-sized connection; no queue wait, no concession time |
| Svk line project | About 8.5 years in 2025 (14.5 in 2021), of which about 2.5 external | Svk annual report ([1727, Affärsverket svenska kraftnät, 2026](29_references.md#source-1727)) | E4 | A template indicator for line projects, not for customer connections |
| Constrained European regions | A few years to more than a decade | ENTSO-E ([1770, ENTSO-E, 2026](29_references.md#source-1770)) | E5 | A range from third-party estimates, not a measured mean |
| Shell and plant | 2 to 3 years to come online; first Abilene building about 16 months from land clearing; xAI claim of 122 days | JLL, Epoch, Fortune ([1790, JLL, 2024](29_references.md#source-1790)) ([1777, Epoch AI, 2026](29_references.md#source-1777)) ([1779, Fortune, 2024](29_references.md#source-1779)) | E5, E5, E4 | Interview, satellite inference and an operator claim; start points differ or are not stated |

The chip side is a cadence, not a duration. Table 17.2 lists what the ledger holds; vendor statements about shipments and roadmaps are graded E4 here, and a roadmap item is *expected* with the vendor named.

*Table 17.2: System generations in the record (as of 2026-12-04).*

| Item | Date and status | Source | Grade | Limitation |
|---|---|---|---|---|
| NVIDIA annual rhythm | Stated at GTC, March 2025; *announced* | ([1784, NVIDIA, 2025](29_references.md#source-1784)) | E4 | A statement of intent, not a delivery record |
| GB200 NVL72, GB300 NVL72 | Shipped 2024 and 2025 per NVIDIA; *shipped* | ([1782, Bhargava et al., 2026](29_references.md#source-1782)) | E4 | Vendor statement; GB300 is a refresh within one architecture |
| Vera Rubin NVL72 | "In full production, on track to ship in the second half of 2026" (16 March 2026); production shipments "set to begin starting this fall" (31 May 2026); *announced* | ([1782, Bhargava et al., 2026](29_references.md#source-1782)) ([1783, NVIDIA, 2026](29_references.md#source-1783)) | E4 | No delivery count or customer confirmation in the ledger |
| Rubin Ultra, Kyber NVL144 | Second half of 2027 in the 2025 announcement; *announced* | ([1784, NVIDIA, 2025](29_references.md#source-1784)) ([1782, Bhargava et al., 2026](29_references.md#source-1782)) | E4 | The 2025 live-update text contradicts itself; the 2026 pages give no year |
| Rosa-Feynman systems | 2028 as reported; *announced* | ([1785, The Next Platform, 2026](29_references.md#source-1785)) | E5 | Secondary; no NVIDIA page with a year was found |
| AMD Instinct | Annual cadence extended through 2030; MI500 in 2027, MI600 in 2028; MI400 and Helios launched per AMD (23 July 2026) | ([1786, AMD, 2025](29_references.md#source-1786)) ([1787, AMD, 2026](29_references.md#source-1787)) | E4 | Roadmap; shipping volumes not verified |
| Google Ironwood (TPU) | General availability announced on 6 November 2025 as "in the coming weeks"; *announced* | ([1788, Vahdat & Lohmeyer, 2025](29_references.md#source-1788)) | E4 | No page confirming availability was opened; two reference generations only |

Site selection runs ahead of both tables. In the FLAP-D markets (Frankfurt, London, Amsterdam, Paris, Dublin), greenfield rose from 8 to 39 per cent of the 2026 to 2028 pipeline, hyperscale sites lie on average 175 km from a hub city (46 km before), and prime powered land cost EUR 2.26 million per MW against EUR 1.24 million in 2021 (E5) ([1776, JLL, 2026](29_references.md#source-1776)). Svenska kraftnät (Svk) states that locating where capacity exists is the faster route and publishes an indicative capacity map by county ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)) ([1711, Svenska kraftnät, 2026](29_references.md#source-1711)). The tax reduction on electricity used in a Swedish data centre (*datorhall*) ended on 1 July 2023 ([1719, Skatteverket, 2026](29_references.md#source-1719)) ([1703, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1703)). Climate and cooling are Chapter 16's subject, heat reuse and the waste-heat duty of Directive (EU) 2023/1791, Article 26(6), Chapter 19's ([1792, European Union, 2023](29_references.md#source-1792)).

## Proposition 1. Where a new transmission station is needed, the connection sets the time to service

**Sweden has three grid tiers.** Svk is the system-responsible authority for the 400 kV and 220 kV transmission grid; most connections go to regional and local grids. A new transmission station is considered only for a combined need of at least 100 MW (220 kV) or 300 MW (400 kV), and connection is first sought through an existing connection point ([1709, Svenska kraftnät, 2025](29_references.md#source-1709)). The concession holder must connect on objective, non-discriminatory and reasonable terms, may depart from the duty where free capacity is lacking, and must connect within reasonable time, over two years only if necessary given the scope and technical design of the connection (Ellagen 4 kap. 1, 2 and 5 §§) ([1701, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1701)). The regulator Energimarknadsinspektionen (Ei) reads two years as the main rule and a longer time as a departure unless the company has evaluated all measures within its control, flexible resources included ([1712, Energimarknadsinspektionen, 2025](29_references.md#source-1712)). Ellevio's 1.5 to 4 years for grid construction and Svk's 2 to 4 years for a station lie partly above that main rule; the statute allows this where necessary, and whether a given connection meets the test is not examined here ([1717, Ellevio, 2026](29_references.md#source-1717)) ([1709, Svenska kraftnät, 2025](29_references.md#source-1709)).

**The queue is large against the system it joins.** On 2026-11-01 the Svk queue for electricity use held 26,700 MW, of which data centres were 8,200 MW (31 per cent, this book's arithmetic), industry 14,200 MW, storage 2,500 MW and other use 1,800 MW ([1705, Svenska kraftnät, 2026](29_references.md#source-1705)). About three quarters of the data-centre queue lay in price area SE3 (6,000 of 8,150 MW, a table of a different date) ([1706, Svenska kraftnät, 2026](29_references.md#source-1706)). Svk has allocated 7,150 MW to use planned before 2035, close to 30 per cent of the national peak of about 25,000 MW ([1704, Svenska kraftnät, 2026](29_references.md#source-1704)). These are maximum applied-for powers, and Svk notes that its tables say nothing about how the power would be used ([1707, Svenska kraftnät, 2026](29_references.md#source-1707)); they are not demand.

**On 2026-12-03 Svk announced that it gives no notices for large loads.** Until 2027-06-30 it gives no new preliminary notices, notices of connection or material changes to offered agreements for withdrawals of 50 MW or more. Signed agreements, reserved capacity and queue positions are unaffected; about 2,750 MW is directly affected and a further 6,900 MW may be. Svk gives the rapidly rising demand from data centres, among others, as the background; the load decides and not the sector, and the exception for users creating matching generation still requires the combined need to be investigated ([1704, Svenska kraftnät, 2026](29_references.md#source-1704)). The notice was one day old at the date of this chapter; its legal form, its relation to the duty to connect and any extension are open (*observable*: the date).

**The intervals, set side by side.** Svk's phases for a medium-sized connection to a new station along an existing corridor are a preliminary notice normally within twelve months of the start of the investigation, 1.5 to 2.5 years of project planning and procurement, and 2 to 4 years of construction ([1709, Svenska kraftnät, 2025](29_references.md#source-1709)). Summed, 1.0 + 1.5 + 2.0 = 4.5 and 1.0 + 2.5 + 4.0 = 7.5 years. The twelve months are a ceiling, so the range is typical and operator-stated, not a bound: with Svk's 2025 25th percentile of 11 months the low is 4.4 years, and the 75th percentile of 38 months (from an approved application, a different start) has no upper limit in the typical example. Table 17.3 gives every interval with its start and end, because they do not match.

*Table 17.3: Intervals compared, with their start and end points (years; this book's arithmetic on stated inputs).*

| Interval | Starts at | Ends at | Grid step inside | Range | Grade |
|---|---|---|---|---|---|
| Svk transmission path, typical example | Start of Svk's investigation | Station energised | Yes | 4.5 to 7.5 (4.4 with an 11-month notice) | E4 |
| Same, observed notice (mean 23 months) | Approved application | Station energised | Yes | 5.4 to 8.4 | E4 |
| Station construction only | Start of construction | Station energised | Yes | 2 to 4 | E4 |
| Regional path above 5 MW, no Svk extension | Request for indication | Construction complete | Yes | 2.25 to 6.0 | E4 |
| Shell, first Abilene building | Land clearing | Building operational | Not stated | 1.33 | E5 |
| Shell, 75 per cent of Abilene campus | Land clearing | 618 MW delivered | Not stated | about 2.25 (27 months) | E5, E4 |
| Shell, JLL interview | Not stated | "Come online" | Not stated | 2 to 3 | E5 |
| Shell range with bygglov time added | Complete bygglov application | Building operational | No | 1.5 to 3.4 | E5 |
| Nebius Lappeenranta, 310 MW | Announcement, 2026-03-31 | First capacity "in 2027" | Unknown | 0.75 to 1.75 | E4 |
| Stargate Norway, 230 MW | Announcement, 2025-07-31 | Target of 100,000 GPUs, end of 2026 | Unknown | about 1.4 | E4 |

Three readings follow. On matched activity, the station's construction (2 to 4 years) and the shell's (1.3 to 3 years) overlap; the grid side adds 2.5 to 3.5 years of investigation, notice, planning and procurement before construction starts, and no source measures the shell's counterpart apart from the bygglov (about 0.2 to 0.4 years). Against a shell range of 1.5 to 3.4 years with the bygglov time added, the lowest grid sum, 4.4 years, is longer on every stated value, but the intervals still start at different events and the chapter does not claim a measured difference for any one project. Scale is comparable: Svk's path applies from 100 MW, and Oracle's figures give about 103 MW per Abilene building (618 MW across six). A hall can serve production before the campus is complete, so the first-building interval is the relevant shell figure.

**Regional connections.** Ellevio's phases for connections above 5 MW sum to 0.25 + 0.25 + 0.25 + 1.5 = 2.25 and 0.5 + 0.5 + 1.0 + 4.0 = 6.0 years, which overlaps the shell range; either can set the time. The sum holds where Svk's grid needs no extension: Vattenfall Eldistribution gives a time and price indication only after Svk's notice where Svk's grid must be extended, and no source quantifies the regional path in that case ([1716, Vattenfall Eldistribution, 2025](29_references.md#source-1716)). Below 5 MW no published process time was found. Energinet says very large connections may take five to ten years (E4) ([1741, Energinet, 2026](29_references.md#source-1741)).

**The counter-position, at its best.** The building is the long pole, because operators build in a year or less and grids are being reinforced fast. Svk reports that notice processing time fell by about a third (no baseline stated) and its line lead time by about 40 per cent from 2021 to 2025, and Ei cut concession handling from 17 to 10 months ([1708, Svenska kraftnät, 2026](29_references.md#source-1708)) ([1727, Affärsverket svenska kraftnät, 2026](29_references.md#source-1727)) ([1726, Energimarknadsinspektionen, 2026](29_references.md#source-1726)). Two Nordic sites above 100 MW point the same way. Nebius announced 310 MW at Lappeenranta on 2026-03-31 with first capacity expected in 2027, 9 to 21 months later (E4) ([1774, Nebius, 2026](29_references.md#source-1774)); OpenAI announced Stargate Norway on 2025-07-31, 230 MW with a target of 100,000 GPUs by the end of 2026, about 17 months (E4, delivery not verified) ([1775, OpenAI, 2025](29_references.md#source-1775)). Either would sit inside the shell range. The ledger cannot say whether their connections existed before the announcements or whether either needed a new station, and an announcement date is not a decision date; this is recorded as open. Bypass is a further answer: Meta's Prometheus campus uses tents, colocation halls and on-site gas turbines by Epoch's account (E5), and xAI's Colossus had a staged initial 150 MW grid service with interim generation ([1778, Epoch AI, 2026](29_references.md#source-1778)) ([1779, Fortune, 2024](29_references.md#source-1779)) ([1780, Data Center Frontier, 2026](29_references.md#source-1780)). The xAI claim of 122 days has no stated start; Fortune implies a site selected in June 2024. The improvement and the bypass are conceded; the pause shows that demand has outrun the improvement.

**Limits.** The proposition is scoped to a site that must obtain new capacity from a station not yet built; Svk says that sites with capacity exist, and no source measures how many new large sites are of the first kind. The phases are operator-stated typical values (E4) and may overlap. No operator in the ledger publishes a queue time in years for data centres, and the cause of the third-party delays in filings (Proposition 4) is not stated.

## Proposition 2. Queue rules for large loads are being rewritten, at different legal stages and not in one direction

A connection queue allocates a scarce good, and its rule decides who gets it: arrival order, pro rata, readiness, purpose or the shape of the load. In all seven countries the allocation to large loads is being changed or has been halted, but the instruments are not alike. Table 17.4 gives each with its legal status as the source states it. By status, two were decided by a regulator (Ireland, the Netherlands), one is a model approved in the Folketing as the operator reports (Denmark), three are measures announced or applied by operators (Svk, Statnett, the Frankfurt operator), one is reported only by trade press (the German maturity cycle), and four are proposed or announced (Fingrid's principles, Statnett's functional requirements, the Svk allocation system, a Norwegian licensing scheme). The kinds differ too: a pause or halt, a readiness test, a pro rata share, a requirement on the load, and in the Netherlands an exclusion of data centres from priority.

*Table 17.4: Connection rules for data centres in the comparison countries (as of 2026-12-04; status as stated).*

| Country | Instrument | Status and date, as stated | Source (grade) |
|---|---|---|---|
| Sweden | Maturity requirements on the queue (2024); pause of notices for loads of 50 MW or more to 2027-06-30; conditional agreements under review; allocation system (*anvisningssystem*) | Pause *announced* by Svk 2026-12-03, legal form open; framework for permanent conditional agreements in consultation (input due 2026-12-04); allocation system *proposed* by Svk | ([1704, Svenska kraftnät, 2026](29_references.md#source-1704)) ([1708, Svenska kraftnät, 2026](29_references.md#source-1708)) ([1714, Energimarknadsinspektionen, 2026](29_references.md#source-1714)) ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)) (E2, E4) |
| Norway | Statnett halts further reservation for data centres; maturity requirements from 100 MW; functional requirements; licensing scheme | Halt introduced by Statnett 2026-11-09, *expected* lifted by 2027-08-01 at the latest; maturity document dated 2026-07-01 (in-force date unconfirmed); functional requirements *proposed*; licensing *announced* by the government (law-firm report) | ([1731, Statnett, 2026](29_references.md#source-1731)) ([1732, Statnett, 2026](29_references.md#source-1732)) ([1736, CMS Kluge, 2026](29_references.md#source-1736)) (E4, E5) |
| Finland | Equal sharing of free capacity among applicants meeting maturity criteria who arrive within two months of the first; offers valid two months | *Proposed* by Fingrid; Energy Authority to confirm; introduction planned for Q1 2027 | ([1739, Fingrid Oyj, 2026](29_references.md#source-1739)) (E4) |
| Denmark | Pause on new agreements 2026-03-02 to 2026-06-03; batches by maturity, progress and grid-friendliness; four priority categories, data centres a starting point in category 4 | Model approved in the Folketing, October 2026, as Energinet states; allocation resumed 2026-11-13; on 2026-11-30 Energinet stated that categories 3 and 4 cannot be connected until the grid is expanded | ([1741, Energinet, 2026](29_references.md#source-1741)) ([1742, Energinet, 2026](29_references.md#source-1742)) ([1745, Energinet, 2026](29_references.md#source-1745)) ([1743, KEFM, 2026](29_references.md#source-1743)) (E4) |
| Ireland | For 10 MVA or more of import capacity, dispatchable on-site or proximate generation or storage matching the capacity; no moratorium | *Decided*, CRU/2025236 of 2025-12-12 | ([1746, Commission for Regulation of Utilities, 2025](29_references.md#source-1746)) (E2) |
| Netherlands | Data centres excluded from the priority framework; first come, first served within a congestion area | *Decided*, ACM decision of 2025-12-02, in force 2026-01-01 | ([1748, Autoriteit Consument en Markt, 2025](29_references.md#source-1748)) ([1749, Netbeheer Nederland, 2026](29_references.md#source-1749)) (E2, E4) |
| Germany | Transmission operators' maturity procedure from 2026-04-01; pro rata allocation by the Frankfurt network operator since 2021 | First cycle results reported 2026-12-01 (trade press); operator practice (slides) | ([1759, Enkhardt, 2026](29_references.md#source-1759)) ([1758, ingenieur.de, 2026](29_references.md#source-1758)) ([1756, Katzenmeyer, 2025](29_references.md#source-1756)) (E5, E4) |

**Sweden.** Svk reports that active queue management shrank the queue, and that the maturity requirements of 2024 alone removed 14,300 MW, of which 12,290 MW was generation and only 2,050 MW withdrawal; it proposes an allocation system alongside the present process ("further work is required") ([1708, Svenska kraftnät, 2026](29_references.md#source-1708)) ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)). Ei says conditional agreements are not a market-based method but can serve efficient grid use, and is adding a framework for permanent ones under Article 6a of Directive 2019/944, inserted by Directive (EU) 2024/1711 (Chapter 18) ([1713, Energimarknadsinspektionen, 2026](29_references.md#source-1713)) ([1714, Energimarknadsinspektionen, 2026](29_references.md#source-1714)) ([1715, European Union, 2024](29_references.md#source-1715)).

The statute changes number on 2027-01-01. Ellagen (1997:857) is repealed by Lag (2026:1282) and Elmarknadslagen (2026:1281) takes over, with the concession rules in Lag (2026:1283) om elektriska ledningar ([1701, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1701)) ([1702, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1702)) ([1796, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1796)). The subject of the reasonable-time rule is worded differently: Ellagen speaks of a grid company (*nätföretag*), Elmarknadslagen of a *systemansvarig*, defined as whoever conducts network operations, except a holder of only a line concession whose line serves a single customer in the same group. Table 17.5 sets the sections side by side; whether the bill explains the change of subject was not checked.

*Table 17.5: Swedish connection law in the two texts (as of 2026-12-04 and as of 2027-01-01).*

| Subject | Until 2026-12-31: Ellagen (1997:857) | From 2027-01-01: Elmarknadslagen (2026:1281) |
|---|---|---|
| Duty to connect on objective, non-discriminatory, reasonable terms | 4 kap. 1 § | 6 kap. 1 § |
| Departure where free capacity is lacking | 4 kap. 2 § | 6 kap. 3 § |
| Reasonable time; over two years only if necessary | 4 kap. 5 § (nätföretag) | 6 kap. 8 § (systemansvarig) |
| Time plan for handling and connection | 4 kap. 8 § | 6 kap. 12 § |
| Information within three months, then quarterly (distribution) | 4 kap. 8 a § | 6 kap. 13 § |
| Disputes to Ei, decided within two months, extendable by two | 4 kap. 13 and 14 §§ | 6 kap. 17 and 18 §§ |
| Concession for a power line | Ellagen 2 kap. 1 § | Lag (2026:1283) 2 kap. 1 § |

No national data-centre strategy had been adopted by 2026-12-04 in any primary source found; the energy minister answered an interpellation on 2026-04-13 by pointing to the AI strategy, Svk's government mission and planned requirements on cost-benefit analysis and waste-heat reuse (*announced*) ([1720, Sveriges riksdag, 2026](29_references.md#source-1720)).

**The comparison countries.** Statnett cites 800 MW of data centres connected, 4,200 MW with reserved capacity, 9,100 MW queued and 18,000 MW further requested, against a maximum consumption just over 25,000 MW, and halts further reservation ([1731, Statnett, 2026](29_references.md#source-1731)). Members of a Storting committee from five parties tabled a proposal to investigate a national licensing system; adoption was not shown ([1733, Stortinget, 2026](29_references.md#source-1733)). Energinet's pause of 2026-03-02 to 2026-06-03 concerned new transmission agreements generally and has ended; on 2026-11-13 it reported room for a further 17 GW of consumption including agreements already signed, against 12 GW now, with "very difficult" prospects for batteries and data centres, and on 2026-11-30 it stated that no capacity is available to categories 3 and 4 ([1742, Energinet, 2026](29_references.md#source-1742)) ([1745, Energinet, 2026](29_references.md#source-1745)). Ireland requires 10 MVA or more of import capacity to be matched by on-site or proximate generation or storage ([1746, Commission for Regulation of Utilities, 2025](29_references.md#source-1746)), and EirGrid assumes constrained 220 kV areas can take connections only from the mid-2030s (an operator planning assumption, E4) ([1747, EirGrid, 2026](29_references.md#source-1747)). ACM excluded data centres from the Dutch priority framework because a data centre can be located in another European country ([1748, Autoriteit Consument en Markt, 2025](29_references.md#source-1748)). In Germany the first maturity cycle is reported (E5) to have received 346 requests for 156 GW and awarded 54 projects, 35 to large batteries (12.4 GW) and 12 to data centres (5.6 GW) ([1759, Enkhardt, 2026](29_references.md#source-1759)); the Frankfurt operator has applied pro rata allocation to requests of 10 MW and above since 2021 ([1756, Katzenmeyer, 2025](29_references.md#source-1756)). The Energy Efficiency Act adds facility duties (§§ 11 and 12; Chapters 19 and 22), and a bill of 2026-06-25 would relax the PUE limits, move the 100 per cent renewable cover from 2027-01-01 to 2030-01-01 and set certification at 1 MW of installed IT power (*proposed*; passage not verified; the current section text could not be re-read on the verification date, so the baseline is read through the bill) ([1755, Bundesregierung, 2026](29_references.md#source-1755)).

**The counter-position, at its best.** Arrival order is predictable and neutral; a readiness test selects for capital and land already held, not for social value, and a priority framework that excludes data centres treats them as location-flexible, as the Dutch regulator does, as the Danish ministry does in placing data centres in category 4 because they are typically not geographically bound ([1743, KEFM, 2026](29_references.md#source-1743)), and as Svk assesses for certain categories of data centres (E4) ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)). That assumption costs a buyer whose workload is latency-bound or residency-bound. The first German cycle does not settle whether readiness favours data centres: batteries took 35 of the 54 awards and data centres 12, and the composition of the 346 requests is not in the source. The Commission's guidance, as Svk reports it, allows frameworks that prioritise data-centre establishment if well motivated and transparent (E4, through Svk) ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)); whether data centres will rank above or below other loads is open. The sources do not say why the operators chose halts rather than maturity tests. The halts and the Danish statement are the evidence for T0 in the Nordic transmission systems.

## Proposition 3. Permits are gates that cannot be skipped, and they now serve as evidence in the queue

Swedish permitting is a chain of separate decisions, none specific to data centres; Chapter 22 holds the detail. Municipalities hold the planning monopoly (PBL 1 kap. 2 §) and assess land with a *detaljplan* where new coherent development needs it (4 kap. 2 §); new construction and extension need a *bygglov* (9 kap. 3 and 9 §§), decided within ten weeks of a complete application, extendable once by up to ten weeks (9 kap. 99 §) ([1721, Sveriges riksdag, 2026](29_references.md#source-1721)). Under Miljöbalken a notifiable activity may start six weeks after notification at the earliest (9 kap. 6 c §); from 2027-07-01 permit applications go to the Land and Environment Court unless the government prescribes another body (*expected*, on a decided instrument) ([1722, Sveriges riksdag, 2026](29_references.md#source-1722)). The Miljöprövningsförordning names no activity code for data centres but covers what they add: combustion plants (permit class B above 20 MW; notification above 500 kW for fuels other than only fossil oil or gas, above 10 MW for those) and cooling plant using ground, water or sewage above 10 MW ([1723, Sveriges riksdag, 2026](29_references.md#source-1723)). A power line needs a concession, which Ei examines (Ellagen 2 kap. 1 and 4 §§; Lag 2026:1283 2 kap. 1 §); Ei reports 9 to 20 months on average ([1701, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1701)) ([1796, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1796)) ([1725, Energimarknadsinspektionen, 2026](29_references.md#source-1725)).

The published figures are statutory decision times from a complete application, a minimum wait and an average, not realised times from first contact, and the one step that may be slowest, the detaljplan, has no figure in the sources. The chapter therefore does not rank permits against the connection; it records what is published.

What the sources show clearly is that permits have become evidence in the queue. Statnett asks for zoned land (zoning to business use is not enough, nor is a statement that rezoning has begun), land rights, municipal permission and documented dialogue on permit times; Fingrid's agreement follows valid permits, per a page extract (E4) ([1732, Statnett, 2026](29_references.md#source-1732)) ([1740, Fingrid Oyj, 2026](29_references.md#source-1740)). The proposed Cloud and AI Development Act would add acceleration zones and a 12-month cap on the permit procedure within them (Articles 10 and 13; Chapter 22) ([1767, European Commission, 2026](29_references.md#source-1767)). A permit can fail on its own account: a Scottish council refused planning permission in principle for an AI data-centre campus in February 2026, against officers' recommendation, after objectors raised emissions, backup power and local planning priorities (trade press, E5, United Kingdom) ([1795, The Register, 2026](29_references.md#source-1795)).

**The counter-position, at its best.** Permits can be the longest and least predictable step, because a local authority can say no and the Swedish step with no figure comes first. The ledger does not exclude this: a site without a detaljplan in an unwilling municipality would be set by the plan. The proposition is limited to the claim that permits are gates and evidence, and the readiness check below starts with the plan for that reason.

## Proposition 4. A build-time claim needs a start point, an end point and a scope

A claim that a facility was built in a stated time has three open terms: where the clock started, what the end meant, and what was included. Epoch's satellite-based timeline for Stargate Abilene gives land clearing on 2024-05-31 and the first building operational around 2025-09-26, about 16 months; on 2026-09-10 Oracle's chief executive said 6 of 8 buildings, 618 MW and 75 per cent of capacity, had been delivered, about 27 months from land clearing, while Epoch estimates 824 MW of IT power ([1777, Epoch AI, 2026](29_references.md#source-1777)). Epoch cut its operational estimate in April 2026 after an Oracle post implied only about 200 MW was operating ([1797, Epoch AI, 2026](29_references.md#source-1797)), so "operational" is uncertain even here; the interval starts after site selection, power studies and permits.

Delay is recorded in filings. CoreWeave's quarterly report of 2026-11-12 refers to delays announced in November 2025 in data centres from a third-party provider, and a credit facility shifts its amortisation start for sites that missed delivery dates ([1772, CoreWeave Inc, 2026](29_references.md#source-1772)). Nebius states that its own sites are on time or ahead and that third-party delivery has slipped, including in New Jersey, moving some capacity from 2026 to the first half of 2027 ([1773, Nebius Group, 2026](29_references.md#source-1773)). These are self-reported by interested parties with no baseline, and none states whether the cause lay in the grid, the shell or equipment, so they do not identify a layer. Announcements give intended dates, not observed ones (Proposition 1).

**The counter-position, at its best.** Modular and prefabricated build will remove the time gap. A vendor study by Schneider Electric with Compass Datacenters, reported by Data Center Frontier, compares 15 hours to install a prefabricated white-space pod with 75.5 hours conventionally, about 80 per cent less on-site time. If on-site labour were the scarce resource and factories worked in parallel with the long-lead steps, pods would pull the shell range down ([1789, Chernicoff, 2026](29_references.md#source-1789)). The report's own caveat limits this: the comparison excludes off-site manufacturing and does not measure total construction or commissioning time; it covers one pod (about 1,000 square feet, up to 1.2 MW) and this account is secondary. Prefabrication moves on-site hours; it does not move the connection, the permit or the plan. It can shorten the shell range where power is in hand, which is conceded.

## Proposition 5. Vendors turn chips over annually, and buyers replace them on longer cycles

Table 17.2 holds an annual rhythm that NVIDIA states and AMD extends through 2030; both are statements of intent, so the count of generations that follows is *expected*, while GB200 NVL72 in 2024 and GB300 NVL72 in 2025 are *observable* as the vendor's own report. At that cadence 4.5 to 7.5 years is four to seven system generations, and a lease of five to fifteen years spans five to fifteen. Counting new architectures only (Blackwell in 2024, Rubin in 2026) gives a cadence of about two years and two to three generations on the transmission path.

Buyers hold chips longer. CoreWeave depreciates data-centre computing equipment over six years (changed from five in 2023), its equipment leases run two years initially, its data-centre leases five to fifteen years (one 393 MW lease sixteen) and its committed customer contracts about five years on a weighted average ([1771, CoreWeave Inc, 2026](29_references.md#source-1771)). An accounting estimate is not an economic life, and depreciation belongs to Chapter 21. The building is expected to last longer: STACK Infrastructure's 2022 white paper says data centres can last 20 to 30 years while the economically productive life often caps at 10 to 15 (E4) ([1791, STACK Infrastructure, 2022](29_references.md#source-1791)).

**The counter-position, at its best.** Chips are replaced faster than the books say, because an accelerator that is no longer competitive on cost per token is obsolete before it is depreciated, and the thesis speaks of replacement in quarters. CoreWeave itself warns that its estimates of useful life may prove inaccurate, and JLL writes that obsolescence can come sooner than expected ([1790, JLL, 2024](29_references.md#source-1790)). The ledger holds no source for replacement in quarters, and none that measures when buyers retire accelerators in practice. The proposition is therefore stated as two comparators, a vendor cadence of about a year (expected) and a buyer accounting life of about six years, with the true replacement cycle between them and unmeasured here.

## Proposition 6. Contractual forms move the queue position and the term, not the time in the market

A buyer can hold the whole sequence (own build), hold the building but not the grid (a lease, wholesale colocation), rent capacity inside another's building (retail colocation, cloud), or rent from a specialised AI cloud provider (a neocloud). The chapter does not measure the time to service of rented capacity: none of the sources gives a delivery time for a renter, and the claim of Proposition 1 is about establishing capacity, not renting it.

*Table 17.6: What the buyer holds, and the time and term evidence (as of 2026-12-04).*

| Form | What the buyer holds | Time and term evidence | Limitation |
|---|---|---|---|
| Own build | Site, queue position, permits, shell | The whole sequence of Table 17.1; Nebius says its own sites are on time or ahead ([1773, Nebius Group, 2026](29_references.md#source-1773)) | Self-reported (E4) |
| Lease, wholesale colocation | The building and an allocation of the provider's capacity | FLAP-D vacancy 6.4 per cent (Frankfurt 3.1 per cent); partial pre-lets the norm ([1776, JLL, 2026](29_references.md#source-1776)); data-centre leases five to fifteen years ([1771, CoreWeave Inc, 2026](29_references.md#source-1771)) | Broker data (E5); one lessee's terms (E2), US-centred; no European wholesale term in the sources |
| Cloud | Reserved or on-demand capacity | No duration in the ledger (cost in Chapter 21) | Not evidenced here |
| Neocloud | A contract with a provider that holds the leases | Weighted-average committed contract about five years; 850 MW active against about 3.1 GW contracted at 2025 year-end ([1771, CoreWeave Inc, 2026](29_references.md#source-1771)) | One provider; contracted is not delivered |

About 27 per cent of contracted power was active at CoreWeave's year-end 2025 (850 of about 3,100 MW, a floor; this book's arithmetic). The rest was contracted and not yet active, and the provider's delay reports (Proposition 4) show that a provider's schedule reaches its customers.

**The counter-position, at its best.** Renting removes the problem: a provider has queued, bears construction risk, and the buyer owns no building that will age. The sources support this for construction risk and building life. They do not show the renter's time to capacity, in either direction: provider delays, partial pre-lets and a Frankfurt vacancy of 3.1 per cent indicate scarcity and slippage, not a duration. Renting changes who holds the queue position and the price (Chapter 21), and whether it also shortens the time is not shown.

## Proposition 7. Operators and EU programmes now ask for evidence of readiness and load, not of the chip

The grid side asks about the land and the load. Statnett's maturity document concerns land, zoning and permits, and none of the maturity items the ledger records concerns the chip generation ([1732, Statnett, 2026](29_references.md#source-1732)). Its planned functional requirements cover disconnection in faults, rate of change of consumption and oscillation, subject to consultation and approval by the regulator RME ([1731, Statnett, 2026](29_references.md#source-1731)). EirGrid records data centres cutting demand rapidly on voltage fluctuations and says the oscillating demand of AI data centres could pose a risk (a risk statement, not an observed AI event) ([1747, EirGrid, 2026](29_references.md#source-1747)). Load swings are Chapter 16's subject.

EuroHPC has selected 19 AI Factories and 13 antennas, among them LUMI in Kajaani, Finland, and MIMER at Linköping University, Sweden ([1764, EuroHPC JU, 2026](29_references.md#source-1764)) ([1765, EuroHPC JU, 2024](29_references.md#source-1765)) ([1766, EuroHPC JU, 2025](29_references.md#source-1766)). The tender for AI Gigafactories (EUROHPC/2026/OP/0008, published 2026-07-30) seeks up to seven, four medium-scale and three large-scale. Phase 2 requires a minimum IT load of 120 MW (Lot 1) and 150 MW (Lot 2), interconnection agreements covering firm capacity and phased expansion (voltage, allocated MVA, energisation milestones), system impact studies, 85 to 90 per cent of grid capacity delivered to IT, and fuel and service agreements for around 48 to 72 hours without the grid. The specifications estimate investment of at least EUR 4 to 5 billion per gigafactory, with an EU contribution of up to EUR 5 billion in total, and set a set-up period of at most 18 months counted from contract signature; EuroHPC's news item counts 18 months from selection in early 2027 ([1761, EuroHPC JU, 2026](29_references.md#source-1761)) ([1763, EuroHPC JU, 2026](29_references.md#source-1763)). No gigafactory had been selected on 2026-12-04; deadlines run to 2027-02-04 and selection is *expected* in early 2027 ([1762, EuroHPC JU, 2026](29_references.md#source-1762)).

The Cloud and AI Development Act proposal (COM(2026) 502, 2026-06-03) is at "awaiting committee decision" in the European Parliament, with no Council position shown; it is a proposal, not law (Chapter 22) ([1767, European Commission, 2026](29_references.md#source-1767)) ([1768, European Parliament, 2026](29_references.md#source-1768)). It aims to obtain all permits, including access to land and energy access, in under 18 months by 2030, and points to a readiness-based queue ([1767, European Commission, 2026](29_references.md#source-1767)). The 18-month permit objective is a target set against operator statements of several years, and no instrument yet binds the operators (*speculation*: a proposal with no stated trend).

**The counter-position, at its best.** Public programmes will create priority: a gigafactory is a political project, and the Commission's guidance, as Svk reports it, allows priority frameworks ([1710, Svenska kraftnät, 2026](29_references.md#source-1710)). This is possible and not shown. No source in the ledger says a gigafactory receives priority in any national queue, and Sweden's 50 MW pause excepts loads that create matching generation, not programmes.

## From evidence to practice

### Worked example: lead time against the chip cadence

The example turns the stated phases into years and generations for the two Swedish paths. The 12-month cadence is an assumption from vendor statements; generations are complete years divided by the cadence, rounded down. Transmission path, from the start of the investigation: notice 1.0 year, project and procurement 1.5 to 2.5, construction 2 to 4. Low 1.0 + 1.5 + 2.0 = 4.5 years; high 1.0 + 2.5 + 4.0 = 7.5 years; 4 to 7 generations. With the 25th-percentile notice of 11 months (0.92 years) the low is 4.42 years. Replacing the typical year by Svk's observed mean of 23 months (1.92 years, a different start) gives 5.4 to 8.4 years and 5 to 8 generations; the 75th percentile of 38 months (3.17 years) with the high values gives 9.7 years, an upper illustration only. Regional path above 5 MW, without a Svk extension: indication 0.25 to 0.5, investigation start 0.25 to 0.5, notice 0.25 to 1.0, construction 1.5 to 4.0; low 2.25 years, high 6.0 years; 2 to 6 generations. Agreement periods and queue waits are excluded on both paths. The shell is 1.33 years for a first building, about 2.25 for 75 per cent of a campus, and 1.52 to 3.38 years with the bygglov time of 0.19 to 0.38 years added to the 1.33 to 3.0 range.

```yaml
# Illustrative lead-time model (Chapter 17). Inputs are cited or marked assumption.
model_id: LTM-17-01
as_of: 2026-12-04
cadence_months: 12            # assumption from vendor statements (E4, expected)
generations_rule: floor(years / (cadence_months / 12))
paths:
  svk_transmission:           # Svk typical example from the start of the investigation (E4)
    stages_years:
      notice:        {low: 1.0, high: 1.0}   # "within twelve months": a ceiling
      project:       {low: 1.5, high: 2.5}
      construction:  {low: 2.0, high: 4.0}
    total_years: {low: 4.5, high: 7.5}
    generations: {low: 4, high: 7}
    sensitivity:
      notice_11_months: {low: 4.42}
      notice_mean_23_months: {low: 5.42, high: 8.42, generations: [5, 8]}
      notice_38_months_upper: {high: 9.67}
  regional_grid_no_svk_extension:   # Ellevio, above 5 MW (E4); the extension case is not quantified
    stages_years:
      indication:    {low: 0.25, high: 0.5}
      investigation: {low: 0.25, high: 0.5}
      notice:        {low: 0.25, high: 1.0}
      construction:  {low: 1.5, high: 4.0}
    total_years: {low: 2.25, high: 6.0}
    generations: {low: 2, high: 6}
shell_years:                  # E5, start points differ from the grid paths
  first_building: 1.33        # Epoch, land clearing to operational
  campus_75_percent: 2.25     # Epoch and Oracle, land clearing to 618 MW delivered
  jll_range: {low: 2.0, high: 3.0}
  with_bygglov_time: {low: 1.52, high: 3.38}
excluded: [queue wait, concession time, agreement periods, detaljplan time]
```

### Practical guide: site-readiness check

**Purpose.** To establish, before any commitment to a site, lease or chip, whether a site can deliver power and permits in time for the system generation it is meant to serve, and to hold the evidence a grid operator, regulator or funder would ask for. The product is a site-readiness record (SRD), the chapter's codified artefact, kept in version control beside the decision records of *Architecture as Code*, Chapter 4 ([1, Nordqvist, 2025](29_references.md#source-1)).

**Roles.** The infrastructure architect owns the record; the facilities lead supplies shell, plant and fibre evidence; the energy lead or colocation provider the connection evidence; legal counsel zoning and permits; procurement the contract form; the communications lead the community record.

**Steps.**

1. Set the load envelope in stages: MW per stage, date needed, the share that can accept curtailment (batch and training work can, production work less so) and the rack-power step the facility is designed for (Chapter 16).
2. Establish connection status with dates: request, indication, investigation, preliminary notice. Ask for the time plan and, for a distribution company, the quarterly information (Ellagen 4 kap. 8 and 8 a §§ until 2026-12-31; Elmarknadslagen 6 kap. 12 and 13 §§ from 2027-01-01) ([1701, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1701)) ([1702, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1702)). At 50 MW or more, record the position under Svk's pause; note any stage below 5 MW, where no published time exists.
3. Store the operator's written confirmation of queue position and name the kind of list (waiting list or connection list; pro rata or readiness).
4. Record land and zoning: the detaljplan and whether it permits the use, land rights, the municipality's written position, and the dialogue on permit times that Statnett asks for. Give the detaljplan status an owner and a date.
5. Keep a permit tracker: authority, date of complete application and stated time for bygglov, environmental notification or permit (combustion or cooling plant over the thresholds), line concession and any Natura 2000 permit; mark the detaljplan time unknown.
6. Record fibre and heat: two physically separate fibre routes as a default, adapted to the service; the heat operator's letter on reception capacity; whether Article 26(6) of Directive (EU) 2023/1791 applies (above 1 MW rated energy input). Distance and temperature are set in Chapter 25 and nowhere else; Chapter 19 holds the reuse concept.
7. Keep the community record: consultations, objections, answers.
8. Assemble the maturity pack listed in the SRD, adding what a tender would require (Proposition 7).
9. Set the latest date on which the system generation can be fixed without moving energisation. Review the record every quarter and whenever Svk, Ei or the grid company changes a rule.

**Artefact.** SRD-NR-1701 is Nordvik's record for its candidate site, in the field conventions of SRD-NR-1601 in Chapter 16 (illustrative; sizes and dates are assumptions; `needed_by` dates are chosen inside the modelled regional range of 2.25 to 6.0 years from the review date).

```yaml
record: SRD-NR-1701
status: illustrative
readiness: draft            # draft | evidenced | gated | released
subject: "candidate site 1, staged load"
reviewed: 2026-12-04
review_trigger: "each quarter, or when Svk, Ei or the grid company changes a rule"
site: {municipality: not stated in the book}
load:                       # all values are assumptions
  stages_mw:
    - {stage: 1, mw: 3, needed_by: 2029-12, published_process_time: "none below 5 MW"}
    - {stage: 2, mw: 6, needed_by: 2031-12, published_process_time: "Ellevio, above 5 MW"}
  curtailable_share: 0.3
  rack_kw_envelope: {design_max: 227, source: "Schneider reference design, E4; Chapter 16"}
power:
  grid_company: not stated in the book
  request_date: null
  indication: requested
  investigation: null
  preliminary_notice: null
  queue: {position_confirmed: null, list_kind: null}
  time_plan_received: false
  quarterly_info_received: false
  conditional_terms_accepted: null
  svk_pause_applies: false   # below 50 MW; confirm if the regional grid needs more from Svk
land_zoning:
  detaljplan: {in_force: null, permits_use: null, time_known: false}
  land_rights: null
  municipal_position: null
permits:
  bygglov: {applied: null, limit_weeks: 10}
  environmental: {needed: [cooling_plant_over_10_MW, combustion_plant_over_threshold], checked: false}
  concession_own_line: {needed: null}
  natura_2000: {needed: null}
fibre: {routes_separate: 2, evidenced: false}
heat_sink:
  network_within_reach: true # from the profile; distance and temperature: Chapter 25
  operator_letter: null
  eed_art_26_6_applies: assumed   # rated energy input assumed above 1 MW at both stages
community: {consultation_held: false}
maturity_evidence: [zoned land and land rights, municipal permission, dialogue on permit times, staged load description with curtailment terms]
open_items:                 # every null above needs an owner and a date (dates illustrative)
  - {field: land_zoning.detaljplan, owner: legal_counsel, due: 2027-02-28}
  - {field: power.request_date, owner: energy_lead, due: 2027-01-31}
  - {field: permits.natura_2000, owner: legal_counsel, due: 2027-03-31}
decision_gates: {chip_bind_latest: null, review_every_months: 3}
```

**Definition of done.** Every field holds a dated document reference or is null with an owner and a date in `open_items`; the grid company has confirmed the position in writing; the detaljplan status has an owner and a date; the permit tracker names an authority and a date for each item; the binding date is set against the grid company's time plan; and a reviewer who did not write the record can say from it alone which item is slowest, or that the slowest, the detaljplan, is unmeasured.

## What this means

*These are this book's conclusions from the evidence above, not findings of any source.*

**T3, tested against its falsifier.** The plan states that T3 would be shown wrong by facilities delivered faster than the replacement cycle of the chips they were built for. The ledger holds two such cycles and none for replacement in quarters. Against the vendors' annual cadence (expected), nothing in the ledger was delivered faster than a year, and the transmission path (4.4 to 7.5 years), the regional path (2.25 to 6.0) and a shell with its bygglov time (1.5 to 3.4) are all slower: T3 is supported on that comparator, most strongly at the connection. Against the buyer's six-year accounting life at CoreWeave, the regional path and the shell are faster and only the transmission path is of the same order or slower, so the falsifier is met for the building and the regional connection and T3 is weakened. The result is that T3 is supported against the vendor cadence at the connection, weakened for the building and against buyer replacement, and open overall, because the evidence does not fix which replacement cycle the thesis means. The judgement belongs to Chapter 26.

**T0, scoped.** What the evidence supports is narrower than the thesis. Statnett's halt (2026-11-09), Svk's pause (2026-12-03) and Energinet's statement of 2026-11-30 show that allocation of grid capacity to new large loads is where the limit now shows in three Nordic transmission systems; Energinet's earlier pause was general and ended. That is L5 Energy at the connection, with the shell, plant and permits in L4 Facility. It is not shown for leading deployments: the delay reports of CoreWeave and Nebius do not identify the layer, on-site generation bypasses the connection at Prometheus and in part at Colossus, and the chapter holds no comparison across generations, which T0's falsifier requires. T0 is supported for grid allocation to new large loads in the Nordic cases and open for leading deployments; Chapter 26 judges it.

**Where the 4.5 to 7.5 years apply.** The evidence is for sites of at least 100 MW that need a new transmission station. For regional connections it is Ellevio's published times above 5 MW, 2.25 to 6.0 years, where either the grid or the building can set the time, and it says nothing below 5 MW. A buyer below that size, such as Nordvik's first stage, cannot draw the order of decisions from the strong case.

**The order of decisions, as the book's inference.** From the grid evidence the book infers this sequence. First the site and the power request, staged in MW, with the evidence that the maturity tests of Table 17.4 ask for, because the queue is where time is spent and readiness is judged. Second the permits, in parallel, because they are gates and now evidence. Third the shell and plant, designed for steps in rack power (Chapter 16). Last the system generation, bound at the latest date that does not move energisation. Three limits apply. No source documents a buyer who bound the chip late, an operator that accepts a staged request without a chip specification, or the cost of stranded capacity. NVIDIA states that the facility interface of its MGX racks is meant to hold across generations (a 45 °C warm-water inlet, liquid-cooled busbars of up to 5,000 A, shared key components with Kyber; E4, *announced*, covering the MGX family and not Kyber's power) ([1782, Bhargava et al., 2026](29_references.md#source-1782)), but Chapter 16 reports that rack distribution is expected to move from 54 V towards higher-voltage DC from 2027 with the topology unsettled, so the interface is not assumed stable. And where chips and not sites are scarce, the chip date drives the schedule (Chapter 20). A buyer who cannot wait several years has three routes the sources support: locate where capacity exists (Svk's advice and capacity map), rent from a provider that has queued (the renter's time is unmeasured), or accept conditional connection if the load can be curtailed.

What would change this reading: a Swedish allocation system or permanent conditional agreements that shorten the path (*speculation* on timing; none adopted); an end to Svk's pause on 2027-06-30 with a measured fall in notice times (*observable* date, outcome unknown); adoption of the Act's acceleration zones (*speculation* on timing); a record of a Nordic site above 100 MW energised within two years from a new station; and evidence of priority for gigafactories in a national queue (not in the sources).

### Across the usage modes

A reading of the demand side, not a finding.

| Usage mode | What it asks of site, power and time |
|---|---|
| Mode 0 Ambient AI | Served inside products and clouds; the organisation's site decisions are not engaged |
| Mode 1 Conversational assistants | Rented capacity; time to service is the provider's and the exposure is contractual |
| Mode 2 Embedded workplace assistants | As Mode 1; residency and sovereignty can restrict where capacity sits, see *AI Platform and Security*, Chapter 13 ([3, Nordqvist, 2026](29_references.md#source-3)) |
| Mode 3 Agentic work tools | Bursty inference at interactive latency; a fixed estate pays only at stable volume |
| Mode 4 Built AI applications | The mode that justifies an own or colocated estate; needs the staged power request and the binding date |
| Mode 5 Autonomous production agents | Continuous, latency-bound load with little tolerance of curtailment: weakest fit with conditional connection, strongest need for firm capacity and backup; *AI Environment*, Chapter 18 gives the data-centre setting in Europe ([14, Nordqvist, 2026](29_references.md#source-14)) |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region, a regional public authority in Sweden, has no data centre and runs on a regional shared-services platform and a public cloud contract. A district-heating network run by a municipal company lies within reach of its candidate site; distance and temperature are set in Chapter 25 and nowhere else. SRD-NR-1701 above is its record. Its illustrative stages (3 MW and 6 MW) are assumptions: the first lies below the 5 MW line at which Ellevio's published process begins, so no published time covers it, and the second lies above it, where the published times of 2.25 to 6.0 years apply if Svk's grid needs no extension; this book records the gap. Its first actions are to ask the grid company for the time plan and quarterly information that Ellagen 4 kap. 8 and 8 a §§ require until 2026-12-31 and Elmarknadslagen 6 kap. 12 and 13 §§ after, and the municipality for its position on the detaljplan.

Hansa Mutual, an insurer headquartered in Hamburg, keeps a fixed-size inference estate in colocation space in Germany for regulated workloads; the profile gives no size, so SRD-HM-1701 leaves it open. Its provider holds the connection, so the record asks the provider for four things: the energisation date of its capacity; the allocation procedure in its grid area (the Frankfurt operator's pro rata procedure shows what one can look like, if the provider is in that market, which the profile does not state); its position on §§ 11 and 12 EnEfG; and the pre-let commitment and term set against the binding date of the chip. The 227 kW is a vendor design maximum and an assumption for Hansa.

```yaml
# SRD-HM-1701 site-readiness record, Hansa Mutual colocation (illustrative)
record: SRD-HM-1701
status: illustrative
readiness: draft
reviewed: 2026-12-04
provider: {name: not stated in the book, market: Germany}
contract: {form: colocation, term_years: null, pre_let_committed: null}
power:
  provider_connection_agreement_seen: false
  energisation_date_confirmed: null
  allocation_procedure: null      # pro rata | maturity | other, as stated by the provider
load:
  stages_mw: [{stage: 1, mw: null}]   # the profile gives no size; set by the demand profile
  rack_kw_envelope: {design_max: 227}  # assumption; E4 vendor design
obligations_passed_through:
  enefg_11_pue_and_reuse: null
  enefg_12_management_system: null
review: {chip_bind_latest: null, every_months: 3}
```

## Summary

This chapter asked which step sets the time to service of a new data centre in Sweden and in six comparison countries, and how that time compares with the turnover of chips. For **L5 Energy** and **L4 Facility**, the connection sets the time wherever a new transmission station is needed: Svk's stated phases sum to about 4.5 to 7.5 years, four to seven system generations at an assumed annual cadence, against a shell with its permit at about 1.5 to 3.4 years. The intervals start at different events, and two Nordic sites above 100 MW announced at 9 to 21 and about 17 months leave open whether their connections existed beforehand. For regional connections above 5 MW the ranges overlap and either can set the time; below 5 MW nothing is published. The ranges are operator-stated (E4) and summed by this book, and the Swedish detaljplan is unmeasured, so permits are not ranked against the connection.

For the **binding constraint**, the sources support a narrow reading. Statnett halted further reservation for data centres on 2026-11-09, Svk announced on 2026-12-03 that it gives no notices for loads of 50 MW or more until 2027-06-30, and Energinet stated on 2026-11-30 that data centres in categories 3 and 4 cannot be connected until the grid is expanded; the Swedish queue of 26,700 MW is applied-for power, not demand. Queue rules are being rewritten in every country examined, by instruments of different kinds and legal stages, and permits are gates that now serve as evidence in the queue. Prefabrication shortens on-site hours, not the connection; the time to service of rented capacity is not measured here.

**T3** is supported against the vendor cadence at the connection, weakened for the building and against buyer replacement, and open overall: vendors state an annual cadence of system generations (expected), buyers account for equipment over about six years, and the ledger holds no replacement in quarters. **T0** is supported for grid allocation to new large loads in three Nordic transmission systems and open for leading deployments, since the delay reports do not identify the layer. The book infers an order of decisions (site and power first, permits in parallel, a shell designed for steps in rack power, the chip last) and marks it as inference: no case of late binding is in the evidence, and where chips are scarce the chip date drives the schedule. Chapter 18 turns from the connection to the supply behind it: grid, contracts, generation and flexibility.

## Sources

1. **Nordqvist, G. (2025).** *Architecture as Code.* The Transformed Architecture, Book 1, published at aac.geon.se. ([1, Nordqvist, 2025](29_references.md#source-1))
2. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
3. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3, published at aips.geon.se. ([3, Nordqvist, 2026](29_references.md#source-3))
4. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
5. **Sveriges riksdag / Regeringskansliet (2026).** *Ellag (1997:857), consolidated text up to and including SFS 2026:1298 (repealed 2027-01-01 by Lag (2026:1282)).* Svensk författningssamling. ([1701, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1701))
6. **Sveriges riksdag / Regeringskansliet (2026).** *Elmarknadslag (2026:1281), issued 2026-06-18, in force 2027-01-01.* Svensk författningssamling. ([1702, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1702))
7. **Sveriges riksdag / Regeringskansliet (2026).** *Lag (1994:1776) om skatt på energi, consolidated text up to and including SFS 2026:1287.* Svensk författningssamling. ([1703, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1703))
8. **Svenska kraftnät (2026).** *Besked om nya stora elanslutningar pausas för att värna elförsörjningen* (news item, 2026-12-03). Svenska kraftnät. ([1704, Svenska kraftnät, 2026](29_references.md#source-1704))
9. **Svenska kraftnät (2026).** *Information om pågående anslutningsärenden* (queue per 1 November 2026). Svenska kraftnät, Aktörsportalen. ([1705, Svenska kraftnät, 2026](29_references.md#source-1705))
10. **Svenska kraftnät (2026).** *Ansök effekt per elområde* (reviewed 2026-11-10). Svenska kraftnät, Aktörsportalen. ([1706, Svenska kraftnät, 2026](29_references.md#source-1706))
11. **Svenska kraftnät (2026).** *Tilldelad, reserverad och ansökt effekt* (reviewed 2026-11-11). Svenska kraftnät, Aktörsportalen. ([1707, Svenska kraftnät, 2026](29_references.md#source-1707))
12. **Svenska kraftnät (2026).** *Nära 5000 MW nya anslutningar beviljades 2025* (news item, 2026-02-02). Svenska kraftnät. ([1708, Svenska kraftnät, 2026](29_references.md#source-1708))
13. **Svenska kraftnät (2025).** *Principer och vägledning för anslutning till Stamnätet* (2025-07-01). Svenska kraftnät. ([1709, Svenska kraftnät, 2025](29_references.md#source-1709))
14. **Svenska kraftnät (2026).** *Se över anslutningsprocessen till elsystemet och tillträdet till elmarknaden* (regeringsuppdrag, ärende Svk 2025/5008, 2026-04-29). Svenska kraftnät. ([1710, Svenska kraftnät, 2026](29_references.md#source-1710))
15. **Svenska kraftnät (2026).** *Kapacitetskarta transmissionsnätet.* Svenska kraftnät, Aktörsportalen. ([1711, Svenska kraftnät, 2026](29_references.md#source-1711))
16. **Energimarknadsinspektionen (2025).** *Anslutningsprocessen: Ställningstagande Ei2025:02, version 1.0.* Energimarknadsinspektionen. ([1712, Energimarknadsinspektionen, 2025](29_references.md#source-1712))
17. **Energimarknadsinspektionen (2026).** *Effektiva anslutningar till elnäten.* Energimarknadsinspektionen. ([1713, Energimarknadsinspektionen, 2026](29_references.md#source-1713))
18. **Energimarknadsinspektionen (2026).** *Påminnelse: Anmäl dig till EFFEKT-dialogen om permanenta villkorade avtal* (news item, 2026-11-23). Energimarknadsinspektionen. ([1714, Energimarknadsinspektionen, 2026](29_references.md#source-1714))
19. **European Parliament and Council (2024).** *Directive (EU) 2024/1711 amending Directives (EU) 2018/2001 and (EU) 2019/944 as regards improving the Union's electricity market design, Article 2(3) inserting Article 6a of Directive (EU) 2019/944.* Official Journal of the European Union. ([1715, European Union, 2024](29_references.md#source-1715))
20. **Vattenfall Eldistribution (2025).** *Vägledning för anslutning till Vattenfall Eldistributions regionnät* (2025-10-21). Vattenfall Eldistribution AB. ([1716, Vattenfall Eldistribution, 2025](29_references.md#source-1716))
21. **Ellevio (2026).** *Anslutning av större anläggningar till Ellevios regionnät.* Ellevio AB. ([1717, Ellevio, 2026](29_references.md#source-1717))
22. **Skatteverket (2026).** *Energiskatter* (section Datorhallar). Skatteverket. ([1719, Skatteverket, 2026](29_references.md#source-1719))
23. **Sveriges riksdag (2026).** *Nationell plan för nya datacenter, Interpellation 2025/26:414 av Isak From (S), with answer by Minister Ebba Busch, 2026-04-13.* Sveriges riksdag. ([1720, Sveriges riksdag, 2026](29_references.md#source-1720))
24. **Sveriges riksdag (2026).** *Plan- och bygglag (2010:900), consolidated text up to and including SFS 2026:1583.* Svensk författningssamling. ([1721, Sveriges riksdag, 2026](29_references.md#source-1721))
25. **Sveriges riksdag (2026).** *Miljöbalk (1998:808), consolidated text up to and including SFS 2026:2125.* Svensk författningssamling. ([1722, Sveriges riksdag, 2026](29_references.md#source-1722))
26. **Sveriges riksdag (2026).** *Miljöprövningsförordning (2013:251), consolidated text.* Svensk författningssamling. ([1723, Sveriges riksdag, 2026](29_references.md#source-1723))
27. **Energimarknadsinspektionen (2026).** *Frågor och svar om koncessioner, elnätsföretag.* Ei. ([1725, Energimarknadsinspektionen, 2026](29_references.md#source-1725))
28. **Energimarknadsinspektionen (2026).** *Ei fortsätter effektivisera tillståndsprocesserna för att bygga ut elnätet* (14 January 2026). Ei. ([1726, Energimarknadsinspektionen, 2026](29_references.md#source-1726))
29. **Affärsverket svenska kraftnät (2026).** *Årsredovisning 2025* (Ärende 2026/60, 20 February 2026). Svenska kraftnät. ([1727, Affärsverket svenska kraftnät, 2026](29_references.md#source-1727))
30. **Statnett (2026).** *Midlertidige tiltak for fortsatt forsvarlig systemdrift* (9 November 2026). Statnett SF. ([1731, Statnett, 2026](29_references.md#source-1731))
31. **Statnett (2026).** *Modenhetskrav for forbrukstilknytninger ≥ 100 MW* (June 2026). Statnett SF. ([1732, Statnett, 2026](29_references.md#source-1732))
32. **Stortinget (2026).** *Innst. 140 S (2025-2026), Komiteens merknader (datasentre og nasjonalt konsesjonssystem).* Stortinget. ([1733, Stortinget, 2026](29_references.md#source-1733))
33. **CMS Kluge (2026).** *Statnett stanser nye nettreservasjoner for datasentre og regjeringen vil innføre konsesjonsplikt* (9 November 2026). CMS Law. ([1736, CMS Kluge, 2026](29_references.md#source-1736))
34. **Fingrid Oyj (2026).** *Fingridin liittämisperiaatteet, webinaari 13.8.2026.* Fingrid Oyj. ([1739, Fingrid Oyj, 2026](29_references.md#source-1739))
35. **Fingrid Oyj (2026).** *Grid connection agreement phases.* Fingrid Oyj. ([1740, Fingrid Oyj, 2026](29_references.md#source-1740))
36. **Energinet (2026).** *Energinet indfører ny model for større tilslutninger og vil først underskrive nye nettilslutningsaftaler til efteråret* (27 May 2026). Energinet Elsystemansvar A/S, via Ritzau. ([1741, Energinet, 2026](29_references.md#source-1741))
37. **Energinet (2026).** *Energinet vil igen fordele kapacitet i transmissionsnettet* (13 November 2026). Energinet Elsystemansvar A/S, via Ritzau. ([1742, Energinet, 2026](29_references.md#source-1742))
38. **KEFM (2026).** *Fakta om Akutplanens prioriteringsmodel* (one-pager, undated). Klima-, Energi- og Forsyningsministeriet (Danish Ministry of Climate, Energy and Utilities). ([1743, KEFM, 2026](29_references.md#source-1743))
39. **Energinet (2026).** *Ingen kapacitet til fordeling i kategori 3 og 4 – alle veje skal afsøges, for at batterier kan tilsluttes og datacentre få strøm* (30 November 2026). Energinet Elsystemansvar A/S, via Ritzau. ([1745, Energinet, 2026](29_references.md#source-1745))
40. **Commission for Regulation of Utilities (2025).** *Large Energy Users Connection Policy: Decision Paper CRU/2025236 (published 12 December 2025).* Commission for Regulation of Utilities, Dublin. ([1746, Commission for Regulation of Utilities, 2025](29_references.md#source-1746))
41. **EirGrid (2026).** *Data Centre Constrained Area Overview, May 2026 (revision R1, 20 May 2026).* EirGrid plc, Dublin. ([1747, EirGrid, 2026](29_references.md#source-1747))
42. **Autoriteit Consument en Markt (2025).** *Besluit van de Autoriteit Consument en Markt van 2 december 2025 (ACM/UIT/652233) tot wijziging van de tarievenstructuren en voorwaarden ... inzake prioriteringsruimte transportverzoeken, met toelichting.* Staatscourant 2025, 42323, 12 December 2025. ([1748, Autoriteit Consument en Markt, 2025](29_references.md#source-1748))
43. **Netbeheer Nederland (2026).** *Zo werkt het: de wachtlijst voor netcapaciteit (5 June 2026).* Netbeheer Nederland, Den Haag. ([1749, Netbeheer Nederland, 2026](29_references.md#source-1749))
44. **Bundesregierung (2026).** *Entwurf eines Gesetzes zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie, Bundesrat Drucksache 388/26 (25 June 2026).* Bundesrat, Berlin. ([1755, Bundesregierung, 2026](29_references.md#source-1755))
45. **Katzenmeyer, B. (2025).** *Strombedarf von Rechenzentren in Deutschland – quo vadis? (presentation by Mainova AG / NRM Netzdienste Rhein-Main GmbH, ESYS Deep Dive, Frankfurt, 3 December 2025).* Energiesysteme der Zukunft. ([1756, Katzenmeyer, 2025](29_references.md#source-1756))
46. **ingenieur.de (2026).** *Zu wenig Strom für KI: Wie Deutschland jetzt Anschlüsse für Rechenzentren verteilt (8 October 2026).* VDI Verlag, ingenieur.de. ([1758, ingenieur.de, 2026](29_references.md#source-1758))
47. **Enkhardt, S. (2026).** *54 neue Netzanschlüsse im ersten Reifegradverfahren der Übertragungsnetzbetreiber vergeben (1 December 2026).* pv magazine Deutschland. ([1759, Enkhardt, 2026](29_references.md#source-1759))
48. **EuroHPC Joint Undertaking (2026).** *Call for Tenders for the selection of Artificial Intelligence Gigafactory Consortia and the establishment of AI Gigafactories, EUROHPC/2026/OP/0008: Tender Specifications (Ares(2026)7435477, 28 July 2026).* EuroHPC Joint Undertaking, Luxembourg. ([1761, EuroHPC JU, 2026](29_references.md#source-1761))
49. **EuroHPC Joint Undertaking (2026).** *Call for tenders for the selection of Artificial Intelligence Gigafactory consortia and establishment of AI Gigafactories (notices of 5 and 25 November 2026).* EuroHPC Joint Undertaking, Luxembourg. ([1762, EuroHPC JU, 2026](29_references.md#source-1762))
50. **EuroHPC Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call (30 July 2026).* EuroHPC Joint Undertaking, Luxembourg. ([1763, EuroHPC JU, 2026](29_references.md#source-1763))
51. **EuroHPC Joint Undertaking (2026).** *AI Factories.* EuroHPC Joint Undertaking, Luxembourg. ([1764, EuroHPC JU, 2026](29_references.md#source-1764))
52. **EuroHPC Joint Undertaking (2024).** *Selection of the first seven AI Factories to drive Europe's leadership in AI (10 December 2024).* EuroHPC Joint Undertaking, Luxembourg. ([1765, EuroHPC JU, 2024](29_references.md#source-1765))
53. **EuroHPC Joint Undertaking (2025).** *EuroHPC JU selects six additional AI Factories to expand Europe's AI capabilities (10 October 2025).* EuroHPC Joint Undertaking, Luxembourg. ([1766, EuroHPC JU, 2025](29_references.md#source-1766))
54. **European Commission (2026).** *Proposal for a Regulation of the European Parliament and of the Council establishing a framework of measures for strengthening Europe's cloud and AI ecosystem (Cloud and AI Development Act), COM(2026) 502 final, 2026/0138(COD), 3 June 2026.* Publications Office of the European Union, Luxembourg. ([1767, European Commission, 2026](29_references.md#source-1767))
55. **European Parliament (2026).** *Procedure file 2026/0138(COD): Cloud and AI Development Act.* Legislative Observatory, European Parliament, Brussels. ([1768, European Parliament, 2026](29_references.md#source-1768))
56. **ENTSO-E (2026).** *Data centres and the power system: expected trends, challenges and opportunities (May 2026).* European Network of Transmission System Operators for Electricity, Brussels. ([1770, ENTSO-E, 2026](29_references.md#source-1770))
57. **CoreWeave Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended 31 December 2025 (signed 2 March 2026).* U.S. Securities and Exchange Commission filing, hosted by CoreWeave Investor Relations. ([1771, CoreWeave Inc, 2026](29_references.md#source-1771))
58. **CoreWeave Inc. (2026).** *Quarterly Report on Form 10-Q for the quarterly period ended 30 September 2026 (signed 12 November 2026).* U.S. Securities and Exchange Commission filing, hosted by CoreWeave Investor Relations. ([1772, CoreWeave Inc, 2026](29_references.md#source-1772))
59. **Nebius Group (2026).** *Letter to shareholders Q3 2026 (12 November 2026), Exhibit 99.2 to Form 6-K.* U.S. Securities and Exchange Commission. ([1773, Nebius Group, 2026](29_references.md#source-1773))
60. **Nebius (2026).** *Nebius to construct 310 MW AI factory in Finland (31 March 2026).* Nebius newsroom. ([1774, Nebius, 2026](29_references.md#source-1774))
61. **OpenAI (2025).** *Introducing Stargate Norway (31 July 2025).* OpenAI. ([1775, OpenAI, 2025](29_references.md#source-1775))
62. **JLL (2026).** *EMEA data centre mid-year 2026 report (3 August 2026).* JLL Insights. ([1776, JLL, 2026](29_references.md#source-1776))
63. **Epoch AI (2026).** *OpenAI Stargate Abilene (Frontier Data Centers directory, updated 1 November 2026).* Epoch AI. ([1777, Epoch AI, 2026](29_references.md#source-1777))
64. **Epoch AI (2026).** *Meta Prometheus (Frontier Data Centers directory, updated 30 November 2026).* Epoch AI. ([1778, Epoch AI, 2026](29_references.md#source-1778))
65. **Fortune (2024).** *Elon Musk's xAI brings Colossus 100k H100 cluster online (3 September 2024).* Fortune. ([1779, Fortune, 2024](29_references.md#source-1779))
66. **Data Center Frontier (2026).** *xAI's AI Factories: From Colossus to MACROHARDRR in the Gigawatt Era (14 January 2026).* Data Center Frontier. ([1780, Data Center Frontier, 2026](29_references.md#source-1780))
67. **Bhargava, R., Allison, T. and Petty, H. (2026).** *NVIDIA Vera Rubin POD: Seven Chips, Five Rack-Scale Systems, One AI Supercomputer (16 March 2026).* NVIDIA Technical Blog. ([1782, Bhargava et al., 2026](29_references.md#source-1782))
68. **NVIDIA (2026).** *NVIDIA Vera Rubin Ramps Into Full Production to Power Agentic AI Factories Worldwide (31 May 2026).* NVIDIA Newsroom. ([1783, NVIDIA, 2026](29_references.md#source-1783))
69. **NVIDIA (2025).** *GTC 2025 - Announcements and Live Updates (keynote summary).* NVIDIA Blog. ([1784, NVIDIA, 2025](29_references.md#source-1784))
70. **The Next Platform (2026).** *Driving Down The AI System Roadmap With Nvidia (19 March 2026).* The Next Platform. ([1785, The Next Platform, 2026](29_references.md#source-1785))
71. **AMD (2025).** *AMD Cements Data Center Leadership at Financial Analyst Day 2025 (11 November 2025).* AMD Blogs. ([1786, AMD, 2025](29_references.md#source-1786))
72. **AMD (2026).** *AAI 2026: AMD Delivers Full-Stack Compute for the Agentic AI Era (23 July 2026).* AMD Investor Relations press release. ([1787, AMD, 2026](29_references.md#source-1787))
73. **Vahdat, A. & Lohmeyer, M. (2025).** *Announcing Ironwood TPUs General Availability and new Axion VMs to power the age of inference (6 November 2025).* Google Cloud Blog. ([1788, Vahdat & Lohmeyer, 2025](29_references.md#source-1788))
74. **Chernicoff, D. (2026).** *Schneider Electric's AI Factory Strategy Moves Beyond the Modular Data Hall (16 November 2026).* Data Center Frontier. ([1789, Chernicoff, 2026](29_references.md#source-1789))
75. **JLL (2024).** *Why data centers could hit obsolescence sooner than you think (19 March 2024).* JLL Insights. ([1790, JLL, 2024](29_references.md#source-1790))
76. **STACK Infrastructure (2022).** *Aging Data Centers and why enterprises shouldn't retrofit them (white paper, March 2022).* STACK Infrastructure. ([1791, STACK Infrastructure, 2022](29_references.md#source-1791))
77. **European Union (2023).** *Directive (EU) 2023/1791 of the European Parliament and of the Council of 13 September 2023 on energy efficiency (recast), Article 26.* Official Journal of the European Union, consolidated text read through the Publications Office Cellar service (CELEX 32023L1791). ([1792, European Union, 2023](29_references.md#source-1792))
78. **The Register (2026).** *Edinburgh councillors pull the plug on 'green' AI datacenter (10 February 2026).* The Register. ([1795, The Register, 2026](29_references.md#source-1795))
79. **Sveriges riksdag / Regeringskansliet (2026).** *Lag (2026:1283) om elektriska ledningar, issued 2026-06-18, in force 2027-01-01.* Svensk författningssamling. ([1796, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1796))
80. **Epoch AI (2026).** *OpenAI Stargate: where the US sites stand (17 April 2026, update note 23 April 2026).* Epoch AI. ([1797, Epoch AI, 2026](29_references.md#source-1797))
