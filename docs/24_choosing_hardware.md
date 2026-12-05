# Choosing hardware: from workload to architecture {#choosing-hardware}

A choice of AI hardware is a sequence of decisions that run on different clocks: a model changes in weeks, a chip generation in about a year, a grid connection and a building in years. This chapter turns the evidence of Chapters 2, 4 to 8, 12, 14 to 21 and 23 into a procedure of six steps that a buyer can run, record and reopen. It ties steps 3 to 5 to the layers they concern (step 3 to **L1 Silicon**, **L2 Memory** and **L3 Interconnect**, step 4 to **L4 Facility** and **L5 Energy**, step 5 to software on every layer), and it works with the workload classes **W1 Train** to **W5 Perceive at the edge**, the token ledger and the evidence grades **E1** to **E5**. Its demand side is the usage modes **Mode 0 Ambient AI** to **Mode 5 Autonomous production agents**. It relies on four of the book's theses: T1 (fit beats rank), T2 (the token ledger is the unit), T3 (buildings are slower than the vendor cadence of chips) and T5 (dependency is an architectural risk). It adds no evidence to them; the Summary states what would contradict each, and Chapter 26 judges them. T0 and T4 enter only as inputs from earlier chapters. The procedure is the book's own proposal, and the sentences that draw the book's own conclusions say so.

*Research question: Which sequence of decisions turns a stated workload into a defensible choice of architecture class, sourcing form, site and power, and which conditions reopen that choice, on the evidence of Chapters 2 to 23?*

*Answer in brief: Six steps with a return loop: a demand profile, targets in the terms of the token ledger, fit screens, the sourcing form followed by site and power, a portability test with exit conditions, and a review point. The evidence supports fit by workload class and latency tier and holds no observation that ranks architecture classes at stated latency, so screens eliminate before any score ranks; but only S1 and S2 can do so by class, and S3 to S6 need the sourcing form or the test. The sourcing form determines which later decisions the buyer owns. Site and power are decided after the sourcing form and bound first in the calendar, the chip last (*speculation*). A weighted score documents a judgement, and its rank can reverse when one weight moves by 0.05. The method is untested: no source in this book's bibliography compares buyers with and without it. The chapter adds no evidence to the theses; the verdicts that the earlier chapters support are T1 supported in part, T2 supported with limits, T3 open and T5 supported in part (Chapter 26).*

![The six steps of the method, the order in which site, power and chip are bound, and the review loop](images/diagram_24_choosing_hardware.png)

*Figure 24.1: The decision order (steps 1 to 6) and the calendar order that differs from it for an owner or a colocation tenant: the site and power request starts once the sourcing form and an envelope class are set, and the chip is bound at the latest date that does not move energisation. A review trigger reopens the targets and the screens, not the whole method. Illustrative: the book's own arrangement of sources cited in the text.*

## The argument in seven propositions

1. **Demand is stated before hardware is named** (a design rule): workload class, usage mode, model, context, latency tier and volume, since the earlier chapters show one chip binding on different layers in different cells (T1).
2. **Targets are set in the ledger's terms before any candidate is scored.** A peak figure, a list price or a vendor multiple is turned into a ledger line or not used (T2).
3. **Fit eliminates before it ranks.** Capacity and tier eliminate by architecture class; availability and the envelope are applied per option once the sourcing form is known; evidence and portability stay open until the buyer's own test. Among the survivors, the ledger at the buyer's measured utilisation is the cost criterion (T1, T2).
4. **The sourcing form determines which later decisions the buyer owns** (a design rule). Renting turns site and power into contract terms; colocating or owning makes them the buyer's long clock (T2, T3, T5).
5. **Site, power and chip have two orders.** They are decided after the sourcing form and, where a site or connection is needed, bound before the chip unless the chip is scarce (T3). No documented case of late binding exists, so it is *speculation*.
6. **Optionality is bought as a test, a clause and a price.** Exit conditions are measurable, and the price of optionality is an assumption because no source measures it (T5).
7. **A choice is a dated hypothesis** (a design rule), with a review date and triggers.

Two counter-positions, that a decision method is false precision in a market that moves this fast and that envelope-first planning strands capital, are stated at their best after the method.

## What the method does not claim

The method does not rank products and does not say which architecture is best. It does not replace measurement: the decision uses a ledger line graded E1 where one exists and the buyer's own measurement on its own workload where it does not (Chapter 2). It is not legal advice; obligations enter as parameters of the record and are attributed to the instruments in Chapter 22. The screens as written fit W2 to W4 and, for the edge, W5 through Chapter 7; W1 Train, whose demands on fabric, failure and flexible load are those of Chapter 13, is not screened here and lies outside what this chapter can say about T1. And the method is untested: no source in this book's bibliography compares outcomes of buyers with and without such a procedure, and none measures a buyer's loss from the cases of Table 24.3. The decision-analysis literature was not searched for such studies.

## Step 1: characterise demand

The first artefact is the hardware demand profile (an HWD record, in the identifier form of Chapter 25), with five fields per workload, those on which the earlier chapters show a result to depend.

