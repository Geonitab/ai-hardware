# Introduction: the question and the thesis {#introduction}

A European organisation that wants AI capacity has to decide what to build on, what to buy, what to rent, where to house it and how to power it, at a time when new generations of hardware arrive every year or two and the buildings, grid connections and contracts that carry them are measured in years and decades. This book asks how that decision should be made and tests six working conclusions against the evidence of December 2026. This chapter states the question, defines the five layers of the book (**L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy**) and the labels for the future, names the other concepts that run through every chapter, states the thesis in six parts (T0 to T5) with the observation that would show each one wrong, and says how the book is organised and what it leaves out. It builds on *Architecture as Code* ([1, Nordqvist, 2025](29_references.md#source-1)) and on the earlier volumes of the series, which it uses and does not repeat.

> *Research question: Which AI hardware should a European organisation build on, buy or rent, for which work, housed where and powered how, when the generations turn faster than the buildings that hold them and the unit that matters is the token and not the peak operation?*
>
> *Answer in brief: The book does not answer the question with a product. It argues that the decision runs in a fixed order, from the work to the ledger of tokens, to the class of architecture that fits, to the form of sourcing, to the site and the power, and that it is reopened when a generation turns. The thesis that supports this procedure is tested in Parts II to VI and judged in Chapter 26 in four words: supported, consistent, open and not tested. In brief, the movement of the binding constraint toward memory is supported inside products and for decode, and its present step to the grid connection is supported for the allocation of power to new large loads in three Nordic systems; the token ledger (T2) is supported with limits; fit beats rank (T1) is supported as a mechanism and open as a ranking; buildings are slower than the vendor cadence (T3) is supported at the Swedish grid connection for sites that wait for a new station and open overall; heat reuse (T4) is open, with the narrower claim that reuse lowers a district's heat production consistent with the one delivered case; and the effect of dependency on a European buyer (T5) is open, with the exposure supported.*

![The question, the thesis and the structure of the book](images/diagram_01_introduction.png)

*Figure 1.1: From the question of the book to the six parts of its thesis, the layers they concern and the chapters that test them. The arrangement is the book's own. Illustrative: the book's own arrangement of sources cited in the text.*

## Why the question is hard to answer from a product list

A product list answers the wrong question. A buyer who compares accelerators by their peak operations per second compares a specification and not a result, and the book shows in Chapter 2 and again in Chapter 15 how far the two can lie apart. A buyer who compares by the price of an accelerator-hour compares a price and not a cost of production, as Chapter 5 and Chapter 21 show. A buyer who chooses the chip first discovers that the grid connection, the permit, the cooling plant and the contract set the date at which anything runs, and that these have clocks of their own.

Three observations, each taken from a later chapter and each dated, set the problem. First, the range of racks is wide. A survey of operators in 2026 reports typical rack densities of 7.8 to 11 kW (E5), while the vendor specifies about 120 kW for the GB200 NVL72 rack-scale system, 135 kW designed for the GB300 NVL72 and up to 227 kW for a Vera Rubin NVL72 profile (E3; Chapter 16 holds the record) ([835, Uptime Institute, 2026](29_references.md#source-835)) ([149, NVIDIA Corporation, 2026](29_references.md#source-149)) ([839, NVIDIA, n.d.](29_references.md#source-839)) ([840, NVIDIA, 2026](29_references.md#source-840)). Second, the clocks differ. Vendors state an annual rhythm of system generations, which is a statement of intent and is labelled *expected* ([964, NVIDIA, 2025](29_references.md#source-964)), and where a new station on the Swedish transmission grid is needed, the operator's own phases sum to about 4.5 to 7.5 years, the book's sum of stated phases (Chapter 17) ([914, Svenska kraftnät, 2025](29_references.md#source-914)). Third, access to power is being rationed. On 3 December 2026 Svenska kraftnät announced that it gives no preliminary notices for new withdrawals of 50 MW or more until 30 June 2027, except for users that create the conditions for matching new generation (legal form open; Chapter 17) ([909, Svenska kraftnät, 2026](29_references.md#source-909)), and the rules of Norway, Denmark and others are changing in the same months (Chapters 17 and 18).

These observations do not by themselves decide anything. They show that a European organisation has to reason across layers, from the transistor to the grid, and that the evidence for each layer is of a different kind and of a different quality. The book is organised to keep those differences visible.

## What the series gives this book

The book is Book 17 of The Transformed Architecture, and it refers only to Books 1 to 16. It does not restate them. It uses five things from them, and summarises two volumes in a paragraph each so that the reader has no gap.

*Architecture as Code* ([1, Nordqvist, 2025](29_references.md#source-1)) supplies the method of putting a decision and its evidence under version control; this book applies it to hardware, so that its artefacts (a thesis register in this chapter, an AI Decision Record in Chapter 24, a data-centre disclosure record in Chapter 22) are files that can be reviewed and diffed. *AI Governance* (Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)) supplies the usage modes, from **Mode 0 Ambient AI** to **Mode 5 Autonomous production agents**, which this book uses as the demand side, and its Chapter 22 supplies the three labels for the future, defined below. *AI Platform and Security* (Chapter 13) ([3, Nordqvist, 2026](29_references.md#source-3)) treats infrastructure, compute and European digital sovereignty from the platform side. *AI Solver* (Chapter 21) ([9, Nordqvist, 2026](29_references.md#source-9)) treats the compute, energy and cost of a solution that has to search a large space.

*AI Environment* ([7, Nordqvist, 2026](29_references.md#source-7)) measures the footprint of AI: its energy, carbon, water and materials. Its Chapters 5 and 6 treat the footprint of a model and of a use, its Chapter 10 treats rebound and the growth of demand, and its Chapter 18 treats data centres in Europe. The series concluded there that per-unit figures were falling while data-centre totals rose, a pattern consistent with rebound and not a demonstration of it. This book supplies the hardware side of that account: what a generation of accelerators does to the energy and cost of a token (Chapter 15), and what the building and the grid then allow (Chapters 16 to 19). It does not use *AI Environment* as evidence for a fact about hardware.

*AI Export Control* ([8, Nordqvist, 2026](29_references.md#source-8)) treats the controls on chips, systems, interconnect, software and technology (its Chapter 6), on services and remote access, where cloud compute can itself be an export (its Chapter 8), on Europe's own controls with Sweden as the worked case (its Chapter 14) and on compute that sits elsewhere (its Chapter 4). This book takes those controls as design inputs and cites them where a hardware choice meets them (Chapters 4, 5, 12, 13 and 20). It does not repeat the classification of items, which that volume holds.

A reference to an earlier volume in this book supports a conclusion of the series. It never stands in for an external source for a fact about a product, a price or a rule.

## The question

The question has five parts, and each of its words carries a choice.

*Which AI hardware* means a class of architecture first and a product second: GPUs, TPUs and other custom ASICs, dataflow and wafer-scale designs, FPGAs, NPUs, CPUs and, assessed by their readiness and not recommended for purchase, the approaches beyond digital silicon (Part II). *A European organisation* means an enterprise or a public authority subject to European law, whose scale lies between a few accelerators and a few thousand; the book does not address a hyperscaler that designs its own chips, though it uses their published papers. *Build on, buy or rent* means the sourcing form: own the hardware in an owned or leased facility, colocate it, rent it from a cloud or neocloud, or buy tokens from a hosted model (Chapters 21 and 24). *Housed where and powered how* means the site, the grid connection, the supply contract and the use of the heat (Chapters 16 to 19). *The unit that matters is the token* means that the comparison is made on the token ledger, defined below, and not on peak operations or list price.

The reader of the book is an architect, a technology or infrastructure leader, a procurement or public-sector leader, a board member or a funder, or an employee representative who has to understand what the organisation is being asked to commit to. The standard is that of a thesis: every number is dated, graded and traceable, every statement about the future is labelled, and what the evidence cannot decide is said to be open.

## The five layers

The book divides the system that produces a token into five layers. The layers are the red thread: each chapter says which of them it concerns, by these names.

**L1 Silicon** is the arithmetic: the processor, its matrix units, its numerical formats and the process and packaging that make it. Chapters 3 to 8 and Chapter 10 treat it. **L2 Memory** is the store of weights and the cache of a running request: on-chip SRAM, high-bandwidth memory, DRAM and the tiers behind them, with their bandwidth and their capacity. Chapter 9 treats it, and Chapters 4, 6 and 14 meet it from the architecture side. **L3 Interconnect** is the fabric between chips: the scale-up network inside a rack-scale domain, the scale-out network between racks, and the optics. Chapter 11 treats it. **L4 Facility** is the building, its power distribution, cooling plant, permits and the heat that leaves it. Chapters 16, 17 and 19 treat it. **L5 Energy** is the supply of electricity: the grid connection, the contract, on-site generation and the flexibility of the load. Chapters 17 and 18 treat it. Systems and software (Chapter 12), training and inference (Chapters 13 and 14), supply chain (Chapter 20), economics (Chapter 21), law (Chapter 22) and operation (Chapter 23) cut across the layers and are treated in the terms of the layer they bear on.

The layers are an analytical device, not a claim that nature joins them at these seams. In a rack-scale system the unit of delivery moved from a board to a rack whose power and cooling the facility must supply, which joins L1 to L4 in one specification (Chapters 4 and 16); the loss rate of a cluster is an operating loss within L1 and L2 and not a layer of its own (Chapter 23).

## The other concepts that run through the book

Each concept below is defined once, in its home chapter. Here it is named, with its home, so that the reader can recognise it in every chapter.

**The binding constraint** is the layer with the lowest attainable rate at a stated operating point (Chapter 2). It belongs to a system, a workload and a batch size and not to a generation as a whole, a point Chapter 14 sharpens: prefill and decode bind different layers on the same chip. **The workload classes** are **W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed** and **W5 Perceive at the edge** (Chapter 2). **The token ledger** is the set of terms in which hardware is compared: tokens per second per user, per accelerator and per rack; joules per token at the wall and at the meter; and euro per million tokens, each at a stated model, precision, context length and latency target (Chapter 2 gives the method, Chapter 15 the record and Chapter 21 the cost). **The evidence grades** are **E1 Independently measured**, **E2 Standard or peer-reviewed**, **E3 Vendor specification**, **E4 Vendor-reported result** and **E5 Estimate**; every quantitative claim about a product carries one, and a chapter never states a figure at a higher grade than its source supports (Chapter 2). **The usage modes** are those of *AI Governance* (Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)).

## The labels for the future

Every statement about the future in this book carries one of three labels, taken from *AI Governance* (Chapter 22) ([2, Nordqvist, 2026](29_references.md#source-2)). *Observable* means happening now and documented. *Expected* means supported by a stated trend or by a decided instrument, such as an adopted regulation with a date or a vendor's stated plan, and is attributed to the body that makes it. *Speculation* means plausible and unsupported by present evidence. A forecast is attributed to its maker and is not turned into a finding by being quoted. The author's own projections are confined to labelled sections of the concluding chapters; in the middle chapters, where a chapter draws a conclusion of the book's own, it does so in a section headed as a conclusion and says that it is the book's reading.

## The thesis

The thesis has six parts. They are the author's working conclusions and are not findings of any source. Each is testable: each is stated so that an observation could show it wrong, and each is assigned to the chapters that test it. Chapter 26 judges them.

The wording below is the wording after the chapters were written. The thesis was formulated before the evidence was gathered, and two parts needed to change because the evidence separates what the first wording joined. T0 combined four claims that Chapters 4, 15, 17 and 18 test with different evidence. T3 spoke of chips replaced "in quarters", for which Chapter 17 found no source; it now compares the buildings with the two clocks that the evidence supplies, the vendors' cadence and the buyer's accounting life. The falsifiers of the first formulation are kept except one: T5's now concerns a buyer's delivery time or cost, because the only measured effects in the record fall on vendors, and the first wording did not say whose. T0(b) and T0(c), which the first formulation did not separate, have falsifiers of their own, and three reading rules follow the table.

**T0, the binding constraint moves.** Four claims. (a) *Movement:* over the generations of AI hardware the limit on capacity has moved from arithmetic (L1 Silicon) to memory bandwidth and capacity (L2 Memory) and to the fabric between chips (L3 Interconnect). (b) *The present step:* at present, for new capacity in named areas, the limit lies in the building and the power that feed the hardware (L4 Facility, L5 Energy). (c) *Unit cost:* each generation lowers the energy and cost of a token at constant quality. (d) *Demand:* total demand has so far grown faster than unit cost has fallen (the rebound of *AI Environment*, Chapter 10).

**T1, fit beats rank.** No architecture is best at everything. GPUs, TPUs and other custom ASICs, dataflow and wafer-scale designs, FPGAs, NPUs and CPUs each fit some of the workload classes W1 to W5 and fail others, and the fit depends on batch size, context length, latency target and numerical precision as much as on the chip.

**T2, the token ledger is the unit.** Peak operations per second and list price mislead. Architectures are compared on the token ledger, each term at a stated model, precision, context length and latency target, with an evidence grade.

**T3, buildings are slower than chips.** Buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (expected) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip. The last sentence is the book's own inference about the order of decisions; no source documents a buyer who bound the chip late, and Chapter 26 labels it *speculation* on present evidence.

**T4, heat is an asset only where there is a sink.** Reusing heat works where a customer at the right temperature sits close by and the contract and the plant fit, with Nordic district heating the best-documented European case; elsewhere it is small or absent. Reuse lowers the net energy use of a district. It does not lower the data centre's own electricity demand.

**T5, dependency is an architectural risk.** Concentration in foundry, advanced packaging and high-bandwidth memory, export controls and a proprietary software stack are design inputs. Optionality (portable software, more than one source, contract terms, a second site) is bought deliberately and has a price.

### What would show each part wrong

A claim that no observation could contradict is not a claim. Table 1.1 gives, for each part, the observation that would show it wrong, so that Chapter 26 can check it one by one and a reader can check it for themselves. Where an observation could be read in more than one way, a reading rule follows the table.

| Part | Would be shown wrong by | Tested mainly in |
|---|---|---|
| T0(a) movement | A generation in which the binding constraint of leading deployments did not move, or moved against the order L1, L2, L3 | Chapters 3, 4, 5, 6, 9, 11, 13 |
| T0(b) present step | Evidence that new capacity in the named areas was not limited by the grid, the building or the permit | Chapters 16, 17, 18, 20 |
| T0(c) unit cost | A generation that did not lower the cost or energy of a token at constant quality | Chapters 10, 15, 21 |
| T0(d) demand | A documented fall in total demand when unit cost falls | Chapters 15, 18 |
| T1 fit beats rank | One architecture matching the best of the others on cost and energy per token across W1 to W4 at stated latency, at scale, shown by independent measurement | Chapters 4 to 8, 12, 14 |
| T2 ledger is the unit | Evidence that peak figures or list prices predict token cost as well as the ledger does | Chapters 2, 5, 10, 14, 15, 21 |
| T3 buildings are slower | A grid connection and building for a comparable load delivered within the interval between vendor generations (about a year); or buildings retired or rebuilt within the accelerators' accounting life of five to six years; or a documented buyer that decided the chip late and kept both the schedule and the connection | Chapters 12, 16, 17, 18, 21, 22, 23, 24 |
| T4 heat reuse | Heat reuse at scale outside areas with a heat network, or evidence that reuse changes the electricity demand of the data centre | Chapters 16, 19, 22 |
| T5 dependency | Supply, controls and software lock-in having no measurable effect on a buyer's delivery times or cost | Chapters 3, 5, 8, 11, 12, 13, 20, 21, 23 |

*Reading rule for T3.* The two clocks are not of the same kind. The vendor cadence is a statement of intent and is labelled *expected*; the buyer's accounting life is a policy filed by companies (2 to 6 years for servers in Chapter 21, Table 21.6) and is not an economic life. The book judges the first sentence of T3 against the vendor cadence, the statement that buildings last decades as an accounting fact, and says that the economic life of accelerators is open. The order of decisions (the last sentence) is judged on whether a documented case exists.

*Reading rule for T5.* A measured effect on vendors or operators (a price rise, a deferral, a charge) is not a measured effect on a European buyer's delivery time or cost. The falsifier concerns the buyer. Where the evidence holds only the first, the book says so.

*Reading rule for all.* Absence of a disconfirming observation in the evidence this book read is not a test the claim has passed. Chapter 26 separates three outcomes: the observation was looked for, found and met; looked for and not found in an evidence base that could have shown it; and not testable on the evidence at hand.

### The verdicts

Each chapter's Summary states what it established for the claims it tests, and Chapter 26 draws the verdicts together in four words, used in the same sense by every chapter. *Supported*: the evidence read supports the claim, or the narrower claim that is named, and none read contradicts it; the grade of the evidence is given and the limits are listed. *Consistent*: the evidence fits the claim, but nothing read could have shown the claim wrong, so it is not a test. *Open*: the evidence cannot decide, because it is absent, or points both ways, or is not independent of the party it favours, or the chapters differ. *Not tested*: no chapter examined the claim or its falsifier. A claim with parts receives one word per part, and a narrower claim is named in the verdict and not hidden in a qualification.

### The thesis register

The register of the six parts is a file under version control. Chapter 26 holds the same file with a verdict and the evidence behind each, in the four words above.

```yaml
# thesis-register v1 (Chapter 1): claims, falsifiers, chapters that test them.
as_of: 2026-12-04
claims:
  - id: T0a
    claim: The binding constraint moves L1 -> L2 -> L3 over generations.
    falsifier: A generation in which the constraint of leading deployments did not move.
    tested_in: [3, 4, 5, 6, 9, 11, 13]
  - id: T0b
    claim: At present, new capacity in named areas is limited by L4 and L5.
    falsifier: New capacity in those areas not limited by grid, building or permit.
    tested_in: [16, 17, 18, 20]
  - id: T0c
    claim: Each generation lowers energy and cost per token at constant quality.
    falsifier: A generation that did not.
    tested_in: [10, 15, 21]
  - id: T0d
    claim: Total demand has grown faster than unit cost has fallen.
    falsifier: A documented fall in total demand when unit cost falls.
    tested_in: [15, 18]
  - id: T1
    claim: Fit beats rank across W1 to W5.
    falsifier: One architecture matching the best of the others across W1 to W4, independently measured.
    tested_in: [4, 5, 6, 7, 8, 12, 14]
  - id: T2
    claim: The token ledger, not peak or list price, is the unit.
    falsifier: Peak or list price predicting token cost as well as the ledger.
    tested_in: [2, 5, 10, 14, 15, 21]
  - id: T3
    claim: Buildings are slower than the vendor cadence of chips (grid connection and construction take years, buildings last decades; vendors release a generation about once a year (expected); buyers keep accelerators about five to six years); site and power are decided before the chip.
    falsifier: A connection and building delivered within a vendor generation; buildings retired within the accelerators' accounting life; a documented buyer that decided the chip late and kept schedule and connection.
    comparators: [vendor_cadence_1y_expected, buyer_accounting_life_5_to_6y]
    tested_in: [12, 16, 17, 18, 21, 22, 23, 24]
  - id: T4
    claim: Heat reuse needs a sink; it does not lower the facility's own electricity demand.
    falsifier: Reuse at scale without a network, or reuse changing the facility's demand.
    tested_in: [16, 19, 22]
  - id: T5
    claim: Dependency is an architectural risk; optionality has a price.
    falsifier: No measurable effect of supply, controls or lock-in on a buyer's delivery or cost.
    tested_in: [3, 5, 8, 11, 12, 13, 20, 21, 23]
```

## How the evidence is read

The book rests on documents opened and recorded, not on memory. Every chapter has a claims ledger with the source, address, date of retrieval, exact quotation, evidence grade and limitation of each claim, and the bibliography is the only list of sources the chapters may cite. State of the market is as of 4 December 2026; the few statements that rest on later documents carry their own date. Announced is not available: a roadmap is labelled *expected* and the vendor named, and a product that has shipped is dated by its first general availability or first documented deployment. A vendor-reported result is E4 and never carries a conclusion alone. A figure's boundary is stated (chip, board, node, rack, facility at the wall, grid at the meter), and a comparison is like with like or says that it is not.

Three limits follow, and they apply to every chapter. The book makes no measurements of its own: where it computes, from a roofline bound to a cost per million tokens, the figure is a derived estimate (E5) with its inputs shown. Much of the public evidence on hardware is written by the vendors it describes, and the one audited benchmark series that Chapter 15 relies on covers one model. And the evidence base is the sources found and read in this book; it is not a census of the market, and a chapter that finds no source says so and does not infer that none exists.

Legal statements are attributed to the instrument and article, with their status as of the date, and are framed as organisational and architectural implications, not as legal advice. The AI Act's own terms are used: provider, deployer, high-risk AI system, general-purpose AI model, systemic risk.

## How the book is organised

**Part I, The question** (Chapters 1 and 2) states the question and the thesis and then fixes the vocabulary and the method: the arithmetic of what AI computes, the roofline, the binding constraint, the workload classes, the token ledger and the evidence grades. Chapter 2 is the one place where the method is defined, and every later chapter uses it.

**Part II, Silicon: the architectures** (Chapters 3 to 8) follows how AI hardware came about and what each architecture is good at. Chapter 3 gives the history as an argument about the end of free speedup. Chapters 4 to 7 treat GPUs, TPUs and custom ASICs, dataflow, wafer-scale and reconfigurable chips, and CPUs, NPUs and the edge. Chapter 8 assesses the approaches beyond digital silicon by their readiness, and says what would have to be true for each to matter to a buyer. This part tests T1 most directly and T0(a) in part.

**Part III, Memory, numbers and networks** (Chapters 9 to 12) treats the layers that decide how fast a chip delivers what it computes: memory (Chapter 9), numerical formats (Chapter 10), the interconnect (Chapter 11) and the systems and software that carry them, with the question of lock-in (Chapter 12). It tests T0(a), T1 and T5.

**Part IV, Tokens** (Chapters 13 to 15) turns to the work. Chapter 13 treats training, Chapter 14 inference, and Chapter 15 sets the record of the token ledger across generations, which is the book's central empirical test of T2 and of the unit-cost part of T0.

**Part V, Infrastructure** (Chapters 16 to 20) moves from the chip to what houses and feeds it: power and cooling (Chapter 16), the sequence from decision to first token (Chapter 17), the supply of energy (Chapter 18), heat reuse and efficiency (Chapter 19) and the supply chain and its geopolitics (Chapter 20). It tests T0(b), T3, T4 and T5.

**Part VI, Decisions** (Chapters 21 to 25) turns the evidence into a decision. Chapter 21 treats cost and utilisation, Chapter 22 the European law that reaches the hardware, the facility and the product, and Chapter 23 operation, security and retirement. Chapter 24 gives the decision method, and Chapter 25 applies it to Nordvik Region and Hansa Mutual with numbers.

**Part VII, Conclusions** (Chapter 26) judges T0 to T5 against the evidence of the whole book, checks the observations of Table 1.1 one by one, introduces no new evidence, and ends with what a reader can do. The appendices hold the glossary, the long versions of the artefacts and the list of sources.

Readers with a different purpose can enter at different points. An architect who has to specify a system reads Chapter 2, then the chapter of the architecture concerned, then Chapters 14 and 24. A technology or infrastructure leader who has to decide on a site reads Chapters 16 to 19 and 21. A procurement lead reads Chapters 12, 21, 22 and 24. A board or a funder reads this chapter, the Summaries of Chapters 15, 17, 21 and 24, and Chapter 26. An employee representative who has to understand what the organisation is asking staff and suppliers to commit to reads the same, and Chapters 23 and 25 for the operating duties and the worked cases. Every chapter ends with a Summary that says what it established for the claims it tests.

## What the book does not cover

The book does not cover chip design as an engineering discipline or fabrication process physics beyond what a buyer needs in order to read a roadmap and a supply risk (Chapters 3 and 20). It does not cover model architecture, training methods or the quality of models, except where they set the demand on hardware (Chapters 2, 10, 13 and 14). It does not treat quantum computing as a product, only the relation of quantum computing to AI and what has been demonstrated (Chapter 8). It does not rank vendors, recommend a product or give a price list; prices appear as dated inputs to derived estimates. It does not give legal advice. It does not cover consumer devices except as a case of W5 Perceive at the edge, nor fire safety, noise or seismic design of buildings, nor the economics of the model businesses that run on the hardware. Each chapter states what it does not claim, once, where the reader would otherwise assume it.

### Across the usage modes

The usage modes ([2, Nordqvist, 2026](29_references.md#source-2)) are the demand side, and the question of the book bears differently on each of them. The table is the book's reading, and the later chapters give the evidence.

| Mode | What the question becomes | Chapters |
|---|---|---|
| Mode 0 Ambient AI | Mostly a question of the supplier's hardware and the contract; edge hardware only where the data class or the network fixes the location | 7, 24 |
| Mode 1 Conversational assistants | Interactive decode at a stated latency and cost per user; usually bought as tokens | 14, 15, 21 |
| Mode 2 Embedded workplace assistants | Long-context prefill and retrieval; capacity and tier of memory | 9, 14, 24 |
| Mode 3 Agentic work tools | Reasoning tokens and long contexts raise the tokens per task; cost per task joins the ledger | 14, 15 |
| Mode 4 Built AI applications | The whole method, from the demand profile to the exit test | 12, 21, 24 |
| Mode 5 Autonomous production agents | Continuous load that tolerates little curtailment: reserved capacity, firm power, a tested second platform | 17, 18, 24 |

### Nordvik Region and Hansa Mutual

*Illustrative, and consistent with `docs/EXAMPLE_ORGANISATIONS.md`. Chapter 25 holds the worked cases, and this chapter adds no number to either profile.*

The two fictional organisations of the series carry the question through the book. **Nordvik Region**, a regional public authority in Sweden, has no data centre of its own and runs most of its work on a regional shared-services platform and a public cloud contract. Its demand is mixed and modest: assistants for documents and cases and a citizen-facing assistant (**Mode 1 Conversational assistants**, whose single ledger target is TKL-NR-2501 in Chapter 25), retrieval over its records, imaging analysis in its hospitals and occasional fine-tuning of small models, with its heaviest work on a national or EuroHPC allocation. Data residency and sovereignty rules for health and social-care records and public procurement constrain every choice, and a municipal district-heating network lies within reach of its candidate site. For Nordvik the question is first whether to own anything at all.

**Hansa Mutual**, a multinational mutual insurer headquartered in Hamburg, runs a hybrid: commercial cloud inside the Union for the assistants of its claims and underwriting functions, colocation space in Germany for a fixed estate that serves regulated workloads, and a research cluster for training, fine-tuning and catastrophe-model work. Compute used by entities outside the Union sits in a separate arrangement under export-control review. Its constraints are regulatory (DORA third-party risk, the AI Act obligations of Chapter 22) and commercial (cost per claim handled). For Hansa the question is how to divide work among three forms of sourcing and what would make it change the division. Chapter 24 gives the method and Chapter 25 runs it for both.

## Summary

This chapter stated the question of the book: which AI hardware a European organisation should build on, buy or rent, for which work, housed where and powered how, when the generations turn faster than the buildings and the unit that matters is the token. It defined the five layers, **L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy**, named the concepts that run through every chapter with their home chapters (the binding constraint, the workload classes **W1 Train** to **W5 Perceive at the edge**, the token ledger, the evidence grades **E1** to **E5** and the usage modes) and defined the three labels for the future.

It stated the thesis in six parts, T0 to T5, with T0 divided into movement, the present step, unit cost and demand, and gave for each the observation that would show it wrong, with reading rules for the two clocks of T3, for a measured effect in T5 and for the difference between an observation not found and a claim tested. It gave the four verdict words that Chapter 26 uses (supported, consistent, open and not tested), and a thesis register as a file under version control. The wording is the one reached after the chapters were written, and it differs from the first formulation in two respects that the evidence required: T0 is split because its parts are tested by different evidence, and T3 compares the buildings with the vendor cadence and the buyer's accounting life, since no source supports replacement in quarters.

It said how the evidence is read, as of 4 December 2026, with the limits that follow from a book that makes no measurements of its own, and how the seven parts are organised, and it said what the book does not cover. Chapter 2 turns from the question to the method: what AI computes, how to count it, and what a comparison must state before two figures can be set side by side.

## Sources

1. **Nordqvist, G. (2025).** *Architecture as Code.* The Transformed Architecture, Book 1. ([1, Nordqvist, 2025](29_references.md#source-1))
2. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
3. **Nordqvist, G. (2026).** *AI Platform and Security.* The Transformed Architecture, Book 3. ([3, Nordqvist, 2026](29_references.md#source-3))
4. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14. ([7, Nordqvist, 2026](29_references.md#source-7))
5. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15. ([8, Nordqvist, 2026](29_references.md#source-8))
6. **Nordqvist, G. (2026).** *AI Solver: Using Artificial Intelligence to Solve Extremely Complex Problems in European Enterprises and Public Authorities.* The Transformed Architecture, Book 16. ([9, Nordqvist, 2026](29_references.md#source-9))
7. **Uptime Institute (2026).** *Uptime Institute Global Data Center Survey 2026* (UII Keynote Report 209, July 2026). ([835, Uptime Institute, 2026](29_references.md#source-835))
8. **NVIDIA.** *Hardware, NVIDIA DGX GB Rack Scale Systems User Guide.* ([149, NVIDIA Corporation, 2026](29_references.md#source-149))
9. **NVIDIA.** *FAQ, NVIDIA Mission Control Software Administration Guide (version 2.3.0).* ([839, NVIDIA, n.d.](29_references.md#source-839))
10. **NVIDIA (2026).** *NVIDIA Vera Rubin Datasheet.* ([840, NVIDIA, 2026](29_references.md#source-840))
11. **NVIDIA (2025).** *GTC 2025: Announcements and Live Updates (keynote summary).* NVIDIA Blog. ([964, NVIDIA, 2025](29_references.md#source-964))
12. **Svenska kraftnät (2025).** *Principer och vägledning för anslutning till Stamnätet* (2025-07-01). ([914, Svenska kraftnät, 2025](29_references.md#source-914))
13. **Svenska kraftnät (2026).** *Besked om nya stora elanslutningar pausas för att värna elförsörjningen* (news item, 2026-12-03). ([909, Svenska kraftnät, 2026](29_references.md#source-909))
