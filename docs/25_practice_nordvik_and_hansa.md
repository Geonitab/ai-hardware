# Practice: Nordvik Region and Hansa Mutual choose and build compute {#practice}

This chapter runs the decision method of Chapter 24 twice, on the two fictional organisations of the series, with the figures of Chapters 15 to 22. It uses the layers **L1 Silicon** to **L5 Energy**, the workload classes **W1 Train** to **W4 Retrieve and embed** (**W5 Perceive at the edge** stays with a supplier's device), the **token ledger**, the evidence grades **E1** to **E5** and the **binding constraint**: at the assumed demand no layer binds either organisation, and billable utilisation (Chapter 21: billable output tokens over the benchmark rate times paid seconds) determines the sourcing decision. The case bears on T2 (the token ledger is the unit), T4 (heat is an asset only where there is a sink) and the priced part of T5 (dependency is an architectural risk). It does not test T3: buildings are slower than the vendor cadence of chips, because grid connection and construction take years and buildings last decades, while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for five to six years (accounting life). A worked case on assumed inputs cannot support a thesis; Chapter 26 judges the theses. Everything is illustrative and fictional, as of 4 December 2026.

*Research question: Does the six-step method of Chapter 24, run on two organisations whose profiles differ, give each a decision that a board can sign, and which input would reverse each decision?*

*Answer in brief: The two decisions can be recorded and reversed, and they differ for a measurable reason, billable utilisation: Nordvik's assumed demand fills 0.84% of one eight-accelerator server and Hansa's 45%. Nordvik buys hosted tokens and holds its site as an option, because a 1.2 MW hall would serve 3,000 to 5,900 times its demand. Hansa keeps one owned server with a cloud second route, EUR 0.039 to 0.041 a claim against EUR 0.0585 for pay-per-use rent, but only above about 126,000 to 133,000 output tokens a claim, against 200,000 assumed and 7,500 for Chapter 2's cloud agent; it is the more fragile decision and also reverses at about 1.8 times the assumed server price. The case demonstrates a procedure: T2 is consistent with it, T3 is not tested, T4 and T5 are open.*

![Flow diagram of the six steps of the decision method: steps 1 to 3, then step 4 with billable utilisation entering it and splitting into two outcomes, hosted tokens and a dormant site option for Nordvik Region, one owned server with a cloud route for Hansa Mutual, which rejoin at step 5 and step 6.](images/diagram_25_practice.png)

*Figure 25.1: The six steps of Chapter 24 and where billable utilisation separates the two cases. Illustrative: the book's own arrangement of sources cited in the text.*

## What the chapter does not claim

The profiles give no demand volume, so every volume is an assumption, and the chapter says so each time. It advises no real organisation. It does not price **W1 Train** on Hansa's research cluster, which the model of Chapter 21 does not cover, and it does not use the scoring model of Chapter 24: both decisions turn on a threshold in a ledger number. Legal statements are organisational implications, not advice, and German statutes are read only as Chapters 19 and 22 read them.

## How the case is built

Every euro figure below is produced by the model of Chapter 21 from named inputs: 1.15 USD per EUR, a five-year life, 8% cost of capital, a 10% operations uplift and a power usage effectiveness (PUE) of 1.3 for server energy, so the two chapters agree to the euro. Table 25.1 lists the inputs and what this chapter adds; the arithmetic is in the script of the practical guide and in Appendix A.

Chapter 21's rate of 1.15 is illustrative and not a European Central Bank (ECB) rate; at the ECB rate of 1.0801 (4 December 2026) every euro figure rises by about 6% (Nordvik's hosted all-in cost to EUR 63,327 a year, owning one server to EUR 136,243). Chapters 15 and 21 differ in life and unit prices; this chapter recomputes neither. PUE 1.3 prices the energy of a server's load; PUE 1.5 is the design of Nordvik's hypothetical hall (Chapter 22), a different boundary used only for the hall's rated input.

**Table 25.1: Inputs of the case and their status (as of 4 December 2026)**

