# Establishing a data centre: site, grid, permits and time {#establishing-a-data-centre}

A data centre serves its first production workload when a building, a power connection, cooling plant, network and chips exist at the same time, and the slowest of them sets the date. This chapter works on **L4 Facility** and **L5 Energy**: the shell, plant and permits are L4, and the grid connection and its queue are L5, which is where the thesis of this book places the **binding constraint** (Chapter 2) at present. It tests **T3**: "Buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip." Its last sentence is the book's inference, not a finding. The chapter also tests **T0(b)**, the present step: for new capacity in named areas the limit lies in the building and the power (Chapter 1's falsifier: such capacity not limited by the grid, the building or the permit). *Time to service* is the number of years from the decision to establish capacity to the first production workload, not the serving latency of Chapter 14; no interval in the record starts at a decision and ends at a workload, so the chapter measures *time to energisation* and names the start and end of each interval. A *system generation* is a rack-scale system named in a vendor's roadmap (GB200 NVL72, GB300 NVL72, Vera Rubin NVL72), and "a new generation about once a year" counts these; architectures alone give about half as many, since GB300 refreshes Blackwell. Verdicts use four words: *supported* (the evidence meets the claim as stated), *consistent* (it fits but does not exclude the alternative), *open* (it does not decide) and *not tested*. Grades are those of the book (Chapter 2): statutes and regulators' texts E2, operator-stated times and vendor-reported statements E4, broker, press and third-party estimates E5; an operator claim reported by the press is E4 on the claim and E5 on the report. Statements about the future carry *observable*, *expected* or *speculation*, as in *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)). Law is stated as of 2026-12-04 and 2027-01-01 as organisational and architectural implications, not legal advice. From Chapter 16: PUE (power usage effectiveness), MGX (NVIDIA's rack family), MaxP (the highest-power Vera Rubin NVL72 profile).

*Research question: In Sweden and in six comparison countries (Norway, Finland, Denmark, Ireland, the Netherlands and Germany), which step sets the time to service of a new data centre, and how does that time compare with the turnover of chips?*

*Answer in brief: Where a connection needs a new station on the Swedish transmission grid (a combined need of at least 100 MW), the operator-stated phases sum to about 4.5 to 7.5 years for a station alone (four to seven system generations) and 7.0 to 10.0 years with new lines (seven to ten), against a shell with permit at about 1.5 to 3.4 years; for a new station of 100 MW or more the lines case is at least as likely. The intervals start at different events, so ranges are compared, not one project, and two Nordic announcements (9 to 21 and 17 months) are candidate falsifiers of T0(b) that stay open. For regional connections above 5 MW either the grid or the building can set the time; below 5 MW no time is published. T3 is supported for the connection against the vendor cadence at sites that wait for a new station, consistent for the shell, and open as stated (Table 17.7). The time to service of rented capacity is not measured.*

![Time from the decision to build to the first production workload, with the operator-stated Swedish transmission path and the number of system generations that pass on it](images/diagram_17_site_to_first_token.png)

*Figure 17.1: From decision to first production workload. The right-hand path is the Swedish transmission path as Svenska kraftnät states its phases, from the start of its investigation; the queue wait is not measured by any operator. The sum of 4.5 to 7.5 years and the count of generations (at an assumed cadence of one a year) are this book's arithmetic. The shell range is a broker and press estimate (E5) and starts at a different event. Illustrative: the book's own arrangement of sources cited in the text.*

## The sequence and its record

The sequence has seven stages: site and plan, connection request and queue, permits, grid construction, shell and plant, fit-out and commissioning, and first production workload. Most run in parallel; the gates are that nothing is energised before the grid works finish and nothing is built before its permit. Table 17.1 gives the duration each source states. A blank is a finding: no national figure for a Swedish *detaljplan* (detailed development plan) and none for stages 6 and 7 was found in a primary source, and the chapter supplies none.

*Table 17.1: Time per stage, as stated by the sources (as of 2026-12-04).*

| Stage | Duration stated | Source and date | Grade | Limitation |
|---|---|---|---|---|
| Detaljplan | No national figure found | PBL 4 kap. 2 § ([925, Sveriges riksdag, 2026](29_references.md#source-925)) | E2 | The statute sets no time; whether a site needs a new plan is for the municipality |
| Bygglov (building permit) | Ten weeks from a complete application, extendable once by at most ten weeks | PBL 9 kap. 99 § ([925, Sveriges riksdag, 2026](29_references.md#source-925)) | E2 | A statutory limit, not a realised time; the clock starts at a complete application |
| Environmental notification | Start no earlier than six weeks after notification | Miljöbalken 9 kap. 6 c § ([926, Sveriges riksdag, 2026](29_references.md#source-926)) | E2 | A minimum wait, not a decision time |
| Concession (Ei) | 9 to 20 months on average from application to decision (2024 statistics); average handling cut from 17 to 10 months over 2020 to 2025 | Ei ([928, Energimarknadsinspektionen, 2026](29_references.md#source-928)) ([929, Energimarknadsinspektionen, 2026](29_references.md#source-929)) | E2, E4 | All concession cases, not only new lines; the two figures cover different cases and years |
| Svk preliminary notice | Typically within 12 months of the start of the investigation; mean 23 months from an approved application in 2025 (median 20; quartiles 11 and 38) | Svk ([914, Svenska kraftnät, 2025](29_references.md#source-914)) ([930, Affärsverket svenska kraftnät, 2026](29_references.md#source-930)) | E4 | Different starting points; all customer types; queue wait excluded; "within" is a ceiling |
| Regional grid (Ellevio, above 5 MW) | Indication 3 to 6 months; investigation starts 3 to 6 months later; notice 3 to 12 months after that; construction 1.5 to 4 years | Ellevio ([922, Ellevio, 2026](29_references.md#source-922)) | E4 | All connections above 5 MW, not data centres; page undated; nothing published below 5 MW |
| Svk station | Project and procurement 1.5 to 2.5 years (4 to 5 with new lines); construction 2 to 4 years | Svk ([914, Svenska kraftnät, 2025](29_references.md#source-914)) | E4 | Svk's "normal" times (section 7.2.3 of its principles); no queue wait, no concession time |
| Svk line project | About 8.5 years in 2025 (14.5 in 2021), of which about 2.5 external | Svk annual report ([930, Affärsverket svenska kraftnät, 2026](29_references.md#source-930)) | E4 | A template indicator for line projects, not for customer connections |
| Constrained European regions | A few years to more than a decade | ENTSO-E ([954, ENTSO-E, 2026](29_references.md#source-954)) | E5 | A range from third-party estimates, not a measured mean |
| Shell and plant | 2 to 3 years to come online; first Abilene building about 16 months from land clearing; separately, xAI's claim of 122 days is for bringing a 100,000-GPU cluster online, not for a shell and plant | JLL, Epoch, Fortune ([969, JLL, 2024](29_references.md#source-969)) ([960, Epoch AI, 2026](29_references.md#source-960)) ([962, Fortune, 2024](29_references.md#source-962)) | E5, E5, E4 on the claim and E5 on the report | Interview, satellite inference and an operator claim reported by the press; start points differ or are not stated |
| Fit-out, commissioning, first production workload (stages 6 and 7) | No figure found | None | Not graded | No source states the interval from energisation to a first production workload; Epoch's "operational" is the nearest, and its own estimate was cut in April 2026 |

The chip side is a cadence, not a duration. Table 17.2 lists what the sources hold; vendor statements about shipments and roadmaps are E4 here, and a roadmap item is *expected*, with the vendor named.

*Table 17.2: System generations in the record (as of 2026-12-04).*

| Item | Date and status | Source | Grade | Limitation |
|---|---|---|---|---|
| NVIDIA annual rhythm | Stated at GTC, March 2025; announced | ([964, NVIDIA, 2025](29_references.md#source-964)) | E4 | A statement of intent, not a delivery record |
| GB200 NVL72, GB300 NVL72 | Shipped 2024 and 2025 per NVIDIA; shipped | ([842, Bhargava et al., 2026](29_references.md#source-842)) | E4 | Vendor statement; GB300 is a refresh within one architecture |
| Vera Rubin NVL72 | NVIDIA states that it has shipped; no delivery count is public. Statements (the basis of the phrase): "in full production, on track to ship in the second half of 2026" (16 March 2026); production shipments "set to begin starting this fall" (31 May 2026); NVIDIA's blog of 30 September 2026 says CoreWeave received its first production racks | ([842, Bhargava et al., 2026](29_references.md#source-842)) ([484, NVIDIA, 2026](29_references.md#source-484)) ([904, Pitts, 2026](29_references.md#source-904)) | E4 | Vendor statements; no delivery count, and the customer's own statement was not opened |
| Rubin Ultra, Kyber NVL144 | Second half of 2027 in the 2025 announcement; announced | ([964, NVIDIA, 2025](29_references.md#source-964)) ([842, Bhargava et al., 2026](29_references.md#source-842)) | E4 | The 2025 live-update text contradicts itself; the 2026 pages give no year |
| Rosa-Feynman systems | 2028 as reported; announced | ([965, The Next Platform, 2026](29_references.md#source-965)) | E5 | Secondary; no NVIDIA page with a year was found |
| AMD Instinct | Annual cadence extended through 2030; MI500 in 2027, MI600 in 2028; MI400 and Helios launched per AMD (23 July 2026) | ([966, AMD, 2025](29_references.md#source-966)) ([967, AMD, 2026](29_references.md#source-967)) | E4 | Roadmap; shipping volumes not verified |
| Google Ironwood (TPU) | Google wrote on 6 November 2025 that Ironwood "will be generally available in the coming weeks"; announced | ([223, Google Cloud, 2025](29_references.md#source-223)) | E4 | The page, re-read on 2026-12-05, is unchanged and does not confirm availability; no other page was found, so the row is not counted as a delivered generation |

Site selection comes first. In the FLAP-D markets (Frankfurt, London, Amsterdam, Paris, Dublin), greenfield rose from 8 to 39 per cent of the 2026 to 2028 pipeline, hyperscale sites lie 175 km from a hub city on average (46 km before) and prime powered land cost EUR 2.26 million per MW (EUR 1.24 million in 2021) (E5) ([959, JLL, 2026](29_references.md#source-959)). Svenska kraftnät (Svk) states that locating where capacity exists is the faster route and publishes an indicative capacity map by county ([915, Svenska kraftnät, 2026](29_references.md#source-915)) ([916, Svenska kraftnät, 2026](29_references.md#source-916)). The tax reduction on electricity used in a Swedish data centre (*datorhall*) ended on 1 July 2023 ([923, Skatteverket, 2026](29_references.md#source-923)) ([908, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-908)). Climate and cooling are Chapter 16's subject, heat reuse and the waste-heat duties of Directive (EU) 2023/1791, Article 26(6) (the duty to utilise waste heat unless that is not technically or economically feasible) and 26(7)(d) (the cost-benefit analysis), Chapter 19's ([971, European Union, 2023](29_references.md#source-971)).

## Proposition 1. Where a new transmission station is needed, the connection is the longest stated interval before energisation

**Sweden has three grid tiers.** Svk runs the 400 kV and 220 kV transmission grid; most connections go to regional and local grids. A new transmission station is considered only for a combined need of at least 100 MW (220 kV) or 300 MW (400 kV), and connection is first sought through an existing connection point ([914, Svenska kraftnät, 2025](29_references.md#source-914)). The concession holder must connect on objective, non-discriminatory and reasonable terms and within reasonable time, over two years only if necessary given the connection's scope and technical design or if there are other special reasons (Ellagen 4 kap. 1, 2 and 5 §§) ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906)). The regulator Energimarknadsinspektionen (Ei) reads two years as the main rule and a longer time as a departure unless the company has evaluated all measures within its control, flexible resources included ([917, Energimarknadsinspektionen, 2025](29_references.md#source-917)). Ellevio's 1.5 to 4 years and Svk's 2 to 4 years of construction lie partly above that rule; whether a given connection meets the necessity test is not examined here ([922, Ellevio, 2026](29_references.md#source-922)) ([914, Svenska kraftnät, 2025](29_references.md#source-914)).

**The queue is large, and Svk gives two peak figures.** On 2026-12-01 the Svk queue for electricity use held 28,250 MW, of which data centres were 8,200 MW (29 per cent, this book's arithmetic), industry 14,450 MW, storage 2,650 MW and other use 2,950 MW ([910, Svenska kraftnät, 2026](29_references.md#source-910)). About 62 per cent of the data-centre queue lay in price area SE3 (5,100 MW), with 2,600 MW in SE2 and 500 MW in SE1 ([911, Svenska kraftnät, 2026](29_references.md#source-911)). Both pages were reviewed on 2026-12-08, and the national page rounds to the nearest 50 MW. Svk has allocated 7,150 MW to use planned before 2035, close to 30 per cent of Sweden's present "highest withdrawal (*högsta effektuttag*), about 25,000 MW" ([909, Svenska kraftnät, 2026](29_references.md#source-909)); its page on allocated capacity calls about 25,000 MW the "topplasttimmen" (peak hour), undated ([912, Svenska kraftnät, 2026](29_references.md#source-912)), and a slide of November 2025 gives "Topplast i Sverige, Feb 2025, 22 500 MW" ([989, Svenska kraftnät, 2025](29_references.md#source-989)). Svk uses both terms; that these are different quantities (as Chapter 18 labels them) is this book's reading, the 2,500 MW gap (11 per cent) cannot be reconciled from the sources, and the shares are not compared. The queue figures are maximum applied-for powers and say nothing about how the power would be used ([912, Svenska kraftnät, 2026](29_references.md#source-912)); they are not demand.

**On 2026-12-03 Svk announced that it gives no notices for large loads.** Until 2027-06-30 it gives no new preliminary notices, notices of connection or material changes to offered agreements for withdrawals of 50 MW or more. Signed agreements, reserved capacity and queue positions are unaffected; about 2,750 MW is directly affected and 6,900 MW more may be. Svk's headline reason is security of electricity supply, with rising demand from data centres, among others, as the background; the load, not the sector, counts, and the exception for users creating matching generation still requires the combined need to be studied ([909, Svenska kraftnät, 2026](29_references.md#source-909)). Its legal form, its relation to the duty to connect and any extension are open.

**The intervals, set side by side.** Svk's normal times for a new station are a preliminary notice within twelve months of the start of the investigation, 1.5 to 2.5 years of project planning and procurement (4 to 5 years if lines must also be built), and 2 to 4 years of construction for a station and a corresponding time for a line ([914, Svenska kraftnät, 2025](29_references.md#source-914)). Summed for a station alone, 1.0 + 1.5 + 2.0 = 4.5 and 1.0 + 2.5 + 4.0 = 7.5 years. Where lines are also needed the sums are 1.0 + 4 + 2 = 7.0 to 1.0 + 5 + 4 = 10.0 years (if the line takes the station's construction time), and for a new station of 100 MW or more that case is at least as likely as the station-only case. The twelve months are a ceiling, so the ranges are typical, not bounds: Svk's 2025 25th percentile of 11 months gives a low of 4.4 years, and the 75th percentile of 38 months (from an approved application, a different start) a station-only high of 9.7 years, an upper illustration. Table 17.3 gives each interval with its start and end.

*Table 17.3: Intervals compared, with their start and end points (years; this book's arithmetic on stated inputs).*

| Interval | Starts at | Ends at | Grid step inside | Range | Grade |
|---|---|---|---|---|---|
| Svk transmission path, typical example, station only | Start of Svk's investigation | Station energised | Yes | 4.5 to 7.5 (4.4 with an 11-month notice) | E4 |
| Same, with new lines | Start of Svk's investigation | Station and lines energised | Yes | 7.0 to 10.0 | E4 |
| Same, observed notice (mean 23 months) | Approved application | Station energised | Yes | 5.4 to 8.4 | E4 |
| Station construction only | Start of construction | Station energised | Yes | 2 to 4 | E4 |
| Regional path above 5 MW, no Svk extension | Request for indication | Construction complete | Yes | 2.25 to 6.0 | E4 |
| Shell, first Abilene building | Land clearing | Building operational | Not stated | 1.33 | E5 |
| Shell, 75 per cent of Abilene campus | Land clearing | 618 MW delivered | Not stated | about 2.25 (27 months) | E5, E4 |
| Shell, JLL interview | Not stated | "Come online" | Not stated | 2 to 3 | E5 |
| Shell range with bygglov time added | Complete bygglov application | Building operational | No | 1.5 to 3.4 | E5 |
| Nebius Lappeenranta, 310 MW | Announcement, 2026-03-31 | First capacity "in 2027" | Unknown | 0.75 to 1.75 | E4 |
| Stargate Norway, 230 MW | Announcement, 2025-07-31 | Target of 100,000 GPUs, end of 2026 | Unknown | about 1.4 | E4 |

On matched activity, the station's construction (2 to 4 years) and the shell's (1.3 to 3 years) overlap; the grid side adds 2.5 to 3.5 years of investigation, notice, planning and procurement before construction starts, for which only the bygglov (about 0.2 to 0.4 years) has a shell counterpart. The lowest grid sum, 4.5 years (4.4 with an 11-month notice), is longer than every shell value including bygglov (1.5 to 3.4), but the intervals start at different events and no difference is claimed for any one project. Scale is comparable (Svk's path applies from 100 MW; Oracle's figures give about 103 MW per Abilene building).

**Regional connections.** Ellevio's phases for connections above 5 MW sum to 0.25 + 0.25 + 0.25 + 1.5 = 2.25 and 0.5 + 0.5 + 1.0 + 4.0 = 6.0 years, which overlaps the shell range; either the grid or the building can set the time. The sum holds where Svk's grid needs no extension: Vattenfall Eldistribution gives a time and price indication only after Svk's notice where Svk's grid must be extended, and no source quantifies the regional path in that case ([921, Vattenfall Eldistribution, 2025](29_references.md#source-921)). Below 5 MW no published process time was found. Energinet says very large connections may take five to ten years (E4) ([937, Energinet, 2026](29_references.md#source-937)).

**The counter-position, at its best.** The building is the long pole, because operators build in a year or less and grids are being reinforced fast. Svk reports that notice processing time fell by about a third (no baseline) and its line lead-time template by about 40 per cent from 2021 to 2025, and Ei cut concession handling from 17 to 10 months ([913, Svenska kraftnät, 2026](29_references.md#source-913)) ([930, Affärsverket svenska kraftnät, 2026](29_references.md#source-930)) ([929, Energimarknadsinspektionen, 2026](29_references.md#source-929)). Two Nordic sites above 100 MW point the same way: Nebius announced 310 MW at Lappeenranta on 2026-03-31 with first capacity expected in 2027, 9 to 21 months later (E4) ([957, Nebius, 2026](29_references.md#source-957)); OpenAI announced Stargate Norway on 2025-07-31, 230 MW with a target of 100,000 GPUs by the end of 2026, about 17 months (E4, delivery not verified) ([958, OpenAI, 2025](29_references.md#source-958)). Both overlap or fall below the shell range of 1.33 to 3.0 years (1.52 to 3.38 with bygglov). They are announcements, not deliveries; the sources do not say whether their connections existed beforehand or whether either needed a new station, and an announcement date is not a decision date. They are the candidate falsifiers of T0(b) and remain open. Bypass is a further answer: Meta's Prometheus campus combines tents, colocation halls and on-site gas plants by Epoch's account (E5), and xAI's Colossus had a staged initial 150 MW grid service with interim generation ([961, Epoch AI, 2026](29_references.md#source-961)) ([962, Fortune, 2024](29_references.md#source-962)) ([963, Data Center Frontier, 2026](29_references.md#source-963)). The xAI claim of 122 days is not a verified build: it has no stated start (Fortune implies a site chosen in June 2024) and is an operator claim reported by the press (E4 on the claim, E5 on the report), so it does not meet T3's falsifier. The improvement and the bypass are conceded. In Sweden bypass at scale carries its own permit (combustion plant above 20 MW is permit class B, Proposition 3), and no Swedish case is in the record.

**Limits.** The proposition is scoped to a site that must obtain capacity from a station not yet built; Svk says sites with capacity exist, and no source measures how many new large sites are of the first kind. No operator publishes a queue time in years for data centres.

## Proposition 2. Queue rules for large loads are being rewritten, at different legal stages and not in one direction

A connection queue allocates a scarce good, and its rule decides who gets it. In all seven countries the allocation to large loads is being changed or has been halted, by unlike instruments (Table 17.4, with the legal status as the source states it): two decided by a regulator (Ireland, the Netherlands), one model approved in the Folketing as the operator reports (Denmark), the rest announced, proposed or reported by operators or trade press. The kinds differ too: a pause or halt, a readiness test, a pro rata share, a requirement on the load, and an exclusion from priority.

*Table 17.4: Connection rules for data centres in the comparison countries (as of 2026-12-04; status as stated).*

| Country | Instrument | Status and date, as stated | Source (grade) |
|---|---|---|---|
| Sweden | Maturity requirements on the queue (2024); pause of notices for loads of 50 MW or more to 2027-06-30; conditional agreements under review; allocation system (*anvisningssystem*) | Pause announced by Svk 2026-12-03, legal form open; framework for permanent conditional agreements in consultation (input due 2026-12-04); allocation system proposed by Svk | ([909, Svenska kraftnät, 2026](29_references.md#source-909)) ([913, Svenska kraftnät, 2026](29_references.md#source-913)) ([919, Energimarknadsinspektionen, 2026](29_references.md#source-919)) ([915, Svenska kraftnät, 2026](29_references.md#source-915)) (E2, E4) |
| Norway | Statnett halts further reservation for data centres; maturity requirements from 100 MW; functional requirements; licensing scheme | Halt introduced by Statnett 2026-11-09, *expected* lifted by 2027-08-01 at the latest; maturity document dated 2026-07-01 (in-force date unconfirmed); functional requirements proposed; licensing announced by the government (law-firm report) | ([931, Statnett, 2026](29_references.md#source-931)) ([932, Statnett, 2026](29_references.md#source-932)) ([934, CMS Kluge, 2026](29_references.md#source-934)) (E4, E5) |
| Finland | Equal sharing of free capacity among applicants meeting maturity criteria who arrive within two months of the first; offers valid two months | Proposed by Fingrid; Energy Authority to confirm; introduction planned for Q1 2027 | ([935, Fingrid Oyj, 2026](29_references.md#source-935)) (E4) |
| Denmark | Pause on new agreements 2026-03-02 to 2026-06-03; batches by maturity, progress and grid-friendliness; four priority categories, data centres a starting point in category 4 | Model approved in the Folketing, October 2026, as Energinet states; allocation resumed 2026-11-13; on 2026-11-30 Energinet stated that categories 3 and 4 cannot be connected until the grid is expanded or other new solutions are found | ([937, Energinet, 2026](29_references.md#source-937)) ([938, Energinet, 2026](29_references.md#source-938)) ([940, Energinet, 2026](29_references.md#source-940)) ([939, KEFM, 2026](29_references.md#source-939)) (E4) |
| Ireland | For 10 MVA or more of import capacity, dispatchable on-site or proximate generation or storage matching the capacity; no moratorium | Decided, CRU/2025236 of 2025-12-12 | ([941, Commission for Regulation of Utilities, 2025](29_references.md#source-941)) (E2) |
| Netherlands | Data centres excluded from the priority framework; first come, first served within a congestion area | Decided, ACM decision of 2025-12-02, in force 2026-01-01 | ([943, Autoriteit Consument en Markt, 2025](29_references.md#source-943)) ([944, Netbeheer Nederland, 2026](29_references.md#source-944)) (E2, E4) |
| Germany | Transmission operators' maturity procedure from 2026-04-01; pro rata allocation by the Frankfurt network operator since 2021 | First cycle results reported 2026-12-01 (trade press); operator practice (slides) | ([949, Enkhardt, 2026](29_references.md#source-949)) ([948, ingenieur.de, 2026](29_references.md#source-948)) ([947, Katzenmeyer, 2025](29_references.md#source-947)) (E5, E4) |

**Sweden.** Svk reports that the maturity requirements of 2024 removed 14,300 MW from the queue, of which 12,290 MW was generation and 2,050 MW withdrawal; it proposes an allocation system alongside the present process ("further work is required") ([913, Svenska kraftnät, 2026](29_references.md#source-913)) ([915, Svenska kraftnät, 2026](29_references.md#source-915)). Ei says conditional agreements are not a market-based method but can serve efficient grid use, and is adding a framework for permanent ones under Article 6a of Directive 2019/944 (Chapter 18) ([918, Energimarknadsinspektionen, 2026](29_references.md#source-918)) ([919, Energimarknadsinspektionen, 2026](29_references.md#source-919)) ([920, European Union, 2024](29_references.md#source-920)).

On 2027-01-01 Ellagen (1997:857) is repealed by Lag (2026:1282) and Elmarknadslagen (2026:1281) takes over, with the concession rules in Lag (2026:1283) om elektriska ledningar ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906)) ([907, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-907)) ([974, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-974)). The subject of the reasonable-time rule is worded differently: Ellagen speaks of a grid company (*nätföretag*), Elmarknadslagen of a *systemansvarig*, whoever conducts network operations, except a holder of only a line concession for a single customer in the same group. Table 17.5 sets the sections side by side; whether the bill explains the change was not checked.

*Table 17.5: Swedish connection law in the two texts (as of 2026-12-04 and as of 2027-01-01).*

| Subject | Until 2026-12-31: Ellagen (1997:857) | From 2027-01-01: Elmarknadslagen (2026:1281) |
|---|---|---|
| Duty to connect on objective, non-discriminatory, reasonable terms | 4 kap. 1 § | 6 kap. 1 § |
| Departure where free capacity is lacking | 4 kap. 2 § | 6 kap. 3 § |
| Reasonable time; over two years only if necessary or for other special reasons | 4 kap. 5 § (nätföretag) | 6 kap. 8 § (systemansvarig) |
| Time plan for handling and connection | 4 kap. 8 § | 6 kap. 12 § |
| Information within three months, then quarterly (distribution) | 4 kap. 8 a § | 6 kap. 13 § |
| Disputes to Ei, decided within two months, extendable by two | 4 kap. 13 and 14 §§ | 6 kap. 17 and 18 §§ |
| Concession for a power line | Ellagen 2 kap. 1 § | Lag (2026:1283) 2 kap. 1 § |

No primary source shows a national data-centre strategy adopted by 2026-12-04; on 2026-04-13 the energy minister pointed to the AI strategy, Svk's government mission and planned cost-benefit and waste-heat requirements (announced) ([924, Sveriges riksdag, 2026](29_references.md#source-924)).

**The comparison countries.** Statnett cites 800 MW of data centres connected, 4,200 MW with reserved capacity, 9,100 MW queued and 18,000 MW further requested, against Norway's maximum consumption of just over 25,000 MW (a Norwegian figure, not the Swedish one of similar size), and halts further reservation ([931, Statnett, 2026](29_references.md#source-931)). Storting committee members from five parties proposed investigating a national licensing system; adoption was not shown ([933, Stortinget, 2026](29_references.md#source-933)). Energinet's pause (2026-03-02) ended after 3 June. On 2026-11-13 it resumed allocation under the model adopted in October, with room for 17 GW of consumption including signed agreements against 12 GW now and prospects for very large consumers such as data centres that "look very difficult"; on 2026-11-30 it stated that categories 3 and 4 have no capacity, that new data centres cannot sign agreements at present (about 2 GW is connected or contracted) and cannot connect until the grid is expanded or other new solutions are found ([938, Energinet, 2026](29_references.md#source-938)) ([940, Energinet, 2026](29_references.md#source-940)). Ireland requires new data centres of 10 MVA or more to have on-site or proximate generation or storage with de-rated capacity at least equal to their import capacity ([941, Commission for Regulation of Utilities, 2025](29_references.md#source-941)), and EirGrid assumes constrained 220 kV areas can take connections only from the mid-2030s (an operator planning assumption, E4) ([942, EirGrid, 2026](29_references.md#source-942)). ACM excluded data centres from the Dutch priority framework because they can be located in another European country; a data centre can still be included through a joint request with a party in the framework ([943, Autoriteit Consument en Markt, 2025](29_references.md#source-943)). In Germany the first maturity cycle is reported (E5) to have received 346 requests for 156 GW and awarded 54 projects, 35 to large batteries (12.4 GW) and 12 to data centres (5.6 GW) ([949, Enkhardt, 2026](29_references.md#source-949)); the Frankfurt operator has applied pro rata allocation to requests of 10 MW and above since 2021 ([947, Katzenmeyer, 2025](29_references.md#source-947)). Not re-read on 2026-12-05 and so unverified: ingenieur.de, Netbeheer Nederland and the Fingrid pages; the Frankfurt practice, the Danish category text and the EuroHPC tender were re-read. A German act promulgated on 2026-12-30, from a government bill of 2026-06-25, relaxes the Energy Efficiency Act's PUE limits, moves the 100 per cent renewable cover from 2027-01-01 to 2028-01-01 at 10 MW or more of installed IT power and to 2030-01-01 below that, and requires a validated or certified energy management system from 1 MW (Chapters 19 and 22) ([946, Bundesregierung, 2026](29_references.md#source-946)) ([1303, Bundesrepublik Deutschland, 2026](29_references.md#source-1303)).

**The counter-position, at its best.** Arrival order is predictable and neutral; a readiness test selects for capital and land already held, not for social value, and a priority framework that excludes data centres treats them as location-flexible, as the Dutch regulator does, as the Danish ministry does in placing data centres in category 4 because they are typically not geographically bound ([939, KEFM, 2026](29_references.md#source-939)), and as Svk assesses for certain categories of data centres (E4) ([915, Svenska kraftnät, 2026](29_references.md#source-915)). That assumption costs a buyer whose workload is latency- or residency-bound. The first German cycle does not settle whether readiness favours data centres: batteries took 35 of the 54 awards, data centres 12. The Commission's guidance, as Svk reports it, allows frameworks that prioritise data-centre establishment if well motivated and transparent (E4, through Svk) ([915, Svenska kraftnät, 2026](29_references.md#source-915)); whether data centres will rank above or below other loads is open.

## Proposition 3. Permits are gates that cannot be skipped, and they now count as evidence in the queue

Swedish permitting is a chain of separate decisions, none specific to data centres (Chapter 22). Municipalities hold the planning monopoly (PBL 1 kap. 2 §) and assess land with a *detaljplan* where new coherent development needs it (4 kap. 2 §); new construction and extension need a *bygglov* (9 kap. 3 and 9 §§; times in Table 17.1) ([925, Sveriges riksdag, 2026](29_references.md#source-925)). Under Miljöbalken a notifiable activity may start six weeks after notification at the earliest (9 kap. 6 c §) ([926, Sveriges riksdag, 2026](29_references.md#source-926)). The Miljöprövningsförordning names no activity code for data centres but covers what they add: combustion plants (permit class B above 20 MW; notification from 500 kW or 10 MW depending on fuel) and cooling plant using ground, water or sewage above 10 MW ([927, Sveriges riksdag, 2026](29_references.md#source-927)). A power line needs a concession, which Ei examines (Ellagen 2 kap. 1 and 4 §§; Lag 2026:1283 2 kap. 1 §); Ei's concession time is in Table 17.1 ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906)) ([974, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-974)) ([928, Energimarknadsinspektionen, 2026](29_references.md#source-928)).

The published figures are statutory decision times, a minimum wait and an average, not realised times from first contact, and the detaljplan, which may be slowest, has no figure; permits are therefore not ranked against the connection.

Permits now count as evidence in the queue. Statnett asks for zoned land (zoning to business use is not enough), land rights, municipal permission and documented dialogue on permit times; Fingrid's agreement follows valid permits, per a page extract (E4) ([932, Statnett, 2026](29_references.md#source-932)) ([936, Fingrid Oyj, 2026](29_references.md#source-936)). The proposed Cloud and AI Development Act would add acceleration zones with a 12-month cap on the permit procedure (Articles 10 and 13; Chapter 22) ([952, European Commission, 2026](29_references.md#source-952)). A permit can fail on its own account: a Scottish council refused planning permission in principle for an AI data-centre campus in February 2026, against officers' recommendation, after objections on emissions, backup power and planning priorities (trade press, E5, United Kingdom) ([973, The Register, 2026](29_references.md#source-973)).

**The counter-position, at its best.** Permits can be the longest and least predictable step, because a local authority can say no and the Swedish step with no figure comes first. The sources do not exclude this: a site without a detaljplan in an unwilling municipality would be set by the plan, and one refusal reported by trade press (E5, United Kingdom) is a weak concession. A test would be realised times from first contact to detaljplan and bygglov for data-centre sites in Swedish municipalities, which no source gives. The readiness check starts with the plan for that reason.

## Proposition 4. A build-time claim needs a start point, an end point and a scope

A claim that a facility was built in a stated time has three open terms: where the clock started, what the end meant, and what was included. Epoch's satellite-based timeline for Stargate Abilene gives land clearing on 2024-05-31 and the first building operational around 2025-09-26, about 16 months; on 2026-09-10 Oracle's chief executive said 6 of 8 buildings (618 MW, 75 per cent) had been delivered, about 27 months from land clearing, while Epoch estimates 824 MW of IT power ([960, Epoch AI, 2026](29_references.md#source-960)). Epoch cut its operational estimate in April 2026 after an Oracle post implied only about 200 MW was operating ([975, Epoch AI, 2026](29_references.md#source-975)), so "operational" is uncertain even here, and the interval starts after site selection and permits.

Delay is recorded in filings. CoreWeave's quarterly report of 2026-11-12 refers to delays announced in November 2025 at a third-party provider's data centres, and a credit facility shifts its amortisation start for sites that missed delivery dates ([956, CoreWeave Inc, 2026](29_references.md#source-956)). Nebius states that its own sites are on time or ahead and that third-party delivery has slipped, including in New Jersey, moving some capacity to the first half of 2027 ([768, Nebius Group N.V, 2026](29_references.md#source-768)). These are self-reported, with no baseline, and only Nebius points to a cause, the change of power source at the New Jersey site.

**The counter-position, at its best.** Staged, prefabricated power and compute, with bridging generation while the grid is built, will remove the gap for a first stage (Colossus in Proposition 1). A vendor study by Schneider Electric with Compass Datacenters, reported by Data Center Frontier, compares 15 hours (observed) to install a prefabricated white-space pod with 75.5 hours conventionally (calculated from estimated durations), about 80 per cent less on-site time. If on-site labour were the scarce resource, which would move the constraint to the workforce, and factories worked in parallel with the long-lead steps, pods would pull the shell range down ([968, Chernicoff, 2026](29_references.md#source-968)). The study excludes off-site manufacturing, does not measure total construction or commissioning time, covers one pod (about 1,000 square feet, up to 1.2 MW), and is secondary. Prefabrication moves on-site hours, not the connection, the permit or the plan; it can shorten the shell range where power is in hand, and bridging generation can bypass the connection for a first stage, which is conceded. T3 is therefore scoped to sites that wait for the grid.

## Proposition 5. Vendors turn chips over annually, and buyers keep them on longer cycles

Table 17.2 holds an annual rhythm that NVIDIA states and AMD extends through 2030; both are statements of intent, so the count of generations is *expected*. GB200 NVL72 (2024) and GB300 NVL72 (2025) are vendor-reported (E4). At that cadence 4.5 to 7.5 years is four to seven system generations, and a lease of five to fifteen years spans five to fifteen; counting new architectures only (Blackwell in 2024, Rubin in 2026), the cadence is about two years and the transmission path spans two to three.

Buyers hold chips longer on paper. CoreWeave, a leveraged neocloud, depreciates data-centre computing equipment over six years (five before 2023), its data-centre leases run five to fifteen years (one 393 MW lease sixteen) and its committed customer contracts about five years on a weighted average ([955, CoreWeave Inc, 2026](29_references.md#source-955)); that is one operator's accounting life. The filings gathered in Chapter 21 (Table 21.6) give Alphabet 6 years ([141, Alphabet, 2026](29_references.md#source-141)), Microsoft 2 to 6 ([1142, Microsoft, 2026](29_references.md#source-1142)), Oracle 6 ([1145, Oracle Corporation, 2026](29_references.md#source-1145)) and Meta 5 to 5.5 ([1297, Meta, 2026](29_references.md#source-1297)), so filed server lives run from 2 to 6 years, the basis of "about five to six years". A filed life is policy, not an economic life; depreciation belongs to Chapter 21. Buildings are expected to last longer: Meta writes them off over 25 to 30 years ([1297, Meta, 2026](29_references.md#source-1297)), and STACK Infrastructure's 2022 white paper says data centres can last 20 to 30 years while the economically productive life often caps at 10 to 15 (E4) ([970, STACK Infrastructure, 2022](29_references.md#source-970)).

**The counter-position, at its best.** Chips are replaced faster than the books say, because an accelerator uncompetitive on cost per token is obsolete before it is depreciated. CoreWeave warns that its useful-life estimates may prove inaccurate, and JLL writes that obsolescence can come sooner than expected ([969, JLL, 2024](29_references.md#source-969)). The sources hold nothing for replacement in quarters (the book's earlier wording) and nothing that measures when buyers retire accelerators. The proposition is therefore stated as comparators, a vendor system cadence of about a year (expected), a vendor architecture cadence of about two years and filed accounting lives of about five to six, with the true replacement cycle unmeasured here.

## Proposition 6. Contractual forms move the queue position and the term, not the time in the market

A buyer can hold the whole sequence (own build), hold the building but not the grid (a lease, wholesale colocation), rent capacity inside another's building (retail colocation, cloud), or rent from a specialised AI cloud provider (a neocloud). No source gives a delivery time for a renter, so the time to service of rented capacity is not measured.

*Table 17.6: What the buyer holds, and the time and term evidence (as of 2026-12-04).*

| Form | What the buyer holds | Time and term evidence | Limitation |
|---|---|---|---|
| Own build | Site, queue position, permits, shell | The whole sequence of Table 17.1; Nebius says its own sites are on time or ahead ([768, Nebius Group N.V, 2026](29_references.md#source-768)) | Self-reported (E4) |
| Lease, wholesale colocation | The building and an allocation of the provider's capacity | FLAP-D vacancy 6.4 per cent (Frankfurt 3.1 per cent); partial pre-lets the norm ([959, JLL, 2026](29_references.md#source-959)); data-centre leases five to fifteen years ([955, CoreWeave Inc, 2026](29_references.md#source-955)) | Broker data (E5); one lessee's terms (E2), US-centred; no European wholesale term in the sources |
| Cloud | Reserved or on-demand capacity | No duration in the sources (cost in Chapter 21) | Not evidenced here |
| Neocloud | A contract with a provider that holds the leases | Weighted-average committed contract about five years; 850 MW active against about 3.1 GW contracted at 2025 year-end ([955, CoreWeave Inc, 2026](29_references.md#source-955)) | One provider; contracted is not delivered |

About 27 per cent of contracted power was active at CoreWeave's year-end 2025 (850 of about 3,100 MW, a floor; this book's arithmetic); the delay reports of Proposition 4 show that a provider's schedule reaches its customers.

**The counter-position, at its best.** Renting removes the problem: a provider has queued, bears construction risk, and the buyer owns no building that will age. The sources support this for construction risk and building life. They do not show the renter's time to capacity: provider delays, partial pre-lets and a Frankfurt vacancy of 3.1 per cent indicate scarcity and slippage, not a duration. Renting changes who holds the queue position and the price (Chapter 21); whether it shortens the time is not shown.

## Proposition 7. Operators and EU programmes now ask for evidence of readiness and load, not of the chip

The grid side asks about the land and the load: none of the maturity items of Statnett's document (land, zoning, permits) concerns the chip generation ([932, Statnett, 2026](29_references.md#source-932)). Its planned functional requirements cover disconnection in faults, rate of change of consumption and oscillation, subject to consultation and approval by the regulator RME ([931, Statnett, 2026](29_references.md#source-931)). EirGrid says the oscillating demand of AI data centres could pose a risk (a risk statement, not an observed event) ([942, EirGrid, 2026](29_references.md#source-942)); Chapter 16 covers load swings.

EuroHPC has selected 19 AI Factories and 13 antennas, among them LUMI (Finland) and MIMER (Sweden) ([732, EuroHPC JU, 2026](29_references.md#source-732)) ([951, EuroHPC JU, 2024](29_references.md#source-951)) ([114, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-114)). The tender for AI Gigafactories (EUROHPC/2026/OP/0008, published 2026-07-30; specifications re-read on 2026-12-05) seeks up to seven, four medium-scale and three large-scale. Phase 2 requires a minimum IT load of 120 MW (Lot 1) and 150 MW (Lot 2), interconnection agreements covering firm capacity and phased expansion, system impact studies, 85 to 90 per cent of grid capacity delivered to IT, and fuel and service agreements for around 48 to 72 hours without the grid. The set-up period is at most 18 months from signature of the framework contract and first specific contract; EuroHPC's news item counts 18 months from selection in early 2027 ([950, EuroHPC JU, 2026](29_references.md#source-950)) ([103, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-103)). No gigafactory had been selected on 2026-12-04; selection is *expected* in early 2027 ([728, EuroHPC JU, 2026](29_references.md#source-728)).

The Cloud and AI Development Act proposal (COM(2026) 502, 2026-06-03) is at "awaiting committee decision" in the European Parliament, with no Council position shown; it is not law (Chapter 22) ([952, European Commission, 2026](29_references.md#source-952)) ([764, European Parliament, 2026](29_references.md#source-764)). It aims to obtain all permits, including access to land and energy access, in under 18 months by 2030, and points to a readiness-based queue ([952, European Commission, 2026](29_references.md#source-952)). That target is set against operator statements of several years, and no instrument yet binds the operators; that it will shorten permit times is *speculation*.

**The counter-position, at its best.** Public programmes will create priority: the Commission's guidance, as Svk reports it, allows priority frameworks ([915, Svenska kraftnät, 2026](29_references.md#source-915)). This is possible and not shown. A test would be a national queue decision or guidance that places a gigafactory ahead of other loads. No source says a gigafactory receives priority in any national queue, and Sweden's 50 MW pause excepts loads that create matching generation, not programmes.

## From evidence to practice

### Worked example: lead time against the chip cadence

The example turns the stated phases into years and generations at a 12-month cadence assumed from vendor statements (complete years divided by the cadence, rounded down). Agreement periods and queue waits are excluded; the 11-month notice, the observed mean of 23 months (a different start) and the lines case are sensitivities.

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
    with_new_lines: {low: 7.0, high: 10.0, generations: [7, 10]}   # 1.0 + 4 + 2 to 1.0 + 5 + 4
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

**Purpose.** To establish, before any commitment to a site, lease or chip, whether a site can deliver power and permits in time for the system generation it serves, and to hold the evidence a grid operator, regulator or funder would ask for. The product is a site-readiness record (SRD), the chapter's codified artefact, kept in version control beside the decision records of *Architecture as Code*, Chapter 4 ([1, Nordqvist, 2025](29_references.md#source-1)).

**Roles.** The infrastructure architect owns the record; the facilities lead supplies shell, plant and fibre evidence; the energy lead or colocation provider the connection evidence; legal counsel zoning and permits; procurement the contract form; communications the community record.

**Steps.**

1. Set the load envelope in stages: MW per stage, date needed, the share that can accept curtailment and the rack-power step the facility is designed for (Chapter 16), or null where no rack-scale system is chosen.
2. Establish connection status with dates: request, indication, investigation, preliminary notice. Ask for the time plan and, for a distribution company, the quarterly information (Table 17.5) ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906)) ([907, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-907)). At 50 MW or more, record the position under Svk's pause; note any stage below 5 MW, where no published time exists.
3. Store the operator's written confirmation of queue position and name the kind of list (pro rata or readiness).
4. Record land and zoning: the detaljplan and whether it permits the use, land rights, the municipality's written position and the dialogue on permit times that Statnett asks for; give the detaljplan an owner and a date.
5. Keep a permit tracker: authority, date of complete application and stated time for bygglov, environmental notification or permit (combustion or cooling plant over the thresholds), line concession and any Natura 2000 permit; mark the detaljplan time unknown.
6. Record fibre and heat: two physically separate fibre routes as a default; the heat operator's letter on reception capacity; whether Article 26(6) of Directive (EU) 2023/1791 (the duty to utilise waste heat unless the paragraph 7 assessment shows it is not technically or economically feasible) and Article 26(7)(d) (the installation-level cost-benefit analysis of Annex XI for a newly planned or substantially refurbished data centre) apply, both above 1 MW of total rated energy input. Article 26(8)(c) lets Member States exempt from the paragraph 7 analysis, not from 26(6), data centres whose waste heat is or will be used. The duties bind Member States: the Swedish bill Prop. 2026/27:20 (2026-11-19; entry into force proposed for 2027-04-01, undecided) words the threshold as installed power above 1 MW at the electricity delivery boundary, so the record states the transposition status ([1082, Regeringen, 2026](29_references.md#source-1082)). Distance and temperature are set in Chapter 25; Chapter 19 holds the reuse concept.
7. Keep the community record and assemble the maturity pack listed in the SRD, adding what a tender would require (Proposition 7).
8. Set the latest date on which the system generation can be fixed without moving energisation. Review the record every quarter and whenever a rule changes.

**Artefact.** SRD-NR-1701 is the chapter's illustrative record for Nordvik's candidate site, in the field conventions of SRD-NR-1601 in Chapter 16. Stage 1 follows Chapter 25 (first phase of 1.2 MW IT load at PUE 1.5, 1.8 MW rated input, 3 MW grid reservation, price area SE3); stage 2 of 6 MW and the dates are this chapter's own assumptions, and no 227 kW rack envelope is set for Nordvik, whose first-stage load is small (Chapter 25 attributes 227 kW to Hansa only). Chapter 25 carries the worked case as SRD-NR-2501, where the site is a dormant option and no connection application is made. No published time covers stage 1 (below 5 MW); the 2.25 to 6.0 years apply to stage 2, and the `needed_by` dates are this chapter's choice, not a plan.

```yaml
record: SRD-NR-1701
status: illustrative
readiness: draft            # draft | evidenced | gated | released
subject: "candidate site 1, staged load"
reviewed: 2026-12-04
review_trigger: "each quarter, or when Svk, Ei or the grid company changes a rule"
site: {municipality: not stated in the book, electricity_area: SE3}
load:                       # all values are assumptions
  stages:
    - {stage: 1, grid_reservation_mw: 3, it_mw: 1.2, pue: 1.5, rated_input_mw: 1.8, needed_by: 2029-12, published_process_time: "none below 5 MW", basis: "Chapter 25"}
    - {stage: 2, grid_reservation_mw: 6, needed_by: 2031-12, published_process_time: "Ellevio, above 5 MW", basis: "assumption of this chapter"}
  curtailable_share: 0.3      # assumption
  rack_kw_envelope: {design_max: null, reason: "stage 1 load is 1.2 MW IT; the 227 kW MaxP rack profile of Chapter 16 is not carried to this site; set when a rack-scale system is chosen"}
power:
  grid_company: not stated in the book
  request_date: null
  indication: null          # Chapter 25: information requests only, no connection application
  investigation: null
  preliminary_notice: null
  queue: {position_confirmed: null, list_kind: null}
  time_plan_received: false
  quarterly_info_received: false
  conditional_terms_accepted: null
  svk_pause_applies: false   # below 50 MW at both stages; confirm if the regional grid needs more from Svk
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
  eed_transposition: {instrument: "Directive (EU) 2023/1791 Art. 26(6), 26(7)(d); binds Member States", se_status: "Prop. 2026/27:20, 2026-11-19, undecided; in force 2027-04-01 proposed", date_checked: 2026-12-05}
  eed_art_26_6_applies: assumed_if_enacted       # total rated energy input 1.8 MW at stage 1, above 1 MW
  eed_art_26_7d_cba_required: assumed_if_enacted # newly planned data centre above 1 MW; Annex XI analysis
community: {consultation_held: false}
maturity_evidence: [zoned land and land rights, municipal permission, dialogue on permit times, staged load description with curtailment terms]
open_items:                 # every null above needs an owner and a date (dates illustrative)
  - {field: land_zoning.detaljplan, owner: legal_counsel, due: 2027-02-28}
  - {field: power.request_date, owner: energy_lead, due: 2027-01-31}
  - {field: permits.natura_2000, owner: legal_counsel, due: 2027-03-31}
decision_gates: {chip_bind_latest: null, review_every_months: 3}
```

**Definition of done.** Every field holds a dated document reference or is null with an owner and a date in `open_items`; the grid company has confirmed the position in writing; the permit tracker names an authority and a date for each item; the binding date is set against the grid company's time plan; and a reviewer can say from the record alone which item is slowest, or that the detaljplan is unmeasured.

## What this means

*These are this book's conclusions from the evidence above, not findings of any source.*

**T3, tested against its falsifier.** Chapter 1 states the falsifier: facilities delivered faster than the replacement cycle of the chips they were built for. It reads the cycle two ways, the vendors' cadence and the buyer's accounting life, so Table 17.7 sets each layer against each comparator, one verdict per cell, using the vocabulary of the opening. The ranges are those of Table 17.3 and start at different events, so each cell compares ranges and not one project.

*Table 17.7: T3 by layer and comparator (this book's judgement on the ranges stated).*

| Layer and range in years | Vendor system cadence, about 1 (expected) | Vendor architecture cadence, about 2 | Filed accounting life, about 5 to 6 |
|---|---|---|---|
| Transmission, station only, 4.5 to 7.5 (E4) | Supported: slower on every stated value | Supported: slower on every stated value | Consistent: the range straddles six |
| Transmission, with lines, 7.0 to 10.0 (E4) | Supported | Supported | Supported: slower than six on every stated value |
| Regional above 5 MW, 2.25 to 6.0 (E4) | Supported | Consistent: 2.25 is close to 2 | Open: faster than six, the falsifier's direction |
| Shell with bygglov, 1.5 to 3.4 (E5) | Consistent: slower than one year on every stated value, but E5 with different starts | Consistent: overlaps two | Open: faster than six, the falsifier's direction |

The late-binding clause, that the site and the power are decided before the chip, is *not tested*: no documented buyer bound a chip late (Chapter 1's falsifier for it). No verified build in the sources was faster than a year: the xAI claim of 122 days does not meet the falsifier (no start, interim generation, E4 on the claim and E5 on the report), and the Nebius and Stargate Norway rows are announcements. That buildings last decades rests on Meta's write-off of 25 to 30 years and one white paper (STACK, E4). T3 is therefore supported for the connection against the vendor cadences at sites that wait for a new station; consistent for the shell; and open as stated, because the buyer-life comparator points the other way for the shell and the regional path, the late-binding clause is not tested, and bridging generation (Proposition 4) can bypass the connection for a first stage. Chapter 26 judges it.

**T0(b), scoped.** The evidence is narrower than the thesis. Statnett's halt (2026-11-09), Svk's pause (2026-12-03) and Energinet's statement of 2026-11-30 show that allocation of grid capacity to new large loads is where the limit now shows in three Nordic transmission systems; that is L5 Energy at the connection, with the shell, plant and permits in L4 Facility. Two selection effects apply: these are three operator statements of November and December 2026 from systems chosen because they are constrained, so no unconstrained market was sampled, and the six comparison countries have no stated selection criterion beyond the sources the book held. A site where capacity exists, which Svk's capacity map would show, is not in this record. For leading deployments it is not shown: the delay reports of CoreWeave and Nebius do not identify the layer, on-site generation bypasses the connection at Prometheus and in part at Colossus, and Nebius at Lappeenranta and Stargate Norway are candidate falsifiers of unknown grid status. Svk states security of supply as the reason for its pause; that demand has outrun grid processing is this book's inference, and the alternative is that allocation rules lagged the queue. T0(b) is supported for grid allocation to new large loads in the Nordic cases and open as stated: for leading deployments elsewhere, neither a grid limit nor its absence is shown. Chapter 26 judges it.

**Where the 4.5 to 7.5 years apply.** The evidence is for sites of at least 100 MW that need a new transmission station (4.5 to 7.5 years for the station alone, 7.0 to 10.0 with lines). For regional connections it is Ellevio's published times above 5 MW, 2.25 to 6.0 years, where either the grid or the building can set the time, and it says nothing below 5 MW. A buyer below that size, such as Nordvik's first stage, cannot draw the order of decisions from the strong case.

**The order of decisions, as the book's inference.** From the grid evidence the book infers this sequence. First the site and the power request, staged in MW, with the evidence that the maturity tests of Table 17.4 ask for, because the queue is where time is spent. Second the permits, in parallel, because they are gates and now evidence. Third the shell and plant, designed for steps in rack power (Chapter 16). Last the system generation, bound at the latest date that does not move energisation. Three limits apply. No source documents a buyer who bound the chip late, an operator that accepts a staged request without a chip specification, or the cost of stranded capacity. NVIDIA states that the facility interface of its MGX racks is meant to hold across generations (a 45 °C warm-water inlet, liquid-cooled busbars of up to 5,000 A; E4, announced, not covering Kyber's power) ([842, Bhargava et al., 2026](29_references.md#source-842)), but Chapter 16 expects rack distribution to move from 54 V towards higher-voltage DC from 2027, so the interface is not assumed stable. Where chips and not sites are scarce, the chip date drives the schedule (inference; Chapter 20). A buyer who cannot wait has three routes the sources support: locate where capacity exists, rent from a provider that has queued (the renter's time is unmeasured), or accept conditional connection if the load can be curtailed.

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
| Mode 5 Autonomous production agents | Continuous, latency-bound load with little tolerance of curtailment: weakest fit with conditional connection, strongest need for firm capacity and backup; *AI Environment*, Chapter 18 gives the data-centre setting in Europe ([7, Nordqvist, 2026](29_references.md#source-7)) |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.* Nordvik Region, a regional public authority in Sweden, has no data centre and runs on a regional shared-services platform and a public cloud contract; a district-heating network lies within reach of its candidate site (Chapter 25). SRD-NR-1701 is aligned with Chapter 25, which holds the site as a dormant option with information requests only and no connection application. Its first stage (3 MW reservation, 1.2 MW IT, 1.8 MW rated input) lies below the 5 MW line at which Ellevio's published process begins, so no published time covers it; the 6 MW second stage is this chapter's assumption, above that line, where 2.25 to 6.0 years apply if Svk's grid needs no extension. For a stage below 5 MW the evidence neither supports nor excludes a first full year of operation in 2027; a 2027 reporting year elsewhere in the book is a design case, not a plan. Its first actions are to ask the grid company for the time plan and quarterly information and the municipality for its detaljplan position.

Hansa Mutual, an insurer headquartered in Hamburg, keeps a fixed-size inference estate in colocation space in Germany for regulated workloads; the profile gives no size. Its provider holds the connection, so SRD-HM-1701 asks for four things: the energisation date of the provider's capacity; the allocation procedure in its grid area (the Frankfurt pro rata procedure if the provider is there, which the profile does not state); its position on §§ 11 and 12 EnEfG; and the pre-let commitment and term against the binding date of the chip. Its 227 kW is the MaxP profile (Chapter 16), an assumption.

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
  rack_kw_envelope: {design_max: 227}  # assumption; vendor specification, E3 (Chapter 16)
obligations_passed_through:
  enefg_11_pue_and_reuse: null
  enefg_12_management_system: null
review: {chip_bind_latest: null, every_months: 3}
```

## Summary

For **L5 Energy** and **L4 Facility**, the connection is the longest stated interval before energisation wherever a new transmission station is needed: Svk's stated phases sum to about 4.5 to 7.5 years for a station alone and 7.0 to 10.0 with lines, four to seven or seven to ten system generations at an assumed annual cadence, against a shell with its permit at about 1.5 to 3.4 years. The intervals start at different events and none ends at a production workload; two Nordic announcements are candidate falsifiers of T0(b) of unknown grid status. For regional connections above 5 MW either can set the time; below 5 MW nothing is published. The ranges are operator-stated (E4) and summed by this book; the detaljplan is unmeasured, so permits are not ranked.

For the **binding constraint**, the sources support a narrow reading: Statnett halted further reservation for data centres (2026-11-09), Svk gives no notices for loads of 50 MW or more until 2027-06-30 (announced 2026-12-03) and Energinet stated on 2026-11-30 that categories 3 and 4 cannot be connected until the grid is expanded or other new solutions are found; the Swedish queue of 28,250 MW (2026-12-01) is applied-for power, not demand. Queue rules are being rewritten in every country examined; permits are gates that now count as evidence in the queue; prefabrication shortens on-site hours, not the connection.

**T3** is supported for the connection against the vendor cadences at sites that wait for a new station, consistent for the shell, and open as stated (Table 17.7): the late-binding clause is not tested, and filed lives of five to six years point the other way for the shell. **T0(b)** is supported for grid allocation to new large loads in three Nordic systems, chosen because constrained, and open as stated. The book infers an order of decisions (site and power first, permits in parallel, a shell designed for steps in rack power, the chip last), marked as inference. Chapter 18 turns to the supply behind the connection.

## Sources

1. **Nordqvist, G. (2025).** *Architecture as Code.* The Transformed Architecture, Book 1, published at aac.geon.se. ([1, Nordqvist, 2025](29_references.md#source-1))
2. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
3. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3, published at aips.geon.se. ([3, Nordqvist, 2026](29_references.md#source-3))
4. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([7, Nordqvist, 2026](29_references.md#source-7))
5. **Sveriges riksdag / Regeringskansliet (2026).** *Ellag (1997:857), consolidated text up to and including SFS 2026:1298 (repealed 2027-01-01 by Lag (2026:1282)).* Svensk författningssamling. ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906))
6. **Sveriges riksdag / Regeringskansliet (2026).** *Elmarknadslag (2026:1281), issued 2026-06-18, in force 2027-01-01.* Svensk författningssamling. ([907, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-907))
7. **Sveriges riksdag / Regeringskansliet (2026).** *Lag (1994:1776) om skatt på energi, consolidated text up to and including SFS 2026:1287.* Svensk författningssamling. ([908, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-908))
8. **Svenska kraftnät (2026).** *Besked om nya stora elanslutningar pausas för att värna elförsörjningen* (news item, 2026-12-03). Svenska kraftnät. ([909, Svenska kraftnät, 2026](29_references.md#source-909))
9. **Svenska kraftnät (2026).** *Information om pågående anslutningsärenden* (queue per 1 December 2026). Svenska kraftnät, Aktörsportalen. ([910, Svenska kraftnät, 2026](29_references.md#source-910))
10. **Svenska kraftnät (2026).** *Ansök effekt per elområde* (reviewed 2026-12-08). Svenska kraftnät, Aktörsportalen. ([911, Svenska kraftnät, 2026](29_references.md#source-911))
11. **Svenska kraftnät (2026).** *Tilldelad, reserverad och ansökt effekt* (reviewed 2026-11-11). Svenska kraftnät, Aktörsportalen. ([912, Svenska kraftnät, 2026](29_references.md#source-912))
12. **Svenska kraftnät (2026).** *Nära 5000 MW nya anslutningar beviljades 2025* (news item, 2026-02-02). Svenska kraftnät. ([913, Svenska kraftnät, 2026](29_references.md#source-913))
13. **Svenska kraftnät (2025).** *Principer och vägledning för anslutning till Stamnätet* (2025-07-01). Svenska kraftnät. ([914, Svenska kraftnät, 2025](29_references.md#source-914))
14. **Svenska kraftnät (2026).** *Se över anslutningsprocessen till elsystemet och tillträdet till elmarknaden* (regeringsuppdrag, ärende Svk 2025/5008, 2026-04-29). Svenska kraftnät. ([915, Svenska kraftnät, 2026](29_references.md#source-915))
15. **Svenska kraftnät (2026).** *Kapacitetskarta transmissionsnätet.* Svenska kraftnät, Aktörsportalen. ([916, Svenska kraftnät, 2026](29_references.md#source-916))
16. **Energimarknadsinspektionen (2025).** *Anslutningsprocessen: Ställningstagande Ei2025:02, version 1.0.* Energimarknadsinspektionen. ([917, Energimarknadsinspektionen, 2025](29_references.md#source-917))
17. **Energimarknadsinspektionen (2026).** *Effektiva anslutningar till elnäten.* Energimarknadsinspektionen. ([918, Energimarknadsinspektionen, 2026](29_references.md#source-918))
18. **Energimarknadsinspektionen (2026).** *Påminnelse: Anmäl dig till EFFEKT-dialogen om permanenta villkorade avtal* (news item, 2026-11-23). Energimarknadsinspektionen. ([919, Energimarknadsinspektionen, 2026](29_references.md#source-919))
19. **European Parliament and Council (2024).** *Directive (EU) 2024/1711 amending Directives (EU) 2018/2001 and (EU) 2019/944 as regards improving the Union's electricity market design, Article 2(3) inserting Article 6a of Directive (EU) 2019/944.* Official Journal of the European Union. ([920, European Union, 2024](29_references.md#source-920))
20. **Vattenfall Eldistribution (2025).** *Vägledning för anslutning till Vattenfall Eldistributions regionnät* (2025-10-21). Vattenfall Eldistribution AB. ([921, Vattenfall Eldistribution, 2025](29_references.md#source-921))
21. **Ellevio (2026).** *Anslutning av större anläggningar till Ellevios regionnät.* Ellevio AB. ([922, Ellevio, 2026](29_references.md#source-922))
22. **Skatteverket (2026).** *Energiskatter* (section Datorhallar). Skatteverket. ([923, Skatteverket, 2026](29_references.md#source-923))
23. **Sveriges riksdag (2026).** *Nationell plan för nya datacenter, Interpellation 2025/26:414 av Isak From (S), with answer by Minister Ebba Busch, 2026-04-13.* Sveriges riksdag. ([924, Sveriges riksdag, 2026](29_references.md#source-924))
24. **Sveriges riksdag (2026).** *Plan- och bygglag (2010:900), consolidated text up to and including SFS 2026:1583.* Svensk författningssamling. ([925, Sveriges riksdag, 2026](29_references.md#source-925))
25. **Sveriges riksdag (2026).** *Miljöbalk (1998:808), consolidated text up to and including SFS 2026:2125.* Svensk författningssamling. ([926, Sveriges riksdag, 2026](29_references.md#source-926))
26. **Sveriges riksdag (2026).** *Miljöprövningsförordning (2013:251), consolidated text.* Svensk författningssamling. ([927, Sveriges riksdag, 2026](29_references.md#source-927))
27. **Energimarknadsinspektionen (2026).** *Frågor och svar om koncessioner, elnätsföretag.* Ei. ([928, Energimarknadsinspektionen, 2026](29_references.md#source-928))
28. **Energimarknadsinspektionen (2026).** *Ei fortsätter effektivisera tillståndsprocesserna för att bygga ut elnätet* (14 January 2026). Ei. ([929, Energimarknadsinspektionen, 2026](29_references.md#source-929))
29. **Affärsverket svenska kraftnät (2026).** *Årsredovisning 2025* (Ärende 2026/60, 20 February 2026). Svenska kraftnät. ([930, Affärsverket svenska kraftnät, 2026](29_references.md#source-930))
30. **Statnett (2026).** *Midlertidige tiltak for fortsatt forsvarlig systemdrift* (9 November 2026). Statnett SF. ([931, Statnett, 2026](29_references.md#source-931))
31. **Statnett (2026).** *Modenhetskrav for forbrukstilknytninger ≥ 100 MW* (June 2026). Statnett SF. ([932, Statnett, 2026](29_references.md#source-932))
32. **Stortinget (2026).** *Innst. 140 S (2025-2026), Komiteens merknader (datasentre og nasjonalt konsesjonssystem).* Stortinget. ([933, Stortinget, 2026](29_references.md#source-933))
33. **CMS Kluge (2026).** *Statnett stanser nye nettreservasjoner for datasentre og regjeringen vil innføre konsesjonsplikt* (9 November 2026). CMS Law. ([934, CMS Kluge, 2026](29_references.md#source-934))
34. **Fingrid Oyj (2026).** *Fingridin liittämisperiaatteet, webinaari 13.8.2026.* Fingrid Oyj. ([935, Fingrid Oyj, 2026](29_references.md#source-935))
35. **Fingrid Oyj (2026).** *Grid connection agreement phases.* Fingrid Oyj. ([936, Fingrid Oyj, 2026](29_references.md#source-936))
36. **Energinet (2026).** *Energinet indfører ny model for større tilslutninger og vil først underskrive nye nettilslutningsaftaler til efteråret* (27 May 2026). Energinet Elsystemansvar A/S, via Ritzau. ([937, Energinet, 2026](29_references.md#source-937))
37. **Energinet (2026).** *Energinet vil igen fordele kapacitet i transmissionsnettet* (13 November 2026). Energinet Elsystemansvar A/S, via Ritzau. ([938, Energinet, 2026](29_references.md#source-938))
38. **KEFM (2026).** *Fakta om Akutplanens prioriteringsmodel* (one-pager, undated). Klima-, Energi- og Forsyningsministeriet (Danish Ministry of Climate, Energy and Utilities). ([939, KEFM, 2026](29_references.md#source-939))
39. **Energinet (2026).** *Ingen kapacitet til fordeling i kategori 3 og 4 – alle veje skal afsøges, for at batterier kan tilsluttes og datacentre få strøm* (30 November 2026). Energinet Elsystemansvar A/S, via Ritzau. ([940, Energinet, 2026](29_references.md#source-940))
40. **Commission for Regulation of Utilities (2025).** *Large Energy Users Connection Policy: Decision Paper CRU/2025236 (published 12 December 2025).* Commission for Regulation of Utilities, Dublin. ([941, Commission for Regulation of Utilities, 2025](29_references.md#source-941))
41. **EirGrid (2026).** *Data Centre Constrained Area Overview, May 2026 (revision R1, 20 May 2026).* EirGrid plc, Dublin. ([942, EirGrid, 2026](29_references.md#source-942))
42. **Autoriteit Consument en Markt (2025).** *Besluit van de Autoriteit Consument en Markt van 2 december 2025 (ACM/UIT/652233) tot wijziging van de tarievenstructuren en voorwaarden ... inzake prioriteringsruimte transportverzoeken, met toelichting.* Staatscourant 2025, 42323, 12 December 2025. ([943, Autoriteit Consument en Markt, 2025](29_references.md#source-943))
43. **Netbeheer Nederland (2026).** *Zo werkt het: de wachtlijst voor netcapaciteit (5 June 2026).* Netbeheer Nederland, Den Haag. ([944, Netbeheer Nederland, 2026](29_references.md#source-944))
44. **Bundesregierung (2026).** *Entwurf eines Gesetzes zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie, Bundesrat Drucksache 388/26 (25 June 2026).* Bundesrat, Berlin. ([946, Bundesregierung, 2026](29_references.md#source-946))
45. **Katzenmeyer, B. (2025).** *Strombedarf von Rechenzentren in Deutschland – quo vadis? (presentation by Mainova AG / NRM Netzdienste Rhein-Main GmbH, ESYS Deep Dive, Frankfurt, 3 December 2025).* Energiesysteme der Zukunft. ([947, Katzenmeyer, 2025](29_references.md#source-947))
46. **ingenieur.de (2026).** *Zu wenig Strom für KI: Wie Deutschland jetzt Anschlüsse für Rechenzentren verteilt (8 October 2026).* VDI Verlag, ingenieur.de. ([948, ingenieur.de, 2026](29_references.md#source-948))
47. **Enkhardt, S. (2026).** *54 neue Netzanschlüsse im ersten Reifegradverfahren der Übertragungsnetzbetreiber vergeben (1 December 2026).* pv magazine Deutschland. ([949, Enkhardt, 2026](29_references.md#source-949))
48. **EuroHPC Joint Undertaking (2026).** *Call for Tenders for the selection of Artificial Intelligence Gigafactory Consortia and the establishment of AI Gigafactories, EUROHPC/2026/OP/0008: Tender Specifications (Ares(2026)7435477, 28 July 2026).* EuroHPC Joint Undertaking, Luxembourg. ([950, EuroHPC JU, 2026](29_references.md#source-950))
49. **EuroHPC Joint Undertaking (2026).** *Call for tenders for the selection of Artificial Intelligence Gigafactory consortia and establishment of AI Gigafactories (notices of 5 and 25 November 2026).* EuroHPC Joint Undertaking, Luxembourg. ([728, EuroHPC JU, 2026](29_references.md#source-728))
50. **EuroHPC Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call (30 July 2026).* EuroHPC Joint Undertaking, Luxembourg. ([103, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-103))
51. **EuroHPC Joint Undertaking (2026).** *AI Factories.* EuroHPC Joint Undertaking, Luxembourg. ([732, EuroHPC JU, 2026](29_references.md#source-732))
52. **EuroHPC Joint Undertaking (2024).** *Selection of the first seven AI Factories to drive Europe's leadership in AI (10 December 2024).* EuroHPC Joint Undertaking, Luxembourg. ([951, EuroHPC JU, 2024](29_references.md#source-951))
53. **EuroHPC Joint Undertaking (2025).** *EuroHPC JU selects six additional AI Factories to expand Europe's AI capabilities (10 October 2025).* EuroHPC Joint Undertaking, Luxembourg. ([114, European High Performance Computing Joint Undertaking, 2025](29_references.md#source-114))
54. **European Commission (2026).** *Proposal for a Regulation of the European Parliament and of the Council establishing a framework of measures for strengthening Europe's cloud and AI ecosystem (Cloud and AI Development Act), COM(2026) 502 final, 2026/0138(COD), 3 June 2026.* Publications Office of the European Union, Luxembourg. ([952, European Commission, 2026](29_references.md#source-952))
55. **European Parliament (2026).** *Procedure file 2026/0138(COD): Cloud and AI Development Act.* Legislative Observatory, European Parliament, Brussels. ([764, European Parliament, 2026](29_references.md#source-764))
56. **ENTSO-E (2026).** *Data centres and the power system: expected trends, challenges and opportunities (May 2026).* European Network of Transmission System Operators for Electricity, Brussels. ([954, ENTSO-E, 2026](29_references.md#source-954))
57. **CoreWeave Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended 31 December 2025 (signed 2 March 2026).* U.S. Securities and Exchange Commission filing, hosted by CoreWeave Investor Relations. ([955, CoreWeave Inc, 2026](29_references.md#source-955))
58. **CoreWeave Inc. (2026).** *Quarterly Report on Form 10-Q for the quarterly period ended 30 September 2026 (signed 12 November 2026).* U.S. Securities and Exchange Commission filing, hosted by CoreWeave Investor Relations. ([956, CoreWeave Inc, 2026](29_references.md#source-956))
59. **Nebius Group (2026).** *Letter to shareholders Q3 2026 (12 November 2026), Exhibit 99.2 to Form 6-K.* U.S. Securities and Exchange Commission. ([768, Nebius Group N.V, 2026](29_references.md#source-768))
60. **Nebius (2026).** *Nebius to construct 310 MW AI factory in Finland (31 March 2026).* Nebius newsroom. ([957, Nebius, 2026](29_references.md#source-957))
61. **OpenAI (2025).** *Introducing Stargate Norway (31 July 2025).* OpenAI. ([958, OpenAI, 2025](29_references.md#source-958))
62. **JLL (2026).** *EMEA data centre mid-year 2026 report (3 August 2026).* JLL Insights. ([959, JLL, 2026](29_references.md#source-959))
63. **Epoch AI (2026).** *OpenAI Stargate Abilene (Frontier Data Centers directory, updated 1 November 2026).* Epoch AI. ([960, Epoch AI, 2026](29_references.md#source-960))
64. **Epoch AI (2026).** *Meta Prometheus (Frontier Data Centers directory, updated 30 November 2026).* Epoch AI. ([961, Epoch AI, 2026](29_references.md#source-961))
65. **Fortune (2024).** *Elon Musk's just fired up 'Colossus'—the world's largest Nvidia GPU supercomputer* (3 September 2024). Fortune. ([962, Fortune, 2024](29_references.md#source-962))
66. **Data Center Frontier (2026).** *xAI's AI Factories: From Colossus to MACROHARDRR in the Gigawatt Era (14 January 2026).* Data Center Frontier. ([963, Data Center Frontier, 2026](29_references.md#source-963))
67. **Bhargava, R., Allison, T. and Petty, H. (2026).** *NVIDIA Vera Rubin POD: Seven Chips, Five Rack-Scale Systems, One AI Supercomputer (16 March 2026).* NVIDIA Technical Blog. ([842, Bhargava et al., 2026](29_references.md#source-842))
68. **NVIDIA (2026).** *NVIDIA Vera Rubin Ramps Into Full Production to Power Agentic AI Factories Worldwide (31 May 2026).* NVIDIA Newsroom. ([484, NVIDIA, 2026](29_references.md#source-484))
69. **NVIDIA (2025).** *GTC 2025 - Announcements and Live Updates (keynote summary).* NVIDIA Blog. ([964, NVIDIA, 2025](29_references.md#source-964))
70. **The Next Platform (2026).** *Driving Down The AI System Roadmap With Nvidia (19 March 2026).* The Next Platform. ([965, The Next Platform, 2026](29_references.md#source-965))
71. **AMD (2025).** *AMD Cements Data Center Leadership at Financial Analyst Day 2025 (11 November 2025).* AMD Blogs. ([966, AMD, 2025](29_references.md#source-966))
72. **AMD (2026).** *AAI 2026: AMD Delivers Full-Stack Compute for the Agentic AI Era (23 July 2026).* AMD Investor Relations press release. ([967, AMD, 2026](29_references.md#source-967))
73. **Vahdat, A. & Lohmeyer, M. (2025).** *Announcing Ironwood TPUs General Availability and new Axion VMs to power the age of inference (6 November 2025).* Google Cloud Blog. ([223, Google Cloud, 2025](29_references.md#source-223))
74. **Chernicoff, D. (2026).** *Schneider Electric's AI Factory Strategy Moves Beyond the Modular Data Hall (16 November 2026).* Data Center Frontier. ([968, Chernicoff, 2026](29_references.md#source-968))
75. **JLL (2024).** *Why data centers could hit obsolescence sooner than you think (19 March 2024).* JLL Insights. ([969, JLL, 2024](29_references.md#source-969))
76. **STACK Infrastructure (2022).** *Aging Data Centers and why enterprises shouldn't retrofit them (white paper, March 2022).* STACK Infrastructure. ([970, STACK Infrastructure, 2022](29_references.md#source-970))
77. **European Union (2023).** *Directive (EU) 2023/1791 of the European Parliament and of the Council of 13 September 2023 on energy efficiency (recast), Article 26.* Official Journal of the European Union, consolidated text read through the Publications Office Cellar service (CELEX 32023L1791). ([971, European Union, 2023](29_references.md#source-971))
78. **The Register (2026).** *Edinburgh councillors pull the plug on 'green' AI datacenter (10 February 2026).* The Register. ([973, The Register, 2026](29_references.md#source-973))
79. **Sveriges riksdag / Regeringskansliet (2026).** *Lag (2026:1283) om elektriska ledningar, issued 2026-06-18, in force 2027-01-01.* Svensk författningssamling. ([974, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-974))
80. **Epoch AI (2026).** *OpenAI Stargate: where the US sites stand (17 April 2026, update note 23 April 2026).* Epoch AI. ([975, Epoch AI, 2026](29_references.md#source-975))
81. **Pitts, S. (2026).** *From Training to Production, NVIDIA and CoreWeave Close the Loop on Agentic AI* (30 September 2026). NVIDIA Blog. ([904, Pitts, 2026](29_references.md#source-904))
82. **Regeringen (2026).** *Energieffektivitet i företag och i fjärrvärme- och fjärrkylesektorn.* Proposition 2026/27:20, 19 November 2026. Regeringskansliet. ([1082, Regeringen, 2026](29_references.md#source-1082))
83. **Svenska kraftnät (2025).** *Rundabordssamtal om AI och energibehov* (presentation, 2025-11-25). Svenska kraftnät. ([989, Svenska kraftnät, 2025](29_references.md#source-989))
84. **Alphabet (2026).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([141, Alphabet, 2026](29_references.md#source-141))
85. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026.* U.S. Securities and Exchange Commission. ([1142, Microsoft, 2026](29_references.md#source-1142))
86. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended May 31, 2026.* U.S. Securities and Exchange Commission. ([1145, Oracle Corporation, 2026](29_references.md#source-1145))
87. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([1297, Meta, 2026](29_references.md#source-1297))
88. **Bundesrepublik Deutschland (2026).** *Gesetz zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie vom 22. Dezember 2026 (BGBl. 2026 I Nr. 437)*, in force 31 December 2026. ([1303, Bundesrepublik Deutschland, 2026](29_references.md#source-1303))
