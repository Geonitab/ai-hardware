# The Two Example Organisations: Canonical Profiles

Two fictional organisations run through every volume of The Transformed Architecture, so that worked examples agree with one another. A worked example in a chapter must agree with the profile here; a new fact goes into the profile in the same change. The first part of each profile below is carried over from *AI Solver* (Book 16), the most recent volume, and is the series' common ground. The section "In this book" under each organisation holds the facts of *AI Hardware* and is the only part this book may extend. Everything is illustrative. Nothing here is a fact about a real organisation, and where the book gives no value the profile says "not stated in the book". The narrative of this book is set from December 2026 to the end of 2027.

## Nordvik Region

A regional public authority in a Nordic EU member state, in this book Sweden (Chapters 2, 23, 25). It is the book's public authority (Chapter 17).

**Size.** About 6,000 employees and about 450,000 residents (Chapters 1, 2, 5, 6, 8, 14, 17, 20, 25, 27, 28, 29, 31). Budget, number of units and number of sites: not stated in the book. It keeps its accounts in Swedish kronor; Chapter 29 states amounts in euro for comparability.

**Functions and units, as the chapters name them.**

| Area | What the chapters say | Chapter |
|---|---|---|
| Analytics and Optimisation Unit | Operates the solver; writes the oracle for the home-care routing problem, with outside review by the regional university; also the solver operator in the decision-rights register | 3, 19, 22, 25, 27, 28 |
| Health and social care | Home-care unit (weekly routing and rota), outpatient clinics (appointment scheduling), a regional laboratory, a breast screening programme, hospitals (operating-theatre scheduling) | 1, 3, 10, 11, 16, 17, 20 |
| Regional public transport unit | Bus-route, depot-timetable and regional timetable planning; a planning manager, a head of passenger services and a transport analytics function sit in it | 29 |
| Road and emergency service; technical department | Winter road-maintenance planning; buys and operates an automated road-maintenance machine, due March 2027; ambulance dispatch | 12, 13, 23 |
| Research and innovation office (research unit) | Writes external-claims and credit records, works with a regional university partner | 7, 22, 24, 28 |
| Governance and support functions | Architecture board, solver board (monthly), internal audit, legal counsel, data protection officer, information security function, quality and patient safety unit, HR systems unit, treasury (liquidity and pension obligations), procurement | 4, 18, 25, 27, 29, 31 |
| Staff voice | Local staff representatives; co-determination for carers' schedules (*AI Boss*, Chapter 23); a passengers' council; operators employ the bus drivers | 3, 25, 30 |