| Input | Value | Grade or status | Source | Limitation |
|---|---|---|---|---|
| Throughput anchors, 8x B200, MLPerf Inference v6.1 Server | gpt-oss-120b 90,204.7 tokens/s; DeepSeek-R1 56,121.3 tokens/s (CoreWeave) | E1 | ([353, MLCommons, 2026](29_references.md#source-353)) | Per system; 12.5 tokens/s per user is derived from the 80 ms limit; reasoning tokens count as output; rules read on the master branch, not the v6.1 tag |
| Server cost model, life, rate, PUE, uplift | Chapter 21, Table 21.2: USD 400,000 per server, 5 years, 8%, PUE 1.3 (server energy), uplift 10% | E5 and assumptions | ([1165, Patel et al., 2025](29_references.md#source-1165)) ([880, Michael & Cottier, 2026](29_references.md#source-880)) | Hyperscaler-volume estimate, not a quotation |
| Server power | 10.437 kW at load; 14.3 kW provisioned | E1 derived; E3 | ([786, MLCommons, 2025](29_references.md#source-786)) ([45, NVIDIA, n.d.](29_references.md#source-45)) | Load from a different submitter than the throughput; the run's own summary gives 10.435 kW, 0.02% lower |
| Electricity, band IF, 2025-S2 | Sweden EUR 0.0728 excluding taxes; Germany EUR 0.1283 excluding and EUR 0.1869 including taxes | E2 | ([1163, Eurostat, 2026](29_references.md#source-1163)) | Published for 8 to 17 MW consumers; the nearest indication for one server |
| Dollar rate | 1.15 USD per EUR in the model; 1.0801 (ECB, 4 December 2026) as sensitivity | Assumption; E2 | ([1284, ECB, 2026](29_references.md#source-1284)) | The model's rate is not an ECB rate; the ECB rate is dated 4 December 2026 |
| Rent | Nebius on-demand USD 8.50 (B200) and 4.50 (H100) per GPU-hour, excluding taxes | E3 | ([798, Nebius, 2026](29_references.md#source-798)) | A list, not a transaction price |
| Hosted tokens | gpt-oss-120b USD 0.60 per million output and USD 0.15 per million input tokens | E3 | ([1174, Together AI, 2026](29_references.md#source-1174)) | One provider; location not checked |
| Nordvik demand | 2.0 billion output tokens a month; 15 input tokens per output token | Assumption | Chapter 21; Chapter 2 | Not in the profile |
| Hansa demand | 4 million claims a year, 200,000 output tokens a claim, 8% of tokens through the cloud route | Assumption, E5 | Chapter 21; this chapter | Not in the profile; the tokens a claim is 27 times Chapter 2's cloud agent (Step 1) |
| Nordvik site | 1.2 MW IT, PUE 1.5 (hall design), 1.8 MW rated input, 3 MW grid reservation, electricity area SE3, network 120 GWh a year at 70 °C, 2 km away | Assumption of this case | Chapters 17, 19 and 22; this chapter | Facts of this case, not of the profile, which states no size; no 2027 start is claimed (see Step 4) |
| Heat model | Capture 80%, return 40 °C, supply 70 °C, COP 4.5, EUR 1.14 million per MW of heat, heat EUR 24 and 29 per MWh, cap 50% | Assumption and E5 | Chapter 19; ([1075, Danish Energy Agency, 2026](29_references.md#source-1075)) | The return temperature is unverified |
| Research cluster | 512 H100-class accelerators | Assumption | Chapters 13 and 22 | Not in the profile |

## Seven propositions

1. **Utilisation separates the two decisions.** Billable utilisation (u) is 0.84% of one server for Nordvik and 45% (gross) for Hansa, a ratio of 54. A volume that gave Nordvik more than 1.8% (all-in), or Hansa less than 28% to 30% gross, would reverse the respective decision.
2. **Demand sets the first threshold for a site, by orders of magnitude.** A 1.2 MW hall carries about 83 servers, 2,951 to 5,903 times Nordvik's demand (Step 4); a measured pooled demand of 2.4 trillion output tokens a month, the screening threshold of the 500 kW reporting rule, would refute it. The hall is not priced, so this is not a cost reversal.
3. **If the hall existed on the assumed network, its heat margin would not cover the pump's capital recovery, so heat would not justify a hall that demand does not carry.** The margin is about EUR 85,000 a year at flat full load against a recovery of EUR 143,000 to 210,000; a margin above that would refute it.
4. **At Hansa's assumed workload the second owned server adds more to the cost of a claim than owning one server saves against rent.** The second server adds EUR 0.034 to 0.036 a claim and the one-server hybrid saves EUR 0.020 to 0.018, a ratio of 1.7 to 2.0. Two servers costing less than rent, above 232,000 to 245,000 output tokens a claim, would refute it.
5. **Leaving a hosted route costs less than owning to avoid dependence.** Ten engineer-days (Chapter 12's default porting budget) cost less than the EUR 69,000 a year of owning one server unless a day costs more than EUR 6,900; a rehearsal over budget or over 48 hours, or a candidate below 0.70 of the incumbent's throughput, would refute it.
6. **The value of a contract over its term, not the technology, sets Nordvik's procurement route.** The same service falls under direct award at one year and under the Directive at four (Table 25.5); counsel finding that the estimated value is not the value over the term would refute it.
7. **Both decisions age through a few inputs.** Each reversing input in Table 25.6 appears among the review triggers of its record (Steps 6 and the YAML records); a reversing input that no trigger watches would refute it.

## Nordvik Region

Nordvik is a regional authority of about 6,000 employees and about 450,000 residents in Sweden, with no data centre, a regional shared-services platform, a public cloud contract and a candidate site near a district-heating network. The decision-makers by role are the regional director of administration (sponsor), the executive officer (approves), the architecture board, the head of the technical department (site), legal counsel, procurement, the data protection officer and the security officer.

### Step 1: demand

The profile names five kinds of work. The citizen-facing assistant is **W2 Prefill** and **W3 Decode** at interactive latency in **Mode 1 Conversational assistants**; the case-handling assistants are the same classes in **Mode 2 Embedded workplace assistants**; retrieval is **W4 Retrieve and embed**; hospital imaging is **W5 Perceive at the edge**; fine-tuning is small **W1 Train**, 1,000 H100-hours a year (Chapter 22's assumption). The simulation of the Analytics and Optimisation Unit sits outside the classes and the token ledger. For volume the case takes Chapter 21's 2.0 billion output tokens a month on a 120B-class open-weight model and, from Chapter 2's assistant, 15 input tokens for each output token, 30 billion a month.

### Step 2: token-ledger targets

TKL-NR-2501 below is the one ledger target of Nordvik's citizen-facing assistant, in usage mode **Mode 1 Conversational assistants**. The older records of the book (TKL-NR-0201, 1501 and 2101) are illustrative records, superseded for the worked case by TKL-NR-2501 in this chapter, and TKL-NR-0501 takes its values from it. The prefixes are the profile's: HWD (hardware demand profile), TKL (token ledger target), SRD (site readiness record), AIDR (AI decision record). TKL-NR-2501 moves the model to the 120B-class of Chapter 21 and keeps Chapter 2's time to first token of 2,000 ms and 12.5 tokens per second per user; the anchor's limits are 3,000 ms and 80 ms, so the two are not like for like. The ceiling of EUR 5,000 a month is a comparator set just above the hosted list cost: EUR 1,043 for output and EUR 3,913 for input (30,000 million tokens at USD 0.15 per million, converted at 1.15), EUR 4,957 a month or EUR 59,478 a year. A ceiling set above the favoured option cannot fail it; set independently at Chapter 21's EUR 1,500 a month, read as all-in, neither option passes (hosted 3.3 times, one owned server 7.1 times), and the choice rests on relative cost and Table 25.6. Input is 79% of the hosted cost, on Chapter 2's 15:1 mix; at 5:1 the total is EUR 2,348 a month. Joules per token cannot be measured at a service boundary, and the profile's residency rule is a constraint, not a target.

```yaml
# HWD-NR-2501 and TKL-NR-2501 (illustrative). Demand is assumed; targets are not results.
record: [HWD-NR-2501, TKL-NR-2501]
supersedes_for_worked_case: [TKL-NR-0201, TKL-NR-1501, TKL-NR-2101]
organisation: Nordvik Region
status: illustrative
as_of: 2026-12-04
demand:
  - {class: [W2, W3], mode: "Mode 1 Conversational assistants", use: citizen-facing assistant, latency: interactive}
  - {class: [W2, W3], mode: "Mode 2 Embedded workplace assistants", use: case-handling assistants, latency: interactive}
  - {class: W4, mode: "Mode 4 Built AI applications", use: retrieval over records, latency: batch, first_test: cpu}
  - {class: W5, use: imaging at the modality, route: supplier device, decided_here: false}
  - {class: W1, scale: small, gpu_hours_per_year: 1000, route: rented GPU hours}
  - {class: outside_W1_to_W5, use: simulation and model development, route: national or EuroHPC allocation}
volume:
  output_tokens_per_month: 2000000000     # assumption (Chapter 21)
  input_tokens_per_month: 30000000000     # 15 input per output token (assumption, Chapter 2)
  model: "120B-class open-weight, stated by the supplier"
ledger_target:
  ttft_ms_p95: 2000
  tokens_per_s_per_user_min: 12.5
  context_tokens_p95: {input: 6000, output: 400}
  euro_per_month_ceiling_all_in: 5000     # EUR 4,957 at the retrieved list prices
  euro_per_million_output_tokens_all_in: 2.50
  joules_per_token: not_observable        # service boundary; supplier statement requested
  residency: "assessment under OSL 10 kap. 2 a § recorded before award"
  required_evidence: "E1, or an own test on held-out Swedish case text (Chapter 10)"
review_when: [output_tokens_above_4_3e9_a_month, all_in_price_above_2_2_times_list, provider_or_model_change, six_months]
```

### Step 3: architecture class by fit

Nordvik buys a service, so the class is the supplier's choice and Nordvik's lever is the requirement. Table 25.2 records the fit and where the evidence sits.

**Table 25.2: Architecture class by workload, Nordvik Region (the book's reading)**

| Work | Class and placement | Why | Chapter |
|---|---|---|---|
| W2, W3 assistants | Merchant GPU behind a hosted service; custom silicon or SRAM-class designs only as a property of an offer that states silicon, region and price | Chip is a property of the service; the offer states the system, memory, precision and basis | 4, 5, 6, 14 |
| W4 retrieval | CPU-first measurement at stated recall, then a GPU run for comparison | Evidence supports a measurement, not a choice | 7 |
| W5 imaging | Supplier's device; Nordvik asks for the stated hardware and support period | Edge placement is not decided by the region | 7 |
| W1 small | Rented GPU-hours on demand, 1,000 a year | Below any allocation or threshold | 13, 22 |
| Simulation | National or EuroHPC allocation, where FP64 matters | Outside the token ledger | 4, 13 |

### Step 4: sourcing first, then site and power

**Sourcing (Proposition 1).** One 8x B200 server at the gpt-oss-120b anchor produces 90,204.7 tokens/s, 237.1 billion output tokens a month, so Nordvik's u is 2.0 / 237.1 = 0.84% ([353, MLCommons, 2026](29_references.md#source-353)) (E1). Owning costs EUR 14.67 an hour in the model, EUR 10,712 a month or EUR 128,540 a year, EUR 5.36 per million output tokens at that u. The hosted list is USD 0.60 per million output tokens, EUR 0.52 ([1174, Together AI, 2026](29_references.md#source-1174)) (E3). Owning breaks even with the output-only list at u = 8.7%, 20.5 billion tokens a month, 10.3 times the demand. With input tokens at the list price the hosted cost is EUR 2.48 per million output tokens, and break-even falls to u = 1.8%, still 2.2 times the demand; the anchor counts output tokens only, so this favours owning. At 5 input tokens per output token break-even is u = 3.9%, 4.6 times the demand; at a dollar rate of 1.0801 the output-only break-even is 8.6%. On the assumed inputs the decision recorded as proposed in AIDR-1701 is that Nordvik buys per token.

What control would cost is now a number. Owning one server for residency or exit control, and not for price, costs EUR 128,540 a year against EUR 59,478 hosted all-in, EUR 69,000 a year more (EUR 116,000 against output tokens alone). The ratio, 2.16, is the 2.2 times at which Table 25.6 says the decision reverses, by construction: hosting holds only while an eligible offer costs less than about twice the list. The strongest sovereignty case is control of where the data are and of the operator's jurisdiction, which a residency clause alone does not give. The residency rule for health and social-care records is assessed under the Offentlighets- och sekretesslag (2009:400) 10 kap. 2 a §, which lets secrecy give way to disclosure to a party that only technically processes or stores the data if that is not inappropriate in the circumstances ([761, Sveriges riksdag, 2009](29_references.md#source-761)), and, for a provider outside the Union, under Chapter V of the GDPR (opened only as far as Article 44). The price reference, Together AI, is not an eligible supplier, and no offer stating region, sub-processors and operator jurisdiction was priced. The Cloud Sovereignty Framework publishes no price for a sovereignty level (unverified, 2026-12-05) ([1172, European Commission, 2025](29_references.md#source-1172)) ([765, European Commission, 2026](29_references.md#source-765)), and Chapter 21 documents only regional differences of 7 to 30%. The Nordvik decision is only as good as the unobserved premium of an eligible offer.

**The site (Proposition 2).** The profile gives Nordvik a candidate site and states no size; the 1.2 MW first phase and the 3 MW reservation are assumptions of this case. They reconcile Chapter 22's design case (1.2 MW of IT at PUE 1.5, 1.8 MW rated input) with the 3 MW first stage of Chapter 17, needed by December 2029 on that chapter's record; Chapter 17's 6 MW stage and 227 kW envelope and Chapter 16's 41 kW rack class are not reconciled here. Nordvik has no data centre; its regional platform is hosted elsewhere (Chapter 23) and already pools the region's units, so its 2.0 billion tokens a month is already pooled, and the platform is where a gate G1 test would run. The site is a dormant option. Chapter 22's first reporting year of 2027 is a design case, not a plan, and a hall operating in 2027 is not *expected* on Chapter 17's evidence. The method requires the question whether demand justifies a site only after sourcing, and it does not.

At 14.3 kW provisioned for a server ([45, NVIDIA, n.d.](29_references.md#source-45)) (E3), an installed IT power of 500 kW, where reporting under Lag (2025:570) 3 § begins ([1081, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1081)), holds 34 servers, which at 30% utilisation produce 2.4 trillion tokens a month, 1,209 times Nordvik's demand. A hall of 1.2 MW IT holds 83 servers and serves 2,951 times the demand at 30% and 5,903 times at 60%; only a pooled demand of other public bodies could carry it. No published time covers a 3 MW connection: Chapter 17's 2.25 to 6.0 years cover only a regional connection above 5 MW, at most a comparator (*speculation*). Demand screened the site out before the grid time was asked, so site timing never bound here, the case's one observation about the order of decisions in T3, not a test. The cost of holding a reservation without a load (land option, queue position, missed windows) is not in the record: it is the missing number of this step. AIDR-1702 proposes to hold the site as an option and ask: the grid company's time plan under Ellagen 4 kap. 8 § (Elmarknadslagen 6 kap. 12 §) and its information on how the request is handled under 4 kap. 8 a § (6 kap. 13 §) ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906)) ([907, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-907)), the Elmarknadslagen applying from 2027-01-01 on Chapter 17's reading (*expected*; in-force date unverified, 2026-12-05), and the municipality's detaljplan position. The site lies in electricity area SE3 (assumption), where 5,100 MW of data-centre load, about 62% of Svenska kraftnät's transmission queue for data centres, was applied for on 1 December 2026 ([911, Svenska kraftnät, 2026](29_references.md#source-911)) (E2). The 500 kW reporting threshold is a screen and not an economic gate, because the hall is not priced.

**Heat (Proposition 3).** The assessment follows Chapter 19 for a hall that would exist only if the gate opened, running flat at full load. The district-heating network is a municipal company's, 2 km from the site, with 120 GWh of annual demand and an annual-average supply temperature of 70 °C (all illustrative). With 1.2 MW of IT load running flat, 80% of it captured by liquid at a 40 °C return, a heat pump lifting to 70 °C at a coefficient of performance (COP) of 4.5 delivers 0.96 × 4.5 / 3.5 = 1.234 MW using 0.274 MW of electricity. The network can absorb all of it in every season, so 10.8 GWh a year is taken, 9% of the network, with 2.4 GWh of pump electricity. At the Stockholm-derived EUR 24 per MWh and electricity at EUR 72.8 per MWh (Sweden, excluding taxes) ([1163, Eurostat, 2026](29_references.md#source-1163)) revenue is EUR 259,000 against EUR 175,000 of electricity, a margin of EUR 85,000 a year; break-even electricity is EUR 108 per MWh at EUR 24 heat, and at the stress price of EUR 161 the margin is negative. The pump adds 0.274 MW, 15% of the 1.8 MW rated input, so for the hypothetical hall L5 could bind.

The pump costs EUR 1.14 million per MW of heat, EUR 1.41 million, excluding the 2 km pipe, the connection, exchangers and operation and maintenance, for which the record holds no cost. Undiscounted payback is 16.6 years, longer than the ten years of an agreement on regulated access under 37 c § of the Fjärrvärmelag (37 a § covers only prime heat on the supply line, and the heat producer pays the connection investment); a ten-year payback needs EUR 29.2 per MWh, Chapter 19's second reading and not its first. The annual capital recovery of EUR 1.41 million at 8% is EUR 210,000 over 10 years and EUR 143,000 over 20 (pump life is not in the record), against a margin of EUR 85,000, or EUR 139,000 at EUR 29 heat, 3% below the 20-year recovery. A margin above recovery would need about EUR 30 per MWh over 20 years and EUR 36 over 10. At 60% and 30% load the margin falls in proportion, to about EUR 51,000 and EUR 25,000 a year, and the pump shrinks with the delivered heat, so the ratio is unchanged. A hall of 1.8 MW rated input would exceed the 1 MW above which Article 26(7)(d) of Directive (EU) 2023/1791 requires a cost-benefit analysis of using the waste heat for a newly planned data centre ([971, European Union, 2023](29_references.md#source-971)), and Article 26(6) sets a duty to use waste heat unless that analysis shows it infeasible. Prop. 2026/27:20, decided by the Government on 19 November 2026 and submitted to the Riksdag on 24 November, had not been decided by the Riksdag on 5 December 2026 (*expected*, if adopted, from 1 April 2027; status unverified beyond that date); its proposed 4 a § of Lag (2014:268) would make waste-heat use a duty for a data centre above 1 MW of installed effect if the analysis shows it feasible ([1080, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1080)) ([1082, Regeringen, 2026](29_references.md#source-1082)). The sink exists and the margin is positive at the base electricity price, but it does not cover the pump's capital recovery. SRD-NR-2501 records this.

```yaml
# SRD-NR-2501 (illustrative): the candidate site as a dormant option, with its heat assessment.
record: SRD-NR-2501
status: illustrative
readiness: draft
reviewed: 2026-12-04
site: {electricity_area: SE3, municipality: not stated in the book, grid_company: not stated in the book}
load:                                     # assumptions
  first_phase: {it_mw: 1.2, pue: 1.5, rated_input_mw: 1.8}
  grid_reservation_mw: 3                  # Chapter 17, stage 1; below the 5 MW of the regional process
gates:
  G1_demand: "pooled billable demand at or above 2.4 trillion output tokens a month at u = 0.3 (34 servers, 486 kW IT, the 500 kW reporting threshold)"
  G2_form: "owned or colocated form chosen by AIDR; sourcing precedes site"
  G3_information: "grid time plan and municipal detaljplan position received"
now:
  actions: [request_time_plan, ask_municipality_position]
  not_done: [connection_application, land_option, chip_order]
heat_assessment:
  network: {operator: municipal company, distance_km: 2, supply_c: 70, demand_gwh: 120}   # illustrative
  facility: {capture_share: 0.80, return_c: 40, cop: 4.5}
  results: {delivered_mw: 1.234, pump_mw: 0.274, heat_taken_gwh: 10.81, pump_gwh: 2.40, share_of_network: 0.09}
  prices_eur_per_mwh: {heat: [24, 29], electricity: [50, 72.8, 161]}
  margin_meur: {at_24_and_72_8: 0.085, at_29_and_72_8: 0.139, at_24_and_161: -0.127}
  pump_capex_meur: 1.41                    # excludes the 2 km pipe and exchangers (no cost in the record)
  payback_years: {at_24: 16.6, at_29: 10.1}
  reporting: {pump_boundary_stated: true, lag_2025_570_at_kw: 500, eed_26_7_d_above_mw: 1}
review: {every_months: 3, owner: Head of the technical department, triggers: [pooled_demand_above_2_4e12_tokens_a_month, electricity_above_108_eur_per_mwh_at_24_heat, heat_price_change, prop_2026_27_20_decision]}
```

### Step 5: portability and exit

The rented variant of Chapter 12's portability test runs before award, on three platforms: the incumbent, a candidate and a third for the exit rehearsal. **Exit (Proposition 5).** Chapter 12's defaults carry over: a porting budget of 10 engineer-days, a quality drop of at most 1% relative on held-out Swedish text, throughput of at least 0.70 of the incumbent, cost at most 1.25 times, an exit rehearsal within 48 hours, a retest every six months. These are defaults, not findings; a run by Nordvik's own staff counts as E1 and a supplier's as E4. Leaving is cheap on these defaults because the pinned model is open-weight (Chapter 12's assumption): ten engineer-days are below the EUR 69,000 a year of owning for control unless a day costs more than EUR 6,900, a rate not in the record.

### Step 6: review point

The decision is reopened at any of: monthly output tokens above 4.3 billion (the all-in break-even of Table 25.6; 20.5 billion on output tokens alone); a hosted all-in price, or the premium of an eligible sovereign offer, above about 2.2 times the retrieved list; a provider or model change; a failed six-monthly retest; the Riksdag's decision on Prop. 2026/27:20; or each December, when a new generation is *expected* on a 12-month vendor cadence (Chapter 17, from vendor statements, E4). The heaviest work stays on its allocation, whose eligibility rules the programme confirms ([733, EuroHPC JU, 2026](29_references.md#source-733)).

```yaml
# AIDR-1701 (illustrative). Builds on AIDR-1700 (Chapter 5): no direct purchase of custom-silicon capacity.
id: AIDR-1701
organisation: Nordvik Region
status: proposed
decided_by: Executive officer, on advice of the Architecture board
sponsor: Regional director of administration
inputs: [HWD-NR-2501, TKL-NR-2501, SRD-NR-2501]
question: "How is the demand for assistants and retrieval sourced in 2027?"
options:                                  # EUR per year, Chapter 21 model and list prices
  - {id: A, form: hosted per-token service, cost: 59478, note: "W2 and W3 only; input and output at the retrieved list; location unchecked; W4 volume not priced"}
  - {id: B, form: one owned server on the regional platform, cost: 128540, utilisation: 0.0084}
  - {id: C, form: dedicated hall at the candidate site, cost: not_priced, demand_fit: "1/2951 at u = 0.3"}
decision: "A for W2 and W3 in 2027; W4 after the CPU-first test; W1 on rented GPU-hours; simulation on the allocation; C held as a dormant option (SRD-NR-2501). Proposed on the assumed inputs."
constraints:
  residency: "assessment under OSL 10 kap. 2 a § before award; supplier states region and sub-processors"
  procurement: "contract term and value set the route (Table 25.5)"
  evidence: "own test on Swedish held-out text; supplier states silicon, region, price at stated latency"
exit:
  test: portability-test rented variant, three platforms
  thresholds: {quality_drop_max: 0.01, throughput_min: 0.70, cost_ratio_max: 1.25, rehearsal_hours_max: 48}
  retest_months: 6
review:
  triggers: [output_tokens_per_month_above_4.3e9, all_in_price_or_sovereign_premium_above_2.2_times_list, provider_change, prop_2026_27_20_decision]
  next_date: 2027-06-30
companion_records:
  AIDR-1702: "candidate site held as a dormant option; information requests only; gates G1 to G3 of SRD-NR-2501"
  AIDR-1703: "W1 on rented GPU-hours; simulation on the national or EuroHPC allocation, eligibility confirmed by the allocation owner"
```

## Hansa Mutual

Hansa is a mutual insurer of about 9,500 employees in seven countries headquartered in Hamburg, with commercial cloud inside the Union, colocation space in Germany for a fixed-size inference estate, and a research cluster. Its constraints are third-party risk under Regulation (EU) 2022/2554 (DORA), the AI Act obligations of Chapter 22, and cost per claim handled. The decision-makers are the group executive committee delegate (approves), the chief claims officer (owner of cost per claim), the head of model validation, the third-party risk manager, the head of security, legal counsel and group procurement.

### Step 1: demand

The profile places the agents and assistants of claims and underwriting in the cloud (**W2 Prefill** and **W3 Decode** at volume) and regulated workloads on the estate. Two workloads are in play and they are not comparable. Chapter 2's cloud agent makes five calls a claim of 30,000 input and 1,500 output tokens each, 150,000 input and 7,500 output tokens, with a ceiling of EUR 0.20 a claim. The estate case of Chapter 21 is 200,000 output tokens a claim, 27 times as many, from reasoning and tool loops on a large mixture-of-experts anchor; it counts output tokens only and prices them at the benchmark's saturated rate, so its EUR 0.0585 to 0.0717 is a cost at saturation and not a ceiling for an agent with input tokens. This case reads the estate as the regulated share of claims: the 4 million agent-handled claims a year of Chapter 21 are processed on the estate and not by the cloud agent, which handles other claims and is not decided here. The 4 million, the 200,000 tokens and the split are assumptions with no source (E5), and Proposition 4 and Table 25.6 test the tokens a claim. The case is 800 billion output tokens a year, in **Mode 4 Built AI applications** (Chapter 2), on a benchmark workload and not a model recommendation. The research cluster (**W1 Train** and catastrophe-model work outside the ledger) is taken at 512 H100-class accelerators, as in Chapters 13 and 22; compute used by entities outside the Union stays in a separate arrangement and is not decided here.

### Step 2: token-ledger targets

```yaml
# HWD-HM-2501 and TKL-HM-2501 (illustrative). Demand is assumed; targets are not results.
record: [HWD-HM-2501, TKL-HM-2501]
organisation: Hansa Mutual
status: illustrative
as_of: 2026-12-04
estate:
  site: colocation, Germany
  class: [W2, W3]
  mode: "Mode 4 Built AI applications"
  claims_per_year: 4000000
  output_tokens_per_claim: 200000          # reasoning and tool loops included (Chapter 21)
  output_tokens_per_year: 800000000000
  share_through_cloud_route: 0.08          # assumption: 5% overflow, 3% failover; same regulatory terms
research_cluster: {class: W1, accelerators: 512, generation: H100-class, priced: false}
outside_union_compute: {decided_here: false, route: separate arrangement under export-control review}
ledger_target:
  anchor: {system: 8x B200, benchmark: MLPerf Inference v6.1 Server, tokens_per_s: 56121.3, grade: E1}
  precision: "as submitted; a move from 8-bit floating point (FP8) to 4-bit NVFP4 only after the precision test TKL-HM-1001"
  ttft_ms_p95: 5000
  tokens_per_s_per_user_min: 6.67          # assumption of Chapter 2 (150 ms); anchor limit is 12.5
  euro_per_claim_ceiling: 0.0585           # not above pay-per-use rent at list (assumption: no premium for control)
  joules_per_token_wall: 0.186             # derived: power (Lenovo run, E1 derived) over throughput (CoreWeave run); different submitters, so E5
  required_evidence: "E1 anchor and an own test on German claims text (Chapter 10)"
review_when: [claims_volume_below_0.67_of_assumption, output_tokens_per_claim_below_133000, cloud_share_above_0.39, measured_rate_below_0.55_of_anchor, server_quote_above_1.75_times_estimate, rent_list_below_0.63_of_list, supplier_changes_format]
```

### Step 3: architecture class by fit

The estate serves reasoning-heavy agents at moderate concurrency, which is **W3 Decode** at a relaxed tier (Chapter 14). A merchant-GPU eight-accelerator server fits it and keeps the estate within a portable software stack (Chapter 12); AIDR-1750 of Chapter 5 already records that decision. Wafer-scale and SRAM-rack designs would need two to four wafers or one to two racks per replica and are candidates only for a latency tier bought as a service inside the Union (Chapter 6). The research cluster is a GPU cluster by the demands of **W1 Train** (Chapters 11 and 13).

### Step 4: sourcing first, then site and power

**Sizing (Proposition 4).** Chapter 21 assumed two servers and found owning dearer than rent. Two servers do 3,539.7 billion tokens a year, u = 22.6%, and cost EUR 271,593 a year at the German price excluding taxes and EUR 286,916 including them, EUR 0.0679 and 0.0717 a claim, against EUR 0.0585 for rent, EUR 234,137 a year; the break-even occupancy is a* = 26.2% and 27.7% (Chapter 21's term; it prices rent without headroom, the basis most favourable to rent, as Table 25.3 shows) ([1163, Eurostat, 2026](29_references.md#source-1163)) ([798, Nebius, 2026](29_references.md#source-798)). What is the second server for? One server does 1,769.8 billion tokens a year, more than the 800 billion demanded, so the second is availability, at EUR 135,796 to 143,458 a year, EUR 0.034 to 0.036 a claim. A route into the commercial cloud inside the Union, which the profile already has, carries the tokens of a failed or saturated server and is the second route that Chapter 6's exit conditions call for; Article 28(8) of DORA requires exit strategies with identified alternatives for a critical or important function, which such a route supports but the Article does not prescribe as a second route ([687, European Union, 2022](29_references.md#source-687)). With one owned server and 8% of tokens through the cloud route (assumed, no source: 5% peak overflow, 3% failover) the cost is EUR 154,527 to 162,189 a year, EUR 0.0386 to 0.0405 a claim, 34% to 31% below rent and 43% below two owned servers; own utilisation is 41.6%. Pay-per-use capacity is not guaranteed at failover, so a reserve would have to be priced: reserving 15.5% to 17.1% of one server's committed rent, EUR 465,575 a year (USD 7.64 per GPU-hour, a daily index read on 5 December 2026 ([800, Silicon Data, 2026](29_references.md#source-800)); E5; EUR 0.116 a claim), uses up the whole gap to rent.

Table 25.3 shows the options. Pay-per-use rent is priced without headroom, the basis most favourable to rent. With the same headroom of 0.75 applied to rent (EUR 0.0585 / 0.75 = EUR 0.0780 a claim, EUR 312,183 a year), two owned servers cost 87% to 92% of rent and one server with the cloud route 50% to 52%, so on that basis the order between one server and rent is the same and two servers also beat rent; Table 25.6 gives every threshold on both bases. The one-server design stays below rent until 39% to 42% of the tokens go through the cloud (72% to 75% on the headroom basis), and while total demand stays above 63% to 67% of the assumed 800 billion tokens at 8% overflow (46% to 49%). The dollar rate of 1.0801 raises the rows by 5% to 6.5% and leaves the order unchanged.

The tokens a claim carry the decision. At 4 million claims the one-server hybrid beats rent only above about 133,000 output tokens a claim (126,000 excluding taxes; 98,000 and 93,000 on the headroom basis). At Chapter 2's 7,500 the estate would run at 1.7% utilisation, Nordvik's regime, rent would cost EUR 8,780 a year and the hybrid would be 15 to 16 times dearer. Hansa's decision holds only if agents of 100,000 or more output tokens a claim are real, an E5 assumption; the anchor also omits prefill, which works against one server for tool-loop agents. The anchor is a ceiling on the rate and so a floor on cost: Chapter 21 reports that a realised rate of 0.15 of the anchor reproduces another source's cost, and no distribution was found. At a realised rate below 55% of the anchor one server no longer carries 92% of the demand within the 0.75 headroom (assumed), so the second server returns: at 0.55 the rent rises to EUR 0.1064 a claim and the hybrid with two servers is EUR 305,649 a year (EUR 0.0764 a claim); at 0.15 the case needs four servers and the hybrid is EUR 0.167 a claim against rent at EUR 0.390. The absolute cost per claim, and so the ceiling of TKL-HM-2501, is not rate-invariant: the rate must be measured on rented hardware before purchase.

The design is sensitive to price. The facility charge is a hyperscale build cost, not a colocation tariff; doubling it raises the hybrid by 15%, to EUR 177,723. A server at 1.5 times the assumed price gives EUR 202,441 and at 2.0 times EUR 250,354, above rent; the break-even is 1.83 times (1.75 including taxes), and the estimate is not a quotation. A three-year life gives EUR 207,166 and a 12% cost of capital EUR 169,465 (the facility charge is re-annuitised too). Network, storage, licences and staff beyond the 10% uplift are not modelled.

**Table 25.3: Hansa's options at 4 million claims a year (EUR a year and per claim; German price excluding taxes, then including; illustrative)**

| Option | EUR per year | EUR per claim | Own utilisation | Residency and exit | Grade of inputs |
|---|---|---|---|---|---|
| A. Pay-per-use rent | 234,137 | 0.0585 | not applicable | Residency and exit by contract, no committed capacity | E3 list |
| A'. Pay-per-use rent with the same 0.75 headroom as the owner (not in Chapter 21) | 312,183 | 0.0780 | not applicable | As A | E3 list, headroom assumed |
| B. Two owned servers (Chapter 21) | 271,593 to 286,916 | 0.0679 to 0.0717 | 22.6% | Own capacity; the second server carries no load the first could not | E1 anchor, E5 cost |
| C. One owned server and cloud route (8%) | 154,527 to 162,189 | 0.0386 to 0.0405 | 41.6% | Own capacity; second route exists by design | as B, plus assumption of 8% |
| D. Committed rent for the same hours (index, not carried into the AIDR: it prices idle hours at a neocloud index) | 465,575 | 0.1164 | 45.2% | Capacity guaranteed; idle hours borne by Hansa | E5 index |

**Site and power.** The estate is 14.3 kW provisioned (28.6 kW for the second server's option), air-cooled DGX B200 class, one rack in a colocation hall ([45, NVIDIA, n.d.](29_references.md#source-45)) (E3). At this size none of **L4 Facility** and **L5 Energy** binds: the 227 kW envelope that Chapter 17 recorded for SRD-HM-1701 is a design maximum of a rack-scale generation and is 16 times the whole estate. No layer binds; the contract determines the outcome. SRD-HM-2501 therefore asks the provider for the four things of SRD-HM-1701 (energisation date, allocation procedure, position on §§ 11 and 12 of the Energieeffizienzgesetz (EnEfG), term against the binding date of the chip) and for the data of SRD-HM-1601: rack class and cooling mode, upgrade path, facility-water supply, and the data it reports under Article 12 of the Energy Efficiency Directive (EED), Directive (EU) 2023/1791 ([971, European Union, 2023](29_references.md#source-971)). The refresh path sets the minimum unit: a GB200 NVL72 rack is about 120 kW and a Vera Rubin NVL72 227 kW at its maximum (in production, with a first customer on 30 September 2026, Chapter 16; no delivery count is public), 8.4 and 15.9 times a server (derived; ([149, NVIDIA Corporation, 2026](29_references.md#source-149)) ([840, NVIDIA, 2026](29_references.md#source-840)); E3). NVIDIA names an eight-accelerator HGX Rubin NVL8 system alongside the rack, with availability *expected* on its announcement ([627, NVIDIA, 2026](29_references.md#source-627)) (E4); if none shipped, the exit condition below would apply.

### Step 5: portability and exit

The owned variant of Chapter 12's test runs on the estate, on the cloud route as the candidate and on a third platform as the exit rehearsal, with joules per token at the wall and the largest job the contract covers. The thresholds are Chapter 12's defaults; the exit rehearsal of at most 48 hours is evidence for the tested exit strategy that Article 28(8) of DORA requires for ICT services supporting a critical or important function, where the estate supports one ([687, European Union, 2022](29_references.md#source-687)). The exit conditions are the book's own: no workload depends on one hosted provider without a second route; the estate leaves the colocation if its operator cannot state PUE and reuse data (as Chapter 19 reads § 11 EnEfG) or the successor is offered only as a rack; the supplier gives notice of any change of format, engine or kernel (Chapter 10).

### Step 6: review point

First review on 2027-06-30 and then every six months, with the portability retest; also at any of: total tokens falling below 67% of the assumption (rent wins on the including-taxes basis; 63% excluding), tokens a claim below about 133,000, a measured rate below 55% of the anchor (second server), a rent list falling by more than a third, a server quotation above 1.75 times the estimate, a change of colocation operator, the CRA application date for servers placed on the market (11 December 2027, Article 71(2) of the Cyber Resilience Act (CRA), *expected*), and the end of the model's assumed 5-year life.

```yaml
# AIDR-1751 (illustrative). Builds on AIDR-1750 (Chapter 5): regulated estate on merchant GPUs.
id: AIDR-1751
organisation: Hansa Mutual
status: proposed
decided_by: Group executive committee delegate
consulted: [Head of model validation, Third-party risk manager, Head of security, Chief claims officer, legal counsel, group procurement]
inputs: [HWD-HM-2501, TKL-HM-2501, SRD-HM-2501]
question: "How is the regulated inference estate sized and sourced for 2027?"
options:
  - {id: A, form: pay-per-use rent, cost: 234137, per_claim: 0.0585}
  - {id: B, form: two owned servers, cost: [271593, 286916], per_claim: [0.0679, 0.0717]}
  - {id: C, form: one owned server and cloud route inside the Union, cost: [154527, 162189], per_claim: [0.0386, 0.0405]}
decision: "C. Reserve space and power for a second server (28.6 kW) as an option; do not buy it in 2027."
conditions:
  pre_purchase: "realised rate and output tokens a claim measured on the workload on rented hardware; one server only if the rate is at least 0.55 of the anchor and the tokens a claim at least 133,000 (126,000 excluding taxes)"
  second_route: {reserved_share_break_even: [0.171, 0.155], recovery_time_hours_max: 4, failover_share: 0.03, note: "recovery time and the 3% failover share are assumptions with no inference-fleet source; reserved capacity to be priced in the tender"}
  precision: "no move from FP8 to NVFP4 before TKL-HM-1001 passes"
  contract: "colocation provider states energisation date, PUE and reuse data (as Chapter 19 reads § 11 EnEfG), upgrade path"
  dora: "provider and cloud route in the register of information (Art 28(3)); exit plan tested (Art 28(8))"
exit:
  test: portability-test owned variant, three platforms
  thresholds: {quality_drop_max: 0.01, throughput_min: 0.70, cost_ratio_max: 1.25, rehearsal_hours_max: 48}
  leave_if: [operator_cannot_state_pue_and_reuse_data, successor_offered_only_as_rack, supplier_changes_format_without_notice]
review:
  next_date: 2027-06-30
  triggers: [claims_volume_below_0.67, output_tokens_per_claim_below_133000, cloud_share_above_0.39, measured_rate_below_0.55_of_anchor, server_quote_above_1.75_times_estimate, rent_list_below_0.63_of_list, reserve_above_0.155_of_committed_rent, colocation_tariff_above_2x_facility_charge, operator_change]
companion_records:
  AIDR-1752: "research cluster, 512 H100-class: no expansion in 2027; compute estimate before each run (Chapter 22); fabric acceptance before any change (Chapter 11)"
```

## Obligations the decisions carry

Chapter 22 holds the full registers. Table 25.4 lists only what these decisions add, with an owner and a date.

**Table 25.4: Obligations that attach to the decisions (the book's reading, not legal advice)**

| Decision | Instrument and provision | Owner (role) | Trigger and label |
|---|---|---|---|
| AIDR-1701 | Lag (2016:1145) 19 a kap. 2 §: direct award where the estimated value is below SEK 700,000 (valuation as in Table 25.5); the limit does not cover Annex 2 services, where a threshold applies ([1171, Sveriges riksdag, 2016](29_references.md#source-1171)); sub-central threshold EUR 216,000 from 2026-01-01 (Chapter 21 gives it for 2026 and 2027) ([1287, European Commission, 2025](29_references.md#source-1287)) | Procurement; legal counsel | At award; see Table 25.5 |
| AIDR-1701 | Cybersäkerhetslag (2025:1506) 2 kap. 3 §: supply-chain measure in the contract, on the profile's reading ([1197, Sveriges riksdag, 2025](29_references.md#source-1197)) | Security officer | At award |
| AIDR-1702 (companion of AIDR-1701) / SRD-NR-2501 | Lag (2025:570) 3 § at an installed IT power demand of at least 500 kW; Energy Efficiency Directive Art 26(7)(d) cost-benefit analysis, and Art 26(6) duty to use waste heat unless infeasible, above 1 MW total rated energy input; Fjärrvärmelag 37 § and 37 c § (ten years); proposed 4 a § in Lag (2014:268) (as Chapter 19 reads it) | Head of the technical department | Only if G1 passes; Prop. 2026/27:20 undecided on 5 December 2026, *expected* 1 April 2027 if adopted |
| AIDR-1751 | DORA Art 28(3) register of information covering the provider and the cloud route, with critical or important arrangements distinguished; Art 28(8) exit strategy and tested exit plan ([687, European Union, 2022](29_references.md#source-687)) | Third-party risk manager | Before contract signature |
| AIDR-1751 | EnEfG § 11: the operator's PUE and reuse data passed to Hansa by contract ([1301, Bundesrepublik Deutschland, 2023](29_references.md#source-1301)), as amended from 31 December 2026 ([1303, Bundesrepublik Deutschland, 2026](29_references.md#source-1303)) | Procurement | Operator's duties from 1 July 2027 on Chapter 19's reading (*expected*, a dated provision) |
| AIDR-1751 | Cyber Resilience Act (Regulation (EU) 2024/2847), for a server placed on the market from 11 December 2027 (Art 71(2)): the manufacturer states a support period of at least five years unless shorter use is expected, with its end date at purchase (Art 13(8), 13(19)), and draws up a software bill of materials (Annex I Part II, point 1); products placed earlier are outside unless substantially modified (Art 69(2)); whether a server is in scope is Chapter 22's reading ([1200, European Union, 2024](29_references.md#source-1200)) | Procurement | *Expected* date; purchase timing |
| AIDR-1752 | AI Act (Regulation (EU) 2024/1689) Art 51(2): 10^25 FLOP of training computation; 512 accelerators for 90 days is about 2.0 × 10^24 FLOP on Chapter 22's assumptions; whether a model used only internally is "placed on the market" is Chapter 22's open reading, unverified 2026-12-05 ([725, European Union, 2026](29_references.md#source-725)) | Head of Group Quantitative Research | Re-estimate before each run |

### Contract term and procurement route (Proposition 6)

**Table 25.5: Nordvik's contract term sets the procurement route (EUR 59,478 a year; SEK at the ECB rate of 11.236 on 4 December 2026)**

| Term | Contract value, EUR | In SEK | Route on the book's reading |
|---|---|---|---|
| 1 year | 59,478 | 668,300 | Below SEK 700,000 at the model's rate, if not an Annex 2 service and before any W4 volume (unpriced): direct award possible, but not at the ECB rate (see below) |
| 2 years | 118,957 | 1,336,600 | Above SEK 700,000, below EUR 216,000: Swedish below-threshold rules |
| 4 years | 237,913 | 2,673,200 | At or above EUR 216,000 net of VAT: Directive 2014/24/EU applies (Art 4(c)), among its rules technical specifications (Art 42), award criteria (Art 67) and life-cycle costing (Art 68) ([675, European Union, 2014](29_references.md#source-675)) |

The kronor limit equals EUR 62,300 at the ECB rate ([1284, ECB, 2026](29_references.md#source-1284)). At 1.0801 instead of 1.15 the hosted cost is EUR 63,327, SEK 711,500, above the limit, so even one year may not qualify. The estimated value is the total amount payable net of value-added tax (VAT), including options and renewals set out in the procurement documents (Article 5(1) of the Directive); a per-token service states no total price, and Article 5(14) then takes the total value of a fixed term of up to 48 months and the monthly value times 48 for a longer or open term, so a longer term does not escape the 4-year row. A procurement may not be subdivided, nor the valuation method chosen, to stay outside the Directive (Article 5(3)). Table 25.5 therefore shows how the route moves with the valuation, not a way to choose a route: the technology is the same in all three rows, and counsel confirms the valuation rule.

## What would reverse each decision (Proposition 7)

**Table 25.6: The numbers that flip each decision (illustrative; each from the model of this chapter; the Hansa rows on both rent bases)**

| Decision | Input | Base | Flips at, rent as in Chapter 21 | Flips at, rent with 0.75 headroom | Direction |
|---|---|---|---|---|---|
| Nordvik hosts | Monthly output tokens | 2.0 billion | 4.3 billion (input at the list); 20.5 billion (output-only list) | not applicable | Own one server on the platform |
| Nordvik hosts | Hosted all-in price, or premium of an eligible sovereign offer | EUR 2.48 per million output | 2.2 times higher (equal to the owned-to-hosted cost ratio, 2.16) | not applicable | Own one server |
| Nordvik holds the site | Pooled billable demand | 2.0 billion a month | 2.4 trillion a month at u = 0.3 (1,209 times): a screening threshold, not a cost reversal; the hall is unpriced | not applicable | Open G1 |
| Hansa one server | Total tokens a year (claims times tokens a claim) | 800 billion | below 504 to 533 billion (63% to 67%) | below 370 to 391 billion (46% to 49%) | Rent |
| Hansa one server | Output tokens a claim at 4 million claims | 200,000 | below 126,000 to 133,000 (Chapter 2's agent: 7,500) | below 93,000 to 98,000 | Rent |
| Hansa one server | Tokens through the cloud route (assumed 5% overflow and 3% failover) | 8% | above 39% to 42% | above 72% to 75% | Rent |
| Hansa one server | Realised rate | 1.0 of anchor | below 0.55 (two servers and cloud: EUR 305,649 a year; four servers at 0.15) | as left | Second server |
| Hansa one server | Server price | USD 400,000 | above 1.83 times (1.75 incl. taxes) | above 2.65 times (2.57) | Rent |
| Hansa one server | Rent list | USD 8.50 per GPU-hour | below 0.63 times (0.67 incl. taxes) | below 0.46 times (0.49) | Rent |
| Hansa one server | Reserved share of committed rent for the cloud route | 0 | above 17.1% (15.5% incl. taxes) of one server | above 34% (32%) | Rent |
| Hansa one server | Facility charge | hyperscale build cost | doubled gives +15%, still below rent | as left | None |
| Hansa two servers | Output tokens a claim | 200,000 | two servers cost less than rent above 232,000 to 245,000 | above 174,000 to 184,000 (already true at 200,000) | Own two servers |
| Heat | Electricity price | EUR 72.8 | above EUR 108 at EUR 24 heat | not applicable | No margin |

## The counter-positions

**The case is arithmetic on assumptions and proves nothing.** Every volume is invented, and Table 25.6 gives, for each decision, the input at which it reverses. Nordvik's decision survives a factor of 2.2 in volume or price. Hansa's survives a 33% fall in volume but not a server price 1.8 times the estimate, a fall in tokens a claim from 200,000 to about 130,000, or a reading of the same profile in which the estate's agents resemble Chapter 2's (7,500 output tokens a claim, where rent costs EUR 8,780 a year and the hybrid is 15 times dearer). Its workload, graded E5, is as fragile as its server price.

**A region should own compute for sovereignty, whatever it costs.** The objection says that a list price omits the value of control of the location of the data and the jurisdiction of the operator, which a residency clause does not give and which the Commission scores in its tenders (Chapter 21). The case prices control at EUR 69,000 to 116,000 a year more for one owned server, and concedes that the hosted decision is only as good as the unobserved premium of an eligible offer: an offer at about twice the list, 2.16 times, reverses it. Chapter 21 documents no sovereignty premium, so safety below 2.2 times is not shown. If the board wants physical control, the decision record says it is a policy and not an economy.

**One owned server is not a real alternative at u = 0.84% (a cloud or operator view).** A single unredundant server cannot carry a public service; a real owned alternative needs two, EUR 257,000 a year, 4.3 times the hosted bill. The case uses one because it is the cheapest owned form and still loses.

**The network would fund the pump and pay more for heat (a district-heating operator view).** Chapter 19 reports Stockholm's open district heating, where the network finances the connection and pays about EUR 190,000 per MW a year; for 1.234 MW that is about EUR 234,000, the same order as the EUR 259,000 of revenue at EUR 24 per MWh. The connection and pipe would then move to the operator, but the EUR 1.41 million pump would stay with the data centre unless the operator financed it too. The result reverses only if the operator finances the pump, or pays above about EUR 30 per MWh over 20 years (EUR 36 over 10), or if electricity falls below EUR 108 per MWh at EUR 24 heat; Table 25.6 carries the last and SRD-NR-2501 the first two as triggers.

**A regulated estate needs committed failover, not pay-per-use rent (a resilience view).** Chapter 23 finds interruption the normal state of synchronous training at scale and covers no inference estate, so for a regulated estate failover is a requirement to be stated, not a finding, and the 3% failover share is an assumption. A reserve of 15.5% to 17.1% of a committed server cancels the gap to rent on the Chapter 21 basis (32% to 34% on the headroom basis). The hybrid's advantage holds only if the board accepts unguaranteed failover for part of the workload or the reserve is cheaper than the committed list; AIDR-1751 carries a recovery-time condition and a reserve to price.

**Hansa should rent everything: rent is cheaper at u = 22.6%.** That holds for Chapter 21's design with a second, mostly idle server, and only on the basis that prices rent without headroom; with the same headroom two servers already beat rent. It does not hold for one server at 45% utilisation with a cloud route, and pay-per-use rent buys no committed capacity or exit control (Chapter 21).

## What this means

These are the author's conclusions, drawn on assumed inputs. The method works as a procedure: each step produced a record, settled by a ledger number and a threshold. For Nordvik the threshold was a comparator set above the favoured option, which could not fail it, so that part demonstrates the procedure and does not test it. The unit that mattered was euro per million output tokens at stated utilisation, but its definition moved Nordvik's break-even 4.7-fold (10.3 times demand on output tokens, 2.2 times with input) without changing the decision, and for Hansa prefill is omitted, so a ledger entry must state what it counts. The class was fixed in advance by AIDR-1700 and AIDR-1750, so the absence of a chip choice is a consequence of the case design.

The labels follow the vocabulary of the earlier chapters (supported, consistent, open, not tested), and a case does not override them. T2: Chapter 21 says consistent for the narrow claim that a ledger entry needs u, not tested against a peak-operations ranking; this case is consistent with that and adds only that an entry must say what it counts. T3: Chapter 17 reads it as supported for the connection against the vendor cadence, consistent for the shell and open as stated; this case does not test it. T4 by part, after Chapter 19: that heat is an asset only where there is a sink is open and consistent with the case; that reuse reduces the heat a district's plants must produce is supported by Chapter 19 where a network takes the heat and is not tested here. T5: Chapter 20 finds exposure supported and Chapter 21 finds term and region consistent, with sovereignty and lock-in open; here it is open, because Hansa's second route is priced as pay-per-use rent while the capacity that makes it a route, the risk it covers and the reserve are not (Table 25.6). Chapter 26 judges the theses.

### Practical guide: assembling a decision file

**Purpose.** To produce, for one sourcing decision, the six records that let a board sign and a successor reverse the decision.

**Roles.** The sponsor owns the file; the capacity owner holds the demand and u; the finance partner the cost model; procurement the contract term; legal counsel the register; the third-party risk manager or Security officer the exit.

**Steps.** (1) Write HWD with volumes marked as assumptions. (2) Write TKL with ceilings, boundary and required grade. (3) Fill the architecture table. (4) Run the script below with your own volumes; if u is below the break-even, stop at sourcing and write the site as an option with gates. (5) Run the portability test and record the thresholds. (6) Write the AIDR with the reversing numbers and the review date. (7) Add the obligations delta to the register of Chapter 22.

**Definition of done.** Every YAML parses; every figure is cited or marked as an assumption; the AIDR lists the numbers at which it reverses; the dates exist.

```python
# Chapter 25 model, reduced. Inputs as Chapter 21; A = assumption of this chapter.
FX, WACC, LIFE, PUE, OPS, H = 1.15, 0.08, 5, 1.3, 0.10, 8760
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)
FAC = 11433 * crf(14) + 309            # USD per kW-year (Chapter 21, from source 880)
KW_LOAD, KW_PROV, CAPEX = 10.437, 14.3, 400e3   # [786], [45], USD (E5)
GPTOSS, R1 = 90204.7, 56121.3          # MLCommons MLPerf Inference v6.1 Server, 8x B200, tokens/s [353]

def own_hour(kwh):                     # EUR per server-hour, paid whether used or not
    cap = CAPEX / FX * crf(LIFE) / H
    fac = KW_PROV * FAC / FX / H
    return (cap + fac + KW_LOAD * PUE * kwh) * (1 + OPS)

cap_m = GPTOSS * 3600 * 730            # Nordvik: tokens per server-month
u = 2.0e9 / cap_m
host_out, host_in = 0.60 / FX, 0.15 / FX           # EUR per million tokens [1174]
hosted_m = host_out * 2000 + host_in * 30000       # EUR per month, 2,000 and 30,000 million tokens
u_star = own_hour(0.0728) / (GPTOSS * 3.6e-3) / (hosted_m / 2000)
print(f"NR u={u:.2%} hosted {hosted_m:,.0f}/month u*={u_star:.2%} ({u_star/u:.1f}x)")
for kw in (500, 1200):
    n = int(kw // KW_PROV)
    print(f"NR {kw} kW: {n} servers, {n*0.3*cap_m/2.0e9:,.0f}x demand at u=30%")

claims, tpc, s = 4e6, 2e5, 0.08        # Hansa (A)
rent_h = 8 * 8.50 / FX                 # [798]
rent_claim = rent_h / (R1 * 3.6e-3) * tpc / 1e6
for kwh in (0.1283, 0.1869):           # [1163]
    one = own_hour(kwh) * H
    hyb = one + s * rent_claim * claims
    print(f"HM {kwh}: 1 server {one:,.0f}; 2 servers {2*one:,.0f}; 1 + cloud {hyb:,.0f} "
          f"({hyb/claims:.4f}/claim) rent {rent_claim*claims:,.0f} ({rent_claim:.4f})")
```

### Across the usage modes

**Table 25.7: Usage modes in the two cases (the book's reading)**

| Mode | In these cases | Hardware consequence |
|---|---|---|
| **Mode 0 Ambient AI** | Features of office suites; neither profile sizes them | None here; a licence matter |
| **Mode 1 Conversational assistants** | Nordvik's citizen-facing assistant | Interactive W2 and W3; hosted tokens |
| **Mode 2 Embedded workplace assistants** | Nordvik's case-handling assistants | Same hosted service; residency assessment |
| **Mode 3 Agentic work tools** | Underwriting assistants of Hansa (cloud) | Cloud route; not decided here |
| **Mode 4 Built AI applications** | Hansa's claims estate; Nordvik's retrieval | One owned server; CPU-first retrieval test |
| **Mode 5 Autonomous production agents** | Not placed by either profile | Would raise availability needs and so would favour the second server |

### Nordvik Region and Hansa Mutual

Illustrative. This chapter extends the profiles with case assumptions, which the integrators may adopt: Nordvik's candidate site in electricity area SE3, a first phase of 1.2 MW IT and a 3 MW reservation beside a municipal network of 120 GWh a year at 70 °C, 2 km away; Hansa's research cluster of 512 H100-class accelerators and 8% of the estate's tokens through the cloud route.

## Summary

This chapter concerned **L1 Silicon** to **L5 Energy**, **W1 Train** to **W4 Retrieve and embed**, the **token ledger**, the evidence grades **E1** to **E5** and the **binding constraint**. Run on two organisations, the method of Chapter 24 gave opposite sourcing decisions for a measurable reason: Nordvik's assumed demand fills 0.84% of one server and Hansa's 45%. Nordvik buys hosted tokens at about EUR 59,000 a year all-in and holds its site as an option; Hansa keeps one owned server with a cloud second route at EUR 0.039 to 0.041 a claim, a decision that holds only above about 126,000 to 133,000 output tokens a claim.

Everything rests on assumed volumes and E5 prices; Table 25.6 gives the numbers that reverse each decision, and Hansa's is the more fragile.

Chapter 26 judges T0 to T5 against the evidence of the whole book.

## Sources

1. **European Central Bank (2026).** *Euro foreign exchange reference rates, USD and SEK, 2026-12-04.* ECB Data Portal. ([1284, ECB, 2026](29_references.md#source-1284))
2. **MLCommons (2026).** *MLPerf Inference v6.1 results.* ([353, MLCommons, 2026](29_references.md#source-353))
3. **MLCommons (2025).** *MLPerf Inference v5.1 results.* ([786, MLCommons, 2025](29_references.md#source-786))
4. **Patel, D. and Nishball, D. (2025).** *H100 vs GB200 NVL72 Training Benchmarks.* ([1165, Patel et al., 2025](29_references.md#source-1165))
5. **Michael, A. & Cottier, B. (2026).** *Servers account for 60% of the total cost of ownership of a one-gigawatt AI data center.* ([880, Michael & Cottier, 2026](29_references.md#source-880))
6. **NVIDIA (n.d.).** *NVIDIA DGX B200.* ([45, NVIDIA, n.d.](29_references.md#source-45))
7. **Eurostat (2026).** *Electricity prices for non-household consumers, nrg_pc_205.* ([1163, Eurostat, 2026](29_references.md#source-1163))
8. **Nebius (2026).** *AI Cloud pricing.* ([798, Nebius, 2026](29_references.md#source-798))
9. **Together AI (2026).** *Together AI pricing.* ([1174, Together AI, 2026](29_references.md#source-1174))
10. **Silicon Data (2026).** *Neocloud GPU rental index.* ([800, Silicon Data, 2026](29_references.md#source-800))
11. **European Commission (2025).** *Cloud Sovereignty Framework, Version 1.2.1.* ([1172, European Commission, 2025](29_references.md#source-1172))
12. **European Commission (2026).** *Commission advances cloud sovereignty through strategic procurement.* ([765, European Commission, 2026](29_references.md#source-765))
13. **Sveriges riksdag / Regeringskansliet (2026).** *Lag (2025:570) om offentliggörande av information om datacenters energiprestanda.* ([1081, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1081))
14. **Sveriges riksdag / Regeringskansliet (2026).** *Ellag (1997:857).* ([906, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-906))
15. **Sveriges riksdag / Regeringskansliet (2026).** *Elmarknadslag (2026:1281).* ([907, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-907))
16. **Svenska kraftnät (2026).** *Ansök effekt per elområde.* ([911, Svenska kraftnät, 2026](29_references.md#source-911))
17. **Danish Energy Agency (2026).** *Technology Data for Industrial Process Heat.* ([1075, Danish Energy Agency, 2026](29_references.md#source-1075))
18. **Sveriges riksdag / Regeringskansliet (2026).** *Fjärrvärmelag (2008:263).* ([1080, Sveriges riksdag / Regeringskansliet, 2026](29_references.md#source-1080))
19. **Regeringen (2026).** *Prop. 2026/27:20.* ([1082, Regeringen, 2026](29_references.md#source-1082))
20. **EuroHPC Joint Undertaking (2026).** *AI Factories Access Modes.* ([733, EuroHPC JU, 2026](29_references.md#source-733))
21. **European Union (2023).** *Directive (EU) 2023/1791 (recast), Article 26.* ([971, European Union, 2023](29_references.md#source-971))
22. **NVIDIA Corporation (2026).** *DGX GB200 and DGX GB300 User Guide: Hardware overview.* ([149, NVIDIA Corporation, 2026](29_references.md#source-149))
23. **NVIDIA (2026).** *NVIDIA Vera Rubin Datasheet.* ([840, NVIDIA, 2026](29_references.md#source-840))
24. **NVIDIA (2026).** *NVIDIA Kicks Off the Next Generation of AI With Rubin.* ([627, NVIDIA, 2026](29_references.md#source-627))
25. **Sveriges riksdag (2016).** *Lag (2016:1145) om offentlig upphandling.* ([1171, Sveriges riksdag, 2016](29_references.md#source-1171))
26. **European Commission (2025).** *Delegated Regulation (EU) 2025/2152, thresholds.* ([1287, European Commission, 2025](29_references.md#source-1287))
27. **Sveriges riksdag (2025).** *Cybersäkerhetslag (2025:1506).* ([1197, Sveriges riksdag, 2025](29_references.md#source-1197))
28. **European Parliament and Council (2022).** *Regulation (EU) 2022/2554 (DORA), consolidated version 02022R2554-20221227.* ([687, European Union, 2022](29_references.md#source-687))
29. **Bundesrepublik Deutschland (2023).** *Energieeffizienzgesetz, § 11 und § 12.* ([1301, Bundesrepublik Deutschland, 2023](29_references.md#source-1301))
30. **European Union (2024).** *Regulation (EU) 2024/2847 (Cyber Resilience Act).* ([1200, European Union, 2024](29_references.md#source-1200))
31. **European Parliament and Council (2026).** *Regulation (EU) 2024/1689 (AI Act), consolidated version of 27 July 2026.* ([725, European Union, 2026](29_references.md#source-725))
32. **European Parliament and Council of the European Union (2014).** *Directive 2014/24/EU on public procurement.* ([675, European Union, 2014](29_references.md#source-675))
33. **Sveriges riksdag (2009).** *Offentlighets- och sekretesslag (2009:400), 10 kap. 2 a § as amended by SFS 2023:335.* ([761, Sveriges riksdag, 2009](29_references.md#source-761))
34. **Bundesrepublik Deutschland (2026).** *Gesetz zur Beschleunigung der Umsetzung der Energieeffizienzrichtlinie vom 22. Dezember 2026 (BGBl. 2026 I Nr. 437)*, in force 31 December 2026. ([1303, Bundesrepublik Deutschland, 2026](29_references.md#source-1303))