- **Workload class.** W1 Train, W2 Prefill, W3 Decode, W4 Retrieve and embed, W5 Perceive at the edge. The same chip is compute-bound in prefill and memory-bound in decode at small batch, so the two classes are separate lines even for one service (Chapter 2; Chapter 14, Proposition 1).
- **Usage mode.** The demand side of the series (*AI Governance*, Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)), because the mode sets who waits and what continuity is required (Table 24.4).
- **Model, precision and context.** Weights and key-value cache set the memory a replica needs, and context can move a workload from a batched to a one-sequence regime (the worked example below).
- **Latency tier.** Chapter 14 names three tiers by what is waiting: Live (a person waits), Completion (a process waits for a finished answer) and Deadline (hours). They do not map onto the MLPerf categories, and Interactive with a capital letter means that category only (Chapter 14). On one audited model, at the Interactive limits, the Llama 2 70B per-accelerator rate was 0.57 (H200), 0.63 (B200) and 0.70 (MI355X, not re-verified at the primary file) of the Offline rate: three cells that Chapter 14 calls a selected subset of a range of 0.32 to 0.71 across eight-accelerator systems and 0.32 to 0.85 across all available cells ([776, MLCommons, 2025](29_references.md#source-776)) ([353, MLCommons, 2026](29_references.md#source-353)). In the same series the MI355X was 3.7 and 2.1 per cent above the B200 in Offline and Server. In these three cells, one model and a selected subset, the tier cost 30 to 43 per cent of the Offline rate and the vendor gap was 2.1 to 3.7 per cent (Chapter 14). The tier is a design decision recorded with an owner and a measurement method, since no source sets a legal or procurement latency requirement for a public service (Chapter 14).
- **Volume.** Concurrent sessions at the peak, tokens per day, and the occupancy: the share of paid hours with load. Occupancy and the load in busy hours together set utilisation, which decides cost, as step 2 shows.

Workloads outside W1 to W5, such as the simulation of Chapter 2, are not candidates for the screens below and are handled by an allocation or a separate record.

## Step 2: set the targets in the ledger's terms

The target is a token-ledger target (a TKL record): model, precision, input and output context, latency target, and then the terms that Chapter 2 defines, each with its boundary: tokens per second per user, per accelerator and per rack, joules per token at the wall and at the meter, and euro per million tokens. Two rules from the earlier chapters bind the target.

*A ledger line is valid only with its conditions.* A line without model, precision, context, latency target, grade and date is not a ledger line (Chapter 2, the definition of the token ledger). The default of Chapter 2 is kept: a claim with two or more required fields not stated is not used in a decision.

*A target is not a result.* Measured values are filled in by the test of step 5.

Three facts from the evidence tell the buyer what to put in the cost term. First, cost per token is proportional to 1/u, where u is billable utilisation: billable output tokens divided by the benchmark's tokens per second times the paid seconds. Chapter 21 splits u into the occupancy a, the share of paid hours with load, and the headroom b, the load in busy hours as a share of saturation, so that u = a x b. On Chapter 21's reading, which the cited paper does not state, a driver figure of 97 or 99 per cent sat beside streaming-multiprocessor activity of about 40 per cent in two clusters (E4) ([1171, Hu et al., 2024](29_references.md#source-1171)), and in one marketplace 17.7 per cent of 30,000 GPUs served 1.35 per cent of requests (E4, the authors' own system) ([1172, Xiang et al., 2025](29_references.md#source-1172)). The target should name which utilisation it uses and state a planned value. Second, in the book's model capital recovery is about two thirds of the own cost of a token, and electricity is 6.7 to 7.1 per cent at the Swedish price excluding taxes and 15.5 to 16.2 per cent at the German price including taxes (Chapter 21, E5), so a target set on joules alone covers a minor term of the euro figure, although joules set the connection ceiling (Chapter 18). Third, a ledger target resting on peak operations would have misled in the one case where the book can check it. Per-accelerator throughput of a B200 against an H100 in the same audited round was about 3.2 times at a fixed model and accuracy target, with FP4 weights against FP8 inside the ratio (E1, derived), while the peak ratios were 2.3 at equal precision and 4.5 across FP4 and FP8 (Chapter 15). The peaks bracketed the measurement and did not predict it. A bracket of nearly a factor of two holds most values and cannot fail, so this one pair illustrates T2 and does not test it; peak ratios within 10 per cent of the measured ratio across several pairs would have supported the peak.

## Step 3: choose the architecture class by fit

### Screens before scores

The method applies six screens. S1 and S2 eliminate an architecture class when they fail. S3 and S6 depend on the sourcing form, since availability differs between a rented and a bought part and the envelope is a condition only once the form says who provides it, so they are applied per option after step 4: S3 eliminates, and S6 returns a condition, written as text, for the record (an unmet condition makes the option unavailable at that site until met by contract). S4 and S5 are open until the test of step 5 produces their evidence; S4 then closes or the option leaves, and S5 eliminates on a fail unless the dependence is priced. An option with an open screen is a provisional selection, and an option that fails after the test leaves the list and the buyer returns to step 3.

| Screen | Question | Evidence it rests on |
|---|---|---|
| S1 Capacity and unit | Do weights and the key-value cache of the target context fit one unit of deployment (an accelerator, a node or a scale-up domain, which brings in L3 Interconnect) at a batch the tier allows? | Chapter 2, tests 1 and 3; Chapter 14, Proposition 2 |
| S2 Tier | Is the per-user rate of the tier met at that batch? | Chapter 14, latency tiers |
| S3 Availability (per option, after step 4) | Does the part ship and can it be ordered in the planning window? Announced is not available. | Chapter 14, Table 14.4; Chapter 20 |
| S4 Evidence | Is there a ledger line at or above the grade the decision needs? If not, it is open until a test produces one. | Chapter 2, grades and claim card |
| S5 Portability | Does the portability test pass its thresholds? If not, it is open until run; if it fails, the option goes unless the dependence is priced. | Chapter 12 |
| S6 Envelope (per option, after step 4) | Which rack class and cooling does the option need, and who provides them? | Chapters 16 and 17 |

Chapters 4 to 8 and 14 support fit by workload class and tier but not a ranking of classes: Chapter 4 leaves T1 open from the GPU evidence alone, Chapter 6 supports it for SRAM-centric designs by argument because no source states the batch of any SRAM result, and Chapter 14 found no comparison of architectures under two tiers. A score applied first would turn those gaps into numbers. Table 24.1 collects the fit and the limit that each chapter reports.

| Architecture class | Where the evidence puts its fit | Where it fails a screen or is unproven | State of the evidence |
|---|---|---|---|
| GPU with HBM, merchant | W1 and W2; W3 where the batch is large enough (Chapters 4, 14) | Small-batch decode at a tight tier (S2); long context, where one 141 GB accelerator holds one sequence of a 70B model at 8-bit weights at 128,000 tokens, which passes S1 and shows in the ledger as 100 single accelerators against 4 at 8,192 tokens (worked example, E5) | Phase asymmetry E2 ([12, Pope et al., 2022](29_references.md#source-12)); audited per-accelerator series on one model, E1 (Chapter 15); no study holds software constant (Chapter 4) |
| TPU and other custom ASIC | A buyer choosing by workload among three platforms (Anthropic's statement, E4: one buyer, itself a customer of the suppliers; no independent measurement of fit) ([229, Anthropic, 2026](29_references.md#source-229)), and custom parts for stable workloads at one hyperscaler (Chapter 5, T1) | S4: no audited inference result identified at the models of Chapter 15 (the results database was not searched); no independent per-phase measurement; for a European buyer a rented service (Chapter 5), which makes S5 a question about the provider's runtime | E3 and E4, with independent InferenceX throughput (E1) that falls short of an audited result; Chapter 5 states that the ledger of Chapter 15 cannot be filled for these parts from the public record |
| SRAM-centric, dataflow, wafer-scale | W3 at small batch and a tight tier: "the fast tier of decode for latency-sensitive work" (Chapter 6) | S1: capacity; prefill is not the target of the class (Chapter 14); for bulk work "the case is not made" (Chapter 6) | Thin: mostly E3 and E4, one independent provider snapshot ([337, Artificial Analysis, 2026](29_references.md#source-337)); one small workshop result in which an A100 passed a GroqRack in decode above batch 4 ([758, Usami et al., 2026](29_references.md#source-758)) |
| FPGA | Batch 1 and nanosecond to microsecond niches (Chapter 6) | Per-card bandwidth; toolchain (S5) | Vendor and research results (Chapter 6) |
| CPU server | W3 for small models at low concurrency: approaching 30 tokens per second per user at up to eight users for an 8B model on two Xeon 6 parts, vendor-run, E4 (Chapter 14) ([773, Page, 2026](29_references.md#source-773)); W4 not measured (Chapter 7) | S2 and S1 for larger models; time to first token on a smaller part was about 4.8 s at 128 users | The audited CPU result is a batched one (Chapter 7) |
| NPU and edge SoC | W5, and small models where the weights fit memory (Chapter 7) | S1 for large models; TOPS peaks are on different bases and cannot be compared (Chapter 7) | E3 and E4; no audited energy figure in the MLPerf Inference v6.1 edge rows (Chapter 7) |
| Beyond digital silicon | None shown for a transformer decoder; a watch list only (Chapter 8) | S3 and S4 for every approach | Peer-reviewed but developer-authored for one analogue chip on a small network ([421, Ambrogio et al., 2023](29_references.md#source-421)); vendor claims otherwise, labelled (Chapter 8) |

*Table 24.1: What the evidence puts where, by architecture class, as of 4 December 2026. The cells point to the chapters that hold the figures and grades; a cell is not a ranking. Illustrative: the book's reading of the chapters named in the cells.*

### Worked example: capacity and tier screens on one workload

The inputs are assumptions of this example (E5). The arithmetic reuses Table 14.2 of Chapter 14, a memory-time bound for one H200 (141 GB, 4.8 TB/s) and a 70B model at 8-bit weights that omits attention compute, communication and kernel overheads. The workload is a live assistant with a peak of 100 concurrent sessions and a target of at least 25 tokens per second per user. S1 allows an accelerator or a node as the unit of deployment, so both are taken; at the long context all 100 sessions are assumed to be at that context at once, with no prefix sharing and no offload of the key-value cache.

1. At 8,192 tokens of context Table 14.2 gives a capacity limit of 26 sequences per accelerator and 34.3 tokens per second per user at that batch. S1 passes, and S2 passes because 34.3 is above 25.
2. The accelerators needed for 100 concurrent sessions are at least 100 / 26, rounded up, which is 4.
3. At 128,000 tokens on one accelerator the table gives one sequence, 42.9 tokens per second per user and 43 aggregate. The per-user target is met and the count is 100 accelerators, 25 times the 4 of step 2, a bound for the single-accelerator unit only.
4. On an eight-accelerator node with the weights shared and the cache pooled, capacity is 8 x 141 GB less 70 GB of weights, 1,058 GB, and a 128,000-token sequence takes 41.9 GB (Table 14.2), so about 25 sequences per node: 4 nodes, 32 accelerators. The per-user rate on a node is not computed, since communication is omitted.

S1 and S2 pass in every case. The screens do not register the change; the ledger does, and the count depends on the unit chosen. The binding constraint also differs. At 8,192 tokens the bound is set by the bandwidth of **L2 Memory**, since each step reads the weights once for the batch. At 128,000 tokens on one accelerator it is set by the capacity of L2, which limits the batch to one sequence. Chapter 14 reads long context as favouring pooled memory and fast transfer (**L3 Interconnect**) over peak arithmetic; item 4 is the capacity side of that reading, and its rate side is not derived here. The numbers are a bound for screening, and the test of step 5 measures the real ones.

## Step 4: choose the sourcing form, then site and power

### The sourcing form fixes what the buyer still decides

Chapter 21 builds the cost per million tokens from capital recovery, power, facility and staff, and compares forms of sourcing at stated assumptions. The result that matters here is structural, and it differs by pair of forms. Owning equals pay-per-use rent at an occupancy of no more than about 25 per cent of paid hours with load (10 to 30 per cent across lists, moving with the assumed server price and the cost of capital; 17 to 20 per cent in u at headroom 0.7 to 0.8, on the basis most favourable to rent). Committed rent costs 2.8 to 3.6 times the modelled own cost and does not depend on u, because both are paid for every hour; the model cannot split that gap into an omitted cost and a scarcity premium (Chapter 21, E5; Table 21.5 holds the lists). On the two hyperscaler H100 lists, on-demand is up to 2.66 times the three-year all-upfront price (E3, derived in Chapter 21; list queries not re-run) ([1155, AWS, 2026](29_references.md#source-1155)) ([1156, Microsoft, 2026](29_references.md#source-1156)). Chapters 15 and 21 use different inputs, so this chapter reuses and recomputes neither's euro figure: Chapter 15 takes the ECB rate of 1.0801 USD per EUR, a six-year life from the Alphabet filing and a capital step of EUR 10,000 per accelerator that it calls a unit step and not a price; Chapter 21 takes an illustrative 1.15 USD per EUR (not a market rate), five years and a USD 400,000 B200 server, about EUR 43,500 per accelerator. The two euro results are not comparable.

Table 24.2 sets what each form leaves with the buyer (the book's reading).

| Form | The buyer still decides | Becomes a contract term | Time and cost in the record |
|---|---|---|---|
| Hosted model API | Model, tier, contract | Latency, region, exit, price per million tokens | None found in the ledgers; the ledger and the contract are the test (Chapter 12, conceded for Modes 1 to 3) |
| Rented instances, on demand | Accelerator type, serving engine, region, test | Price per hour, region and availability, with no commitment | Dearest per hour; see the ratios above (Chapter 21) |
| Committed or reserved capacity | Term, accelerator generation, exit rehearsal | Take-or-pay over about five years at one neocloud ([1142, CoreWeave, 2026](29_references.md#source-1142)); a successor generation will arrive before the end (*expected*, Chapter 21) | Committed rent costs 2.8 to 3.6 times modelled own cost (Chapter 21) |
| Colocation with own hardware | Hardware, rack class, upgrade path, who reports energy | Rack class and cooling at delivery, provider's reporting of the data under Article 12 of Directive (EU) 2023/1791 (data centres of at least 500 kW installed IT) | Chapter 16 (rack classes), Chapter 22 (reporting) |
| Own facility | Everything above, plus site, grid, permits, heat sink | Grid agreement, permits, heat contract | Transmission path typically 4.5 to 7.5 years, operator-stated, where a new station is needed; shell with permit 1.5 to 3.4 years (Chapter 17, E4 and E5) |

*Table 24.2: Sourcing form and what stays with the buyer. Time and cost figures are those of Chapters 16, 17 and 21 with their grades; the intervals of Chapter 17 start at different events and are not one project.*

For a buyer that rents, the later steps reduce to contract requirements: region, delivery, substitution rights, exit and what happens when an allocation changes (Chapter 20). For a buyer that colocates or owns, site and power become the long clock. The book's proposal is to choose between owning and pay-per-use rent on the occupancy and headroom the target states, and between owning and committed rent on time to capacity, scarcity and exit terms, which u does not settle. Five inputs of a real decision are not priced in the record: time to capacity, staff and skills, financing and residual value (Chapters 21 and 23), the power contract and its price risk (Chapter 18), and the water, heat and retirement terms (Chapters 19 and 23). The record lists them as open items.

### Two orders: decide in this order, bind in the other

*Decision order* is the order in which the buyer must know things. The power request needs a staged load in MW and a sourcing form, so steps 1 to 4 come first. The shell and plant need an envelope of rack classes, which Chapter 16 sets as air to about 41 kW, liquid-to-air, direct liquid to about 250 kW, and a reserved route to 1 MW; its rack-power figures and grades govern (E3 vendor specifications, for example 135 kW designed for GB300 NVL72 and 156, 187 or 227 kW by profile for Vera Rubin NVL72, for which NVIDIA stated on 17 November 2026 that it has shipped; no delivery count is public, and Chapter 16 says "in production"). The chip is needed last, because it only has to fit the envelope.

*Calendar order* is the order in which things are bound. Chapter 17 gives it as an inference: the site and the power request first, staged in MW; the permits in parallel; the shell and plant designed for steps in rack power; and last the system generation, "bound at the latest date that does not move energisation". Chapter 18 states power as the first design input and the chip as the last. The orders meet at step 3: the buyer chooses a class and an envelope early, and a chip late.

*Author's judgement (T3):* buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades (25 to 30 years in Meta's accounts, an accounting life) ([3450, Meta Platforms, 2026](29_references.md#source-3450)), while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip. Chapter 17 finds T3 open overall, supported at the connection and weakened for the building, so the order is the book's proposal.

The evidence has limits that the method carries into the record. No source documents a buyer who bound the chip late or an operator who accepted a staged request without a chip specification (Chapter 17), so late binding is *speculation* wherever this chapter states it. The request to a grid operator needs more than a staged load in MW: ramp rate and the swings of synchronous training (Chapters 16 and 18) depend on the workload and in part on the chip. Rack distribution is *expected* to move towards 800 VDC, on NVIDIA's roadmap from 2027 with the topology unsettled, so a rack interface is not assumed stable across generations (Chapter 16) ([844, Blake et al., 2025](29_references.md#source-844)). Where the chip is the scarce item, the chip date drives the schedule (Chapter 20). The transmission path applies only to a site of at least 100 MW that needs a new station (Chapter 17).

On 3 December 2026 Svenska kraftnät announced that until 30 June 2027 (*observable*, as announced) it gives no new preliminary notices, connection notices or material changes to offered agreements for withdrawals of 50 MW or more; signed agreements, reserved capacity and queue places are unaffected (E4) ([910, Svenska kraftnät, 2026](29_references.md#source-910)). A buyer who cannot wait has three routes that Chapter 17 finds supported: locate where capacity exists, rent from a provider that has queued (the renter's time is unmeasured), or accept a conditional connection if the load can be curtailed. Heat enters here and no earlier: Chapter 19 finds reuse to work only where a sink, a contract and a plant fit (T4), so it belongs in the record of an owner or a tenant and is not a criterion of the architecture class.

## Step 5: test portability and set the exit conditions

The portability test of Chapter 12 measures, on the buyer's own workload, how far a candidate platform is from the incumbent in the terms of the ledger, what it cost to get there and how long it takes to leave. The record keeps its defaults, which Chapter 12 states are defaults and not findings: a candidate is viable at 0.70 and equivalent at 0.90 of the incumbent's tokens per second per accelerator at the latency target, the cost ratio may not exceed 1.25, a rehearsal of exit on a third platform may take at most 48 hours to a first output within the quality tolerance, and the test is repeated every six months. Chapter 12 gives about one engineer-month for the rented variant as the book's assumption and finds no source for the cost of the test. The test has a rented variant, which measures what the contract exposes, and an owned variant that adds joules at the wall and the rack term.

Exit conditions are the measurable part of the record. Each is a statement that can be checked on a date:

- the result of the portability test and the hours of the exit rehearsal against their thresholds, with the grade (E1 where the buyer's own staff ran it, E4 where the vendor did);
- the licence list that counsel reads, including the CUDA Toolkit term on translating its output to a non-NVIDIA platform, whose legal effect Chapter 12 does not assess;
- the switching terms of the contract, including Article 25 of Regulation (EU) 2023/2854, which requires a maximum notice period of two months, a transitional period of at most 30 calendar days and, where that is technically unfeasible, an alternative period of at most seven months ([676, European Union, 2023](29_references.md#source-676)) (Chapter 12). The article concerns contracts for data processing services; whether it reaches bare-metal rental or colocation, and how it sits with a fixed-term commitment, is not examined in this book (Chapter 12). For a financial entity, Article 28(8) of DORA requires exit strategies for ICT services supporting critical or important functions, and exit plans that are "sufficiently tested and reviewed periodically" ([687, European Union, 2022](29_references.md#source-687));
- for hardware that the buyer keeps, the manufacturer's stated end of support, its software bill of materials and its vulnerability policy, which Chapters 22 and 23 read from Article 13 (the support period of paragraph 8 and its end date, which paragraph 19 requires to be stated at purchase) and Annex I of Regulation (EU) 2024/2847; the Regulation applies from 11 December 2027 (*observable*, a date in the instrument), and under Article 69(2) a product placed on the market before that date is subject to it only after a substantial modification (the reporting duty of Article 14 applies to all from 11 September 2026), so hardware bought today mostly falls outside the rest (*expected*) and the buyer asks for them by contract;
- for hardware that the buyer keeps, the retirement route: the export check and the data-sanitisation record of Chapter 23.

The price of optionality is the weak point of the evidence. Chapter 21 prices term (on-demand rent was 1.07 to 2.66 times committed rent in the lists) and region (7 to 30 per cent on hyperscaler lists), and not a second source, portable software or a second site; Chapters 12 and 20 found no measured cost of porting and no price for a second source. The method therefore enters optionality as named assumptions graded E5, and the price component of T5 stays unmeasured. For a contracting authority, Article 67(5) of Directive 2014/24/EU requires the relative weighting of the award criteria to be stated in the procurement documents (unless price alone decides) and Article 68(2) the data and method of life-cycle costing, which fits fixing weights before scoring, and Article 42(4) bars a reference to a specific make unless the subject-matter justifies it and allows one exceptionally, where a sufficiently precise description is not possible, with the words "or equivalent", which is why the record names an envelope class and a ledger target and not a chip ([675, European Union, 2014](29_references.md#source-675)) (Chapters 12 and 21).

## Step 6: set the review point

Every choice in the record is a dated hypothesis. The review point is set from three clocks that the earlier chapters report.

- **Generations.** Chapter 17 reports an annual rhythm that NVIDIA states (*expected*) and about two years if only new architectures count (shipment statements: Chapter 16; for Vera Rubin NVIDIA stated on 17 November 2026 that it has shipped; no delivery count is public). Chapter 17 found no source for replacement in quarters, which the earlier wording of T3 assumed. The review date is at most one generation after the date of the record.
- **Books.** Accounting lives of servers and network equipment in the latest 10-K filings run from two to six years (Chapter 21, Table 21.6), and the 2025 changes ran in both directions: Meta extended most of its servers and network assets to 5.5 years from 1 January 2025 ([3450, Meta Platforms, 2026](29_references.md#source-3450)) and Amazon shortened a subset from six to five years from the same date ([3451, Amazon, 2026](29_references.md#source-3451)). The filings state policy and not economic life (Chapters 21 and 23). The review date is never later than the accounting life, which the record states.
- **Law and supply.** The dates of Chapter 20, Table 20.3 and its practical guide (*observable*, dates in published instruments: the end of the US stay and of a Chinese suspension on 10 January 2027, a second Chinese suspension on 27 January 2027 and the licence date of 17 February 2027 of the US rule), the end of reduced switching charges under Article 29 of the Data Act on 12 January 2027 and the calendar of Chapter 22 are design inputs because they change at short notice.

The triggers are events that reopen the record before the date. The defaults below are assumptions of the book, to be adapted to the organisation's risk appetite and the contract:

1. a new generation of the chosen class has an Available audited result on a model of the workload's kind;
2. billable utilisation, or tokens per second per accelerator, deviates from target by more than 20 per cent for a quarter;
3. a list price or the ratio of on-demand to committed rent moves by more than 20 per cent;
4. the model or the serving engine changes the context, precision or tier in the profile;
5. a dated rule, delivery or support date in the register of Chapter 20 or Chapter 22 changes;
6. the portability test is older than its retest interval (Chapter 12 says that a result older than the interval "describes the stack of an earlier period").

A review reopens step 2 and the screens of step 3 with the new evidence; it does not reopen a site decision unless trigger 5 or a change in the power plan requires it.

## The record: an AI Decision Record for hardware

The series' AI Decision Record (*AI Platform and Security*, Chapter 5) ([3, Nordqvist, 2026](29_references.md#source-3)), building on the architecture decision record of *Architecture as Code*, Chapter 4 ([1, Nordqvist, 2025](29_references.md#source-1)), is the form in which the choice is kept in version control. The hardware record below is generic and illustrative: its identifier is a placeholder, and no organisation of the book appears in it. Chapter 25 sets the worked cases and uses the identifier ranges that the profiles reserve: AIDR-1700 to 1749 for Nordvik Region and AIDR-1750 to 1799 for Hansa Mutual. Every number in the record is an assumption or a pointer to a record that holds its source. The example is a live assistant at Mode 1 whose planned billable utilisation is 0.225 (occupancy 0.30, headroom 0.75). At that occupancy, just above the break-even of about 25 per cent in Chapter 21 (10 to 30 per cent across lists), owning is cheaper on most lists, so O3 leads on ledger cost and O1 on delivery and portability. The ordinal scores below are placeholders, not derived from a euro-per-million-tokens ratio, and the weight of 0.30 makes cost one criterion of five: the ledger sets the targets and the screens, and the score does not decide on cost alone. No option fails S1 to S3 in this example; Table 24.1 shows where screens remove options, such as an SRAM-centric class for weights beyond its on-chip capacity (S1) or a CPU server at a tight tier (S2). The selection is provisional until the test of step 5 closes S4 and S5.

```yaml
# Illustrative AI Decision Record for a hardware choice. Values are assumptions.
record: AIDR-NNNN                 # from the organisation's range: 1700-1749 Nordvik, 1750-1799 Hansa
status: proposed                  # proposed | accepted | superseded | withdrawn
as_of: 2026-12-04
title: Serving platform for a live assistant
depth: 3                          # 1 reversible in a quarter, 2 a term or a purchase, 3 a site, grid request or multi-year commitment; set by O2
deciders: [platform architect, workload owner, procurement lead, finance, counsel, independent reviewer]
inputs: {demand_profile: HWD-XX-NNSS, ledger_target: TKL-XX-NNSS, usage_modes: [Mode 1]}
options:
  - {id: O1, class: merchant GPU, sourcing: rented pay-per-use}
  - {id: O2, class: custom ASIC service, sourcing: rented committed}
  - {id: O3, class: merchant GPU, sourcing: colocation}
screens:                          # S1 to S3 pass | fail; S4, S5 open until step 5; S6 a condition
  O1: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O2: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O3: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "liquid-to-air class"}
scoring:
  weights: {ledger_cost: 0.30, latency_fit: 0.25, portability: 0.20, delivery: 0.15, obligations: 0.10}
  weights_fixed_before_scoring: true
  residual_basis: {latency_fit: above S2 threshold, portability: above S5 thresholds, delivery: above S3, obligations: above S6 conditions}
  rank_first_share: {O1: 0.82, O3: 0.18, O2: 0.00}   # uniform prior; 0.69, 0.31, 0.00 near base; A=O1, B=O2, C=O3
decision: {option: O1, status: provisional, rationale: "first on base weights; S4 and S5 open; rank not robust against O3"}
dissent: [{by: finance, view: "O3 is cheaper above the break-even; O1 holds on delivery and portability; trigger 2"}]
assumptions:
  - {id: A1, text: "billable utilisation 0.225, occupancy 0.30, headroom 0.75", grade: E5, owner: workload owner}
  - {id: A2, text: "accounting life 5 years", grade: E5, owner: finance}
  - {id: A3, text: "price of optionality entered as an assumption", grade: E5, owner: finance}
open_items: [time_to_capacity, staff_and_skills, financing_and_residual_value, power_contract, water_heat_retirement]
cost: {euro_per_million_tokens: to_be_measured, basis: contract_price_over_measured_tokens, currency_date: 2026-12-04}
site_power: {route: provider region, envelope_class: "not applicable to O1, liquid-to-air for O3", chip_binding_date: provider}
exit:
  portability_test: {ref: PTS-NN, viable_min: 0.70, equivalent_min: 0.90, cost_ratio_max: 1.25}
  rehearsal_max_hours: 48
  contract: [switching_notice_days, data_return, substitution_right, allocation_change_notice]
obligations_register: ref
review: {date: 2027-06-04, triggers: [new_generation_audited, u_drift_20pct, price_move_20pct, model_change, dated_rule, test_expired]}
```

### Practical guide: running the method for a hardware decision

*Roles.* Platform architect (steps 1 to 3 and the record), workload owner (demand and tier), procurement lead and counsel (terms of steps 4 and 5), finance (life and cost of capital), and an independent measurer who is not an employee of either vendor (Chapter 12: the buyer's own staff with the method stated give E1, a vendor's staff E4).

1. Write the demand profile per workload and mode, with owner, latency tier and the planned occupancy and headroom.
2. Write one ledger target per workload. Fill the conditions; leave measured values as `to_be_measured`.
3. Set the depth of the record (1 reversible within a quarter, 2 a term or a purchase, 3 a site, a grid request or a multi-year take-or-pay; the book's default). Depth 1 can compress steps 4 and 6 into one paragraph; depth 3 adds an independent reviewer.
4. Fix the criteria and weights of any scoring model before the options are scored, and record them.
5. Apply S1 and S2 to every option class, including a hosted API as the option that needs no hardware, and remove failures with the evidence row. Mark S4 and S5 open where only a test can close them.
6. Choose the sourcing form on the ledger, the occupancy and the exit terms; apply S3 to each option under that form. Record S6 as a condition: the provider's region and rack class, or for an owner or tenant the site and power record (Chapters 16 to 19) with an envelope class, not a chip.
7. Run the portability test for the surviving options (Chapter 12), close S4 and S5, enter the exit conditions, and enter the price of optionality as assumptions. An option that now fails returns the buyer to step 3.
8. Score the survivors if the decision needs it, run the weight robustness check, and record dissent. A dissent field is never empty: it holds a view or the words "none, because" and a reason.
9. Write the record, attach the obligations register of Chapter 22 and the dependency register of Chapter 20, list the open items, and set the review date and triggers.

*Definition of done* (a signed commitment before step 5 is the exception set out in the counter-position). The record parses; every screen has a value with its evidence row and grade; no screen is open at acceptance; every number is a measured value, a pointer or a marked assumption; the exit conditions have thresholds and dates; the review date and triggers are in a calendar with an owner.

## A scoring model and its weaknesses

A weighted sum serves when the survivors of the screens still differ on several criteria. The script below holds ordinal scores and assumed weights, and measures how often each option comes first when the weights vary under two priors. The inputs are illustrative and not evidence about any product.

```python
import random
CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]      # assumption: base weights, sum 1.0
OPTIONS = {                                   # assumption: ordinal 1 (poor) to 5 (good); placeholders, not derived from a ledger
    "A rent merchant GPU": [3, 4, 4, 5, 4],
    "B rent custom ASIC":  [2, 3, 2, 4, 4],
    "C colocate own GPUs": [5, 4, 3, 2, 3],
}
def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))
def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))
def shifted(w, i, new):                       # set weight i, rescale the rest to sum 1
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]
def uniform_prior(rng):                       # prior 1: uniform over all weightings
    g = [rng.gammavariate(1.0, 1.0) for _ in WEIGHTS]
    return [x / sum(g) for x in g]
def near_base_prior(rng):                     # prior 2: each base weight times 0.5 to 2, rescaled
    g = [x * rng.uniform(0.5, 2.0) for x in WEIGHTS]
    return [x / sum(g) for x in g]
print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
for i, x in ((0, 0.34), (0, 0.35), (3, 0.15), (3, 0.10)):   # one weight moved, rest rescaled
    print(CRITERIA[i], x, "->", ranking(shifted(WEIGHTS, i, x))[0])
for name, prior in (("uniform", uniform_prior), ("near base", near_base_prior)):
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(prior(rng))[0]] += 1
    print(name, {k: round(v / n, 2) for k, v in wins.items()})
```

Run with Python 3, it prints the base totals A 3.85, C 3.70 and B 2.75, the last low because committed rent costs 2.8 to 3.6 times modelled own cost (Chapter 21). The ranking reverses under small moves of single weights, in both directions: raising ledger cost from 0.30 to 0.35, or lowering delivery from 0.15 to 0.10, puts C first, with the other weights rescaled in proportion. Over 10,000 weightings drawn uniformly over the simplex (seeded) A is first in 82 per cent and C in 18; with each base weight multiplied by a factor between 0.5 and 2 and the result rescaled, A is first in 69 per cent and C in 31. A reader may call 69 per cent robust. The record does not: the base lead of A over C is 0.15 points of 5.

The weaknesses are these, and the record states them in its own text.

1. **Scores are judgements, not measurements.** A score of 4 for latency fit hides a measured rate at a tier. The screens and the ledger carry the measurements; the score ranks what remains.
2. **Weights are choices and the result depends on them.** The record therefore reports the share of weightings in which each option is first, under a stated prior, and not the totals.
3. **A weighted sum lets a strength offset a failure.** A failed capacity screen cannot be bought back with a high price score, which is why elimination comes first.
4. **Criteria overlap with the screens and with each other.** Latency fit, portability, delivery and obligations are the subjects of S2, S5, S3 and S6, so a score for them ranks only the residual above the screen's threshold, and the record says which residual. Ledger cost, delivery and obligations also move together when a part is scarce (Chapter 20), so their weights double-count.
5. **Adding or removing an option can change the rank of two others** in methods that normalise scores (the book's reasoning, not a finding of a source), so the options are fixed before scoring and the weights before the options. Two decimals on ordinal inputs also suggest an accuracy that no input has.

On the book's reading the score is useful for one thing: it forces the weights to be written down before the options are known, so that the discussion is about the organisation's priorities and not about a preferred supplier.

## Documented ambiguities in the record

The table lists dated, sourced cases in which a figure could be misread or a plan rested on an unconfirmed premise. No case documents a buyer's error or loss, and the case for the screens is by construction and not from observed losses; the third column says who relied on each.

| Case | What the record shows | Who relied on it | Step that addresses it |
|---|---|---|---|
| A headline ratio on a different configuration: "30x real-time MoE inference" for GB200 against H100, Hot Chips 2024 | The footnote states 8 air-cooled HGX H100 against 18 liquid-cooled GB200 Superchips in an NVL36, 32,768 input and 1,024 output tokens, 5 s to first token and "Projected performance subject to change"; the slide does not name the H100 precision, and the book draws no conclusion on whether it is like for like (Chapter 2) ([42, Tirumala & Wong, 2024](29_references.md#source-42)) | None found; a vendor slide | S4: a claim with two or more required fields not stated is not used |
| Allocation read as use | 17.7 per cent of 30,000 GPUs served 1.35 per cent of requests in a model marketplace (2025, E4); medians of 97 and 99 per cent on a driver reading against about 40 per cent SM activity in two clusters (2024, E4; the pairing is Chapter 21's reading, E5, as the paper does not define the term) ([1172, Xiang et al., 2025](29_references.md#source-1172)) ([1171, Hu et al., 2024](29_references.md#source-1171)) | Hardware reserved against arriving work can be nearly idle while a counter reads high | The operators of those systems, as the studies report them (Chapter 21) | Step 2, the definition of u |
| Price read as cost | On a provider snapshot of 4 December 2026 the three fastest of 14 providers with a cost read were the three most expensive per task (price-based) ([337, Artificial Analysis, 2026](29_references.md#source-337)); at the decode ceiling at batch 1 list price tracked memory bandwidth across four TPU generations, and the purchase model moved one chip's price by 2.2 to 2.4 (Chapter 5, E3 and E5) ([214, Google Cloud, 2026](29_references.md#source-214)) ([234, AWS, 2026](29_references.md#source-234)) | A price is a supplier's choice and a ledger line is a cost to the operator (Chapters 5 and 6) | None found | Steps 2 and 4 |
| A time claim with no start and end point: xAI claimed 122 days "from start to finish" for bringing its 100,000-GPU cluster online (2024); the first Abilene building took about 16 months from land clearing, by satellite inference (2026) | The start points differ or are not stated (Chapter 17) ([963, Fortune, 2024](29_references.md#source-963)) ([961, Epoch AI, 2026](29_references.md#source-961)) | None found; an operator claim | Step 4, calendar order |
| Planning around an announced part: NVIDIA wrote in September 2025 that Rubin CPX was expected at the end of 2026 | It was absent from the March 2026 keynote slides and a trade report says it appears to have left the roadmap; NVIDIA has not confirmed, and no shipment was found (E5, Chapter 14) ([749, NVIDIA, 2025](29_references.md#source-749)) ([752, Tom's Hardware, 2026](29_references.md#source-752)) | None found | S3: announced is not available |

*Table 24.3: Documented ambiguities, with who relied on each and the step that addresses it, as of 4 December 2026.*

## The counter-positions: false precision, and envelope first

The strongest form of the first counter-position has four parts. First, the inputs are weak: most ledger values are E4 or E5, the cost models of Chapters 15 and 21 differ, and prices, products and rules changed within weeks of the as-of date. A procedure that seems to compute a result from such inputs misleads. Second, speed has value when supply is scarce. NVIDIA's chief financial officer describes allocation to everyone, "particularly when there is already a PO available and we feel those means in terms of capital will happen" (E4, a statement of criteria and not of outcomes) ([1107, NVIDIA Corporation, 2026](29_references.md#source-1107)), and Micron reports 26 multi-year take-or-pay agreements and the vast majority of its calendar-2027 high-bandwidth memory bit supply contracted (Chapter 20), although no mid-size or public buyer is documented as offered such terms. A buyer that commits at once may do better than one that documents. Third, a record can become ceremony: *AI Governance*, Chapter 10 holds that a near-zero override rate on a system with a known error rate is evidence that oversight has become ceremonial ([2, Nordqvist, 2026](29_references.md#source-2)). Fourth, the method has not been shown to improve outcomes.

Parts of this are conceded. The inputs are weak, and the method does not compute the answer; the screens use thresholds and grades travel with every number. On the second part the method yields where scarcity is documented: steps 1 and 2 are short (the book's assumption), and for a depth 2 or 3 commitment that cannot wait the full record may follow the signature within a stated period. This is an exception to the definition of done, authorised by the independent reviewer and finance. Before signature a dated record must exist with its open screens marked, the term bounded, a break clause named and the exit conditions and review date set; after signature a failed S5 is a recorded loss of optionality that triggers the contract's exit terms and not a return to step 3. On the third part no document can prevent ceremony. The record makes it visible through a dissent field that is never empty, a review date, a portability test run by an independent measurer and, as a control the book proposes, a second reader who recomputes one ledger line from its inputs, as Chapter 2 requires for the roofline bound of a claim card. On the fourth part the claim for the method is that it makes a choice traceable and reopenable, not that it makes it better. What would show the method wrong is dated outcomes of comparable buyers, with and without a record of this kind, showing no difference in cost per token at target latency, in delivery time or in the cost of changing course.

The second counter-position, of a data-centre operator, concerns propositions 4 and 5. An envelope class is itself a chip decision: a direct-liquid class to 250 kW built for racks that may not arrive strands capital, an air class cannot take them, and the electrical topology is unsettled (800 VDC from 2027, *expected*, Chapter 16). The evidence is thin on both sides: Chapter 16 states the classes and does not price carrying the envelope, and Chapter 17 documents no operator that accepted a staged request without a chip specification. The objection is conceded in part. The envelope is a hypothesis tied to the demand profile and entered among the open items with its price unknown; where demand is modest, the likely class is A with a reserved route (Chapter 16, for Nordvik Region), which costs space and routes and no equipment. The method is also proportionate: at depth 1, which fits most buyers of Modes 0 and 1, steps 4 and 6 compress into one paragraph and site and power do not arise.

## What this means

These are the author's conclusions, not findings of a source. Each item separates what the evidence shows, with its label, from the author's judgement.

1. The earlier chapters hold no observation that ranks the architecture classes at a stated latency, and several that eliminate an option on capacity, tier or availability. *Author's judgement:* the screens carry the weight of the decision and the score does not.
2. A peak ratio bracketed a measured ratio without predicting it in the one pair checked (Chapter 15), which illustrates and does not test. *Author's judgement:* the ledger line with its conditions is the entry to a decision.
3. In the book's model cost per token is proportional to 1/u, and the break-even of owning against pay-per-use rent lies at a low occupancy on E5 inputs (Chapter 21). *Author's judgement:* occupancy and headroom are what a buyer most needs to measure, and the record is thinnest there; owning against committed rent turns on time to capacity, scarcity and exit terms.
4. *Observable:* a grid or building path of years where a new station or a shell is needed (Chapter 17, E4 and E5). *Expected:* vendor generations at an annual rhythm that NVIDIA states, or about two years if only new architectures count (Chapter 17). *Author's judgement:* an owner or a tenant should request site and power first and name an envelope, not a chip; that the chip can then be bound late is *speculation*.
5. *Observable:* the software dependence is documented at toolkit level and for attestation (Chapters 12 and 23), and its price is not measured. *Author's judgement:* buy optionality as a test, a clause and a priced assumption.
6. *Observable:* accounting lives of two to six years, moved in both directions in 2025, and no measured economic life (Chapter 21, Table 21.6; Chapter 23). *Author's judgement:* review at most one generation after the record and never later than the accounting life.
7. The public record holds an E1 series for one model only. *Author's judgement:* most of the evidence that decides a case is the buyer's own.

### Across the usage modes

The table says which steps carry the decision at each mode and which depth of record usually fits.

| Mode | Workload classes at issue | Steps that carry the decision | Usual depth |
|---|---|---|---|
| Mode 0 Ambient AI | W2 and W3 short calls, W5 on devices | Supplier contract and exit (step 5); edge fit only where data class or network fixes the location (Chapter 7) | 1 |
| Mode 1 Conversational assistants | W3 at the Live tier | Step 2 (tier and cost per user); portability reduces to prompts and data, not hardware (Chapter 12) | 1 |
| Mode 2 Embedded workplace assistants | W2 long context and W4 | Step 1 (context) and S1 (capacity); retrieval is measured, not assumed (Chapter 7) | 1 or 2 |
| Mode 3 Agentic work tools | W3 with long context and reasoning | Step 2 (euro per task as a companion unit, Chapter 14); steps 4 and 5 for API terms | 2 |
| Mode 4 Built AI applications | W1 small, W2 to W4 | All six steps; the rented or owned variant of the test to exit rehearsal | 2 |
| Mode 5 Autonomous production agents | W2 and W3 at volume | Steps 4 to 6 as design inputs: reserved capacity, a tested second platform, review triggers | 2 or 3 |

*Table 24.4: Steps that carry the decision at each usage mode, and the usual depth of record (the book's assumption, E5). S5 applies only to options that run on hardware the buyer or its provider chooses. Illustrative: the book's reading.*

### Nordvik Region and Hansa Mutual

*Illustrative, and consistent with `docs/EXAMPLE_ORGANISATIONS.md`. Chapter 25 holds the worked cases; this chapter adds no number to either profile.*

**Nordvik Region** has no data centre of its own and rents most of its capacity, so for its interactive assistants the method begins at step 4 in the rented rows of Table 24.2, and site and power enter only if it evaluates its candidate site as one option among several. The heat network within reach of that site matters only in that case (Chapter 19), and its distance and temperature are set in Chapter 25 alone. The heaviest work uses a national or EuroHPC allocation, which is a sourcing form with its own record. As a contracting authority it can state its targets as functional requirements in ledger terms and put the cost method in its award criteria (step 5; the Swedish act is unverified in this book). The citizen-facing assistant, a Mode 1 Conversational assistant, has one ledger target, TKL-NR-2501, defined in Chapter 25 with HWD-NR-2501; the records that earlier chapters opened for the same workload (TKL-NR-0201, TKL-NR-1501 and TKL-NR-2101, as Chapter 25 lists them) are illustrative and superseded for the worked case by it.

**Hansa Mutual** runs a hybrid, so the method runs three times: for the cloud inside the Union (a rented, committed form, with exit evidence in the terms of DORA Article 28(8)), for the fixed German colocation estate (the owned variant of the test before purchase, and the rack class and upgrade path as contract terms) and for the research cluster, where the AI Act compute threshold and in-house kernels are the parameters that decide (Chapters 12, 22 and 23). Compute used by entities outside the Union is a separate arrangement under export-control review, which this method does not replace (Chapter 20).

## Summary

This chapter turned the evidence of the earlier chapters into a procedure for the choice of AI hardware, across **L1 Silicon** to **L5 Energy**. It adds no evidence to the theses it relies on and tests none.

Six steps, with a return from step 5 to step 3, end in an AI Decision Record. S1 and S2 eliminate by architecture class; S3 and S6 apply per option once the sourcing form is known; S4 and S5 close only at the test of step 5. For an owner or a tenant site and power are bound before the chip, *speculation* for which no case is documented, and not where the chip is scarce. The weighted score reverses under a move of one weight by 0.05, so the record reports how often each option is first under a stated prior.

The verdicts are those of the earlier chapters, in the five words of Chapter 1; Chapter 26 judges them. **T1** (fit beats rank) is supported in part: the mechanism at the level of the phase (Chapters 2 and 14), not the ranking of products. This chapter covers W2 to W5, and W1 lies outside what it says about T1 (Chapter 13). A falsifier would be one class matching the best of the others on cost and energy per token at stated latency, by independent measurement; none was found. **T2** (the token ledger is the unit) is supported with limits (Chapters 15 and 21); no peak ranking was compared with a cost ranking. **T3** (buildings are slower than the vendor cadence of chips) is open overall (Chapter 17): supported at the connection, weakened for the building and against the buyer's accounting life, and late binding rests on no documented case; a facility delivered faster than the vendor cadence would contradict it. **T5** (dependency is an architectural risk) is supported in part: exposure and term are documented (Chapters 20 and 21), the price of a second source and of software lock-in is not measured (Chapters 12 and 20). The method itself is untested, because no source compares buyers with and without it. Chapter 25 applies it to Nordvik Region and Hansa Mutual with numbers.

## Sources

1. **Nordqvist, G. (2025).** *Architecture as Code.* ([1, Nordqvist, 2025](29_references.md#source-1))
2. **Nordqvist, G. (2026).** *AI Governance.* ([2, Nordqvist, 2026](29_references.md#source-2))
3. **Nordqvist, G. (2026).** *AI Platform and Security.* ([3, Nordqvist, 2026](29_references.md#source-3))
4. **Tirumala, A. & Wong, R. (2024).** *NVIDIA Blackwell Platform: Advancing Generative AI and Accelerated Computing* ([42, Tirumala & Wong, 2024](29_references.md#source-42))
5. **Artificial Analysis (2026).** *gpt-oss-120B (high): API provider performance benchmarking and price analysis.* ([337, Artificial Analysis, 2026](29_references.md#source-337))
6. **Ambrogio, S., Narayanan, P., Okazaki, A. et al. (2023).** *An analog-AI chip for energy-efficient speech recognition and transcription.* ([421, Ambrogio et al., 2023](29_references.md#source-421))
7. **European Union (2023).** *Regulation (EU) 2023/2854 of the European Parliament and of the Council of 13 December 2023 on harmonised rules on fair access to and use of data (Data Act).* ([676, European Union, 2023](29_references.md#source-676))
8. **European Union (2022).** *Regulation (EU) 2022/2554 of the European Parliament and of the Council of 14 December 2022 on digital operational resilience for the financial sector (DORA).* ([687, European Union, 2022](29_references.md#source-687))
9. **Pope, R., Douglas, S., Chowdhery, A., Devlin, J., Bradbury, J., Levskaya, A., Heek, J., Xiao, K., Agrawal, S. and Dean, J. (2022).** *Efficiently Scaling Transformer Inference.* ([12, Pope et al., 2022](29_references.md#source-12))
10. **NVIDIA (2025).** *NVIDIA Unveils Rubin CPX: A New Class of GPU Designed for Massive-Context Inference.* ([749, NVIDIA, 2025](29_references.md#source-749))
11. **Tom's Hardware (2026).** *How Nvidia's $20 billion Groq 3 LPU deal reshapes the Nvidia Vera Rubin Platform: Samsung 4nm process serves as bedrock for SRAM-based AI accelerator chip* ([752, Tom's Hardware, 2026](29_references.md#source-752))
12. **Usami, S., Vishwanath, V. and Bethel, E. W. (2026).** *Prefill/Decode-Aware Evaluation of LLM Inference on Emerging AI Accelerators.* ([758, Usami et al., 2026](29_references.md#source-758))
13. **Page, E. (2026).** *Power-Efficient LLM Inference with Intel Xeon 6 Processors* ([773, Page, 2026](29_references.md#source-773))
14. **MLCommons (2026).** *MLPerf Inference v6.1 results repository (inference_results_v6.1), including summary.csv, summary.json and summary.xlsx.* ([353, MLCommons, 2026](29_references.md#source-353))
15. **MLCommons (2025).** *MLPerf Inference v5.0 results repository (inference_results_v5.0), including summary_results.json.* ([776, MLCommons, 2025](29_references.md#source-776))
16. **Blake, M., Hsu, M., Goldwasser, I., Petty, H. and Huntington, J. (2025).** *NVIDIA 800 VDC Architecture Will Power the Next Generation of AI Factories.* ([844, Blake et al., 2025](29_references.md#source-844))
17. **Svenska kraftnät (2026).** *Besked om nya stora elanslutningar pausas för att värna elförsörjningen* ([910, Svenska kraftnät, 2026](29_references.md#source-910))
18. **Epoch AI (2026).** *OpenAI Stargate Abilene (Frontier Data Centers directory, updated 1 November 2026).* ([961, Epoch AI, 2026](29_references.md#source-961))
19. **Fortune (2024).** *Elon Musk's xAI brings Colossus 100k H100 cluster online (3 September 2024).* ([963, Fortune, 2024](29_references.md#source-963))
20. **NVIDIA Corporation (2026).** *Q3 2027 Earnings Call, final transcript, 17 November 2026.* ([1107, NVIDIA Corporation, 2026](29_references.md#source-1107))
21. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* ([1142, CoreWeave, 2026](29_references.md#source-1142))
22. **Amazon Web Services (2026).** *AWS Price List Bulk API, Amazon EC2 offer file, regions us-east-1 and eu-north-1 (publicationDate 2026-12-03T19:01:39Z).* ([1155, AWS, 2026](29_references.md#source-1155))
23. **Microsoft (2026).** *Azure Retail Prices REST API (prices.azure.com), queries on armSkuName Standard_ND96isr_H100_v5, Standard_ND96isr_H200_v5, Standard_ND96is_MI300X_v5 and Standard_ND128isr_NDR_GB200_v6, currency USD.* ([1156, Microsoft, 2026](29_references.md#source-1156))
24. **Hu, Q. et al. (Shanghai AI Laboratory) (2024).** *Characterization of Large Language Model Development in the Datacenter.* ([1171, Hu et al., 2024](29_references.md#source-1171))
25. **Xiang, Y. et al. (2025).** *Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market.* ([1172, Xiang et al., 2025](29_references.md#source-1172))
26. **European Parliament and Council of the European Union (2014).** *Directive 2014/24/EU of 26 February 2014 on public procurement and repealing Directive 2004/18/EC* ([675, European Union, 2014](29_references.md#source-675))
27. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* ([3450, Meta Platforms, 2026](29_references.md#source-3450))
28. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* ([3451, Amazon, 2026](29_references.md#source-3451))