**People, by role title.** Executive officer (approves mandates; delegates adoption), Regional director of administration (sponsor in Chapter 25), Deputy regional director of administration (sponsor's delegate), Director of health services (problem owner and adopter of the scheduling problem), Chief medical officer (the quality and patient safety unit reports to the post), Head of home care (accountable for the rota credit record; validator at V3), Head of regional planning (Chapter 2), Public transport director (adopter, Chapter 30), Planning manager and Head of passenger services (Chapter 30), Head of transport analytics (Chapter 30), Clinical operations lead (domain expert), Verification engineer, Problem owner, Solver owner, Security officer, Screening lead, Head of the technical department. A *verification engineer* is "in post" in some chapters and not yet in others (Chapters 3, 5, 26, 27).

**Systems.** An in-house orchestrator and platform gateway with stop path; an in-house case-handling service and case-export service; a citizen-facing booking portal; a supplier's rota solver (version 2.4); a vendor's dispatch system; HR systems; a replay simulator for bus timetables. Hosting: a hosted solver service is procured in Chapter 29; the enclave of Chapter 26 has no outbound network and no production credentials.

**Regulatory position (the book's reading, not legal advice).** Provider and deployer of its own orchestration layer (AI Act Articles 3(3), 3(4), 3(11)); invokes neither research exclusion; a deployer of vendor high-risk systems with Article 26 and 27(1) duties; subject to the Cybersäkerhetslag (2025:1506) as a region and essential operator; treated as a contracting authority under the Swedish public procurement act (a reading, not a finding); not a financial entity under DORA (Chapters 2, 18, 23, 29, 30).

### In this book (*AI Hardware*)

*Illustrative; extended by the chapters that use it (principally Chapters 21, 24 and 25).* Nordvik Region has no data centre of its own and runs most of its workloads on a regional shared-services platform and a public cloud contract. Its demand is mixed and modest: document and case-handling assistants and a citizen-facing assistant (W2 Prefill and W3 Decode at interactive latency), retrieval over the authority's records (W4 Retrieve and embed), imaging analysis in the regional hospitals (W5 Perceive at the edge, at the modality), and occasional fine-tuning of small models (W1 Train, small). The heaviest work, the Analytics and Optimisation Unit's simulation and model development, uses a national or EuroHPC allocation. Two facts constrain every choice: data residency and sovereignty rules for health and social-care records, and public procurement. A district-heating network operated by a municipal company lies within reach of the region's candidate site (distance and temperature are set in Chapter 25 and nowhere else). Facts added by Chapter 25 (illustrative; the distance and temperature are set there and nowhere else): the candidate site lies in electricity area SE3; a first phase of 1.2 MW IT power at PUE 1.5 (1.8 MW rated input) with a 3 MW grid reservation; a municipal heat network of 120 GWh a year at 70 °C supply, 2 km from the site. The citizen-facing assistant has one ledger target, TKL-NR-2501, which supersedes the earlier illustrative targets of Chapters 2, 15 and 21. Hardware identifiers: HWD-NR, TKL-NR, SRD-NR, AIDR-1700 to AIDR-1749.

## Hansa Mutual

A multinational mutual insurance group headquartered in Hamburg, Germany, operating inside and outside the EU.

**Size.** About 9,500 employees and operations in seven countries (Chapters 1, 2, 5, 6, 14, 16, 17, 20, 25, 27, 28, 31). Only Germany is named (Chapters 18, 23, 28); the other six countries, premium income and balance sheet are not stated in the book. Some entities lie outside the Union (Chapter 2, Article 2(1)(c)); compute may sit outside the Union (Chapter 21); the agents of Chapter 26 run on a commercial cloud inside the Union.

**Functions and units, as the chapters name them.**

| Area | What the chapters say | Chapter |
|---|---|---|
| Model validation function | Organisationally separate from engineers and researchers; owns or runs the oracle, holds the private held-out sets; "model-validation unit" in Chapter 27 | 3, 19, 27, 30 |
| Actuarial function | Group actuarial function; actuarial research; second actuarial team; internal actuarial team; opinion on pricing methods | 2, 18, 20, 25, 28 |
| Group Quantitative Research | Reinsurance programme and portfolio optimisation | 3, 24 |
| Governance bodies | Group executive committee, management body, model-risk committee (Chapter 30) or model-risk function (Chapters 28, 31), second-line risk function, group procurement | 18, 27, 29, 30, 31 |
| Other functions | Claims handling across seven labour regimes, claims application, security (head of security), legal, compliance, third-party risk manager, engineering teams, risk engineers (underwriting), a health product lead | 9, 11, 14, 25, 26, 29 |

**People, by role title.** Group executive committee delegate, Head of model validation, Chair of the model-risk committee, Lead actuary (Chapter 30), Chief actuary (Chapters 22, 27), Head of the actuarial function (Chapters 18, 28), Head of actuarial research (Chapter 2), Head of Group Quantitative Research (Chapter 3), Chief claims officer (Chapter 25), Engineering lead, Reserving architect, Head of security, Third-party risk manager, Health product lead.

**Systems.** An internal catastrophe-loss model with a loss-aggregation stage (version 7.3.1 appears only in the facts ledger for Chapter 27); a premium-calculation library and pricing code; a reserving calculation; a claims application; a proof assistant (Lean) with a second kernel; a commercial cloud inside the Union with a fine-tuned model.

**Lines of business.** German motor third-party liability (Chapters 18, 28); reinsurance programme and catastrophe modelling (Chapters 3, 27, 29); a reduced scenario set for the quarterly capital model run (Chapter 30); health and life lines are hypothetical ("any life and health lines", Chapter 18), and no solver output is used in life or health pricing until the high-risk obligations apply (Chapters 18, 28, 30).

**Regulatory position.** Within the AI Act through Article 2(1)(c); Annex III point 5(c) for life and health pricing; DORA as an insurer (Article 2(1)(n), unless Article 2(3) removes it); Solvency II; the GDPR; export control for cross-border compute. German statutes were not opened (Chapter 23).

### In this book (*AI Hardware*)

*Illustrative; extended by the chapters that use it (principally Chapters 21, 22, 24 and 25).* Hansa Mutual runs a hybrid: commercial cloud inside the Union for the agents and assistants of its claims and underwriting functions (W2 and W3 at volume), colocation space in Germany for a fixed-size inference estate serving regulated workloads, and a research cluster used by actuarial research and Group Quantitative Research for training and fine-tuning (W1) and for catastrophe-model workloads. Compute used by entities outside the Union sits in a separate arrangement subject to export-control review. Its constraints are regulatory (DORA third-party risk, the AI Act obligations of Chapter 22, supervisory expectations on outsourcing) and commercial (cost per claim handled). Facts added by Chapters 13, 22 and 25 (illustrative assumptions): a research cluster of 512 H100-class accelerators; about 8% of the estate's tokens served through the cloud route; two distinct claim workloads (the cloud agents of Chapter 2 at about 7,500 output tokens a claim, and the estate case of Chapter 21 at 200,000 output tokens a claim on a reasoning-model anchor). Hardware identifiers: HWD-HM, TKL-HM, SRD-HM, AIDR-1750 to AIDR-1799.

## Programmes and identifiers

AI Decision Records of this book: AIDR-1700 to AIDR-1749 for Nordvik Region and AIDR-1750 to AIDR-1799 for Hansa Mutual. Other record types: HWD-NR-NNSS and HWD-HM-NNSS (hardware demand profile), TKL-NR-NNSS and TKL-HM-NNSS (token ledger target), SRD-NR-NNSS and SRD-HM-NNSS (site readiness record); NN is the chapter number and SS a sequence within it. The identifiers of earlier books (AIDR-1500 to 1599 in *AI Solver* and the ranges of the books before it) are not reused.

## Where each fact appears

| Fact | Chapters |
|---|---|
| Nordvik about 6,000 employees, 450,000 residents, Sweden | 21, 22, 24, 25 |
| Hansa about 9,500 employees, seven countries, Hamburg | 21, 22, 24, 25 |
| Nordvik's mixed demand, regional platform, district-heating network within reach | 17, 19, 24, 25 |
| Hansa's hybrid of cloud, German colocation and research cluster | 21, 22, 24, 25 |
