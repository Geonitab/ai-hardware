# Economics: total cost, utilisation and cost per token {#economics}

Cost per token is the quotient of a cost per hour that is fixed once capacity is committed and a count of useful tokens per hour that depends on the model, the software and how full the system is kept. This chapter builds the last term of the token ledger, euro per million tokens, from the cost layers of an AI system: servers and network (**L1 Silicon**, **L2 Memory**, **L3 Interconnect**), the building (**L4 Facility**), power (**L5 Energy**), staff and the cost of capital. It applies the result to **W2 Prefill** and **W3 Decode** at stated latency limits; **W1 Train** enters only where utilisation has been measured. It tests T2, that the token ledger is the unit, and T5, that dependency has a price, here read as the price of optionality. It touches T3, through the gap between the accounting life and the economic life of chips and buildings, and T0, where the model shows which layer carries the cost. Figures are as of 4 December 2026.

*Research question: What share of the cost of a million tokens is set by capital recovery and utilisation rather than by electricity or list price, and what does it cost to keep the option to rent, move or stop?*

*Answer in brief: In the book's model capital recovery is about two thirds of the own cost of a token and electricity 6 to 8%, and utilisation and the life assumed for the hardware move the result most. A break-even utilisation of about 25% separates owning from pay-per-use rent, but it rests on estimated server prices and does not exist against committed rent. Rents differ by up to about five times between hyperscaler lists and neocloud markets and rose in 2026. Accounting lives are policies, and the evidence on economic life points both ways. Optionality has a measurable price in term discounts, but no sovereignty premium is documented. T2 is supported with stated limits; T5 is supported for term and open for sovereignty.*

![Diagram of the cost layers (accelerators, network, facility, power, staff, capital cost) feeding an hourly cost, the sourcing forms (own, colocate, cloud, neocloud) and the utilisation lever that turns the hourly cost into euro per million tokens](images/diagram_21_economics.png)

*Figure 21.1: The cost layers of an AI system, the sourcing forms and the utilisation lever that turns an hourly cost into euro per million tokens.*

## What the chapter does not claim

The model is arithmetic on stated inputs. It gives no price, quotation or forecast, and the research record holds no purchase price for an H200 or B200 server from a primary source. [GAP: a vendor quotation or primary document for an H200 or B200 server price; the record holds only E5 estimates for an H100 server and a GB200 NVL72 rack.] The chapter does not judge any company's accounting, does not state that any financing is unsound, and does not claim a sovereignty premium, because none is documented. Statements of law are organisational and architectural implications, not legal advice.

## What the series already established

Three earlier volumes treat the demand side of cost; their conclusions are the series' own, not evidence for outside facts. *AI Governance*, Chapter 16A ([2, Nordqvist, 2026](29_references.md#source-2)), notes that provisioned capacity billed whether used or not can cost more per token than on-demand use at low utilisation. *AI Operations*, Chapter 15 ([10, Nordqvist, 2026](29_references.md#source-10)), says a reservation priced at 60% of on-demand pays only above 60% use, and plans interactive pools at 60 to 70% of the load at which the 95th-percentile latency leaves its objective. *AI Solver*, Chapters 21 and 29 ([16, Nordqvist, 2026](29_references.md#source-16)), record that producers of results rarely disclose cost or hardware and that free public access is not a premise of any design. This chapter adds the supply-side cost of capacity and the function from utilisation to euro per million tokens.

## The cost layers and what the ledger holds

An AI system has six cost layers: servers and the network between them, the building with its power and cooling plant, metered energy, staff and support, and the capital that finances all of it. Table 21.1 sets out what published models say about the shares. The rows are not comparable, because each has its own boundary.

**Table 21.1: Cost-structure shares and their boundaries (as of 4 December 2026)**

| Source and scope | Shares | Boundary | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Epoch AI, 1 GW US hyperscale site, up-front capex of USD 37.9 billion | Servers 55.9%, facility 30.2%, network 13.0%, land and utility works 0.9% | Per GW of IT nameplate; GB200 NVL72 servers assumed; network is a residual | E5 | [2150, Michael & Cottier, 2026](29_references.md#source-2150) | Stylised model, not a measured site; shares are the author's arithmetic on Epoch's table |
| Epoch AI, same site, annualised cost of USD 8.5 billion a year | Servers USD 5 billion (60%); energy USD 594 million (7.0%, author's arithmetic) | IT over 5 years, facility over 14 years | E5 | [2150, Michael & Cottier, 2026](29_references.md#source-2150) | The page gives USD 12 billion and USD 13 billion for the 3-year case |
| Epoch AI, annual operating cost of USD 907 million | Energy 65.5%, maintenance 13.2%, labour 4.4% | 8.34 US cents per kWh, PUE 1.14, 71% power utilisation | E5 | [2150, Michael & Cottier, 2026](29_references.md#source-2150) | US prices; listed items sum to USD 903 million; no European staffing figure in the record |
| Cottier et al., amortised hardware plus energy of frontier training runs | Accelerator chips 44%, rest of server 29%, interconnect 17%, energy 9% | Excludes facility, staff and maintenance | E5 | [2141, Cottier et al., 2024](29_references.md#source-2141) | Models up to the GPT-4 and Gemini Ultra generation |
| Cottier et al., whole cost of model development | R&D staff 29 to 49%, hardware 47 to 64%, energy 2 to 6% | Includes staff, excludes facility | E5 | [2141, Cottier et al., 2024](29_references.md#source-2141) | Range depends on whether equity compensation is counted |
| Network share, four definitions | 13% (Epoch, residual), 17% (Cottier, amortised), 19% (Pilz et al., of acquisition), 23% (Cottier, overhead on hardware) | Each as its author defines it | E5 | [2150, Michael & Cottier, 2026](29_references.md#source-2150); [2141, Cottier et al., 2024](29_references.md#source-2141); [2152, Pilz et al., 2025](29_references.md#source-2152) | Do not mix |
| This chapter's model, own 8-GPU B200 server, per hour | Capital 68%, facility 16%, energy 6.7%, operations uplift 9% | Server, facility share and energy at the wall | E5 inputs | Table 21.2 | Illustrative; assumptions marked in Table 21.2 |

Three readings follow. Servers and their network are the largest block wherever included: 55.9% of up-front capex and 60% of annualised cost in Epoch's site ([2150, Michael & Cottier, 2026](29_references.md#source-2150); E5), and 90% of amortised hardware-plus-energy cost in Cottier et al. ([2141, Cottier et al., 2024](29_references.md#source-2141); E5). Energy is small: 7.0% of Epoch's annualised cost, 9% in Cottier et al., 6.7% in this chapter's model. Definitions diverge where evidence is thinnest: the network share runs from 13% to 23%.

Two inputs need a European anchor. Eurostat's second-half 2025 price for Swedish non-household consumers of 70 to 150 GWh a year (band IF, about 8 to 17 MW of continuous load) is EUR 0.0728 per kWh excluding taxes and levies and EUR 0.0917 including them; Germany's is EUR 0.1283 and EUR 0.1869 ([2145, Eurostat, 2026](29_references.md#source-2145); E2). A broker puts new capacity of 20 MW or more at up to EUR 145 per kW in the four largest continental markets without stating the period ([2149, CBRE, 2026](29_references.md#source-2149); E5). [GAP: a European colocation rent per kW per month with its period and whether power is inside it.] PUE averaged 1.54 in the Uptime survey of 2025, against the 1.14 Epoch assumes ([2147, Donnellan et al., 2025](29_references.md#source-2147); E5).

## Proposition 1: utilisation is several different numbers

Proposition 1 states that "utilisation" names at least four quantities, that they can differ by more than a factor of two in one cluster, and that a cost per token needs one defined.

**MFU** is the share of a chip's peak arithmetic rate, at the stated precision, that the model's arithmetic uses in training. Meta reported 38 to 43% in BF16 for Llama 3 405B on up to 16,000 H100 GPUs ([2140, Grattafiori et al., 2024](29_references.md#source-2140); E4), Google 46.2% for PaLM 540B on TPU v4 ([2155, Chowdhery et al., 2022](29_references.md#source-2155); E4), ByteDance 55.2% for a 175B model ([2154, Jiang et al., 2024](29_references.md#source-2154); E4), and CoreWeave estimates more than 50% on Hopper against 35 to 45% in public benchmarks ([2159, CoreWeave, 2025](29_references.md#source-2159); E4, vendor marketing). All are training by the operator that tuned the run, so they are upper bounds for a European organisation, and the record holds no MFU for decode.

**Effective training time** is the share of the clock spent on useful training. Meta reported more than 90% in a 54-day snapshot with 419 unexpected interruptions ([2140, Grattafiori et al., 2024](29_references.md#source-2140); E4); cost per useful operation scales with the product, about 0.9 times 0.41, or 0.37 of peak (the ledger's arithmetic).

**Driver "GPU utilisation"** is the share of time a kernel is running, not how much of the chip it uses. In two Shanghai AI Laboratory clusters the median driver figure was 97% and 99% while median SM activity was about 40%, a factor of 2.4 ([2156, Hu et al., 2024](29_references.md#source-2156); E4). In Alibaba's 2020 cluster the median task instance used 0.042 GPU of SM capacity ([2157, Weng et al., 2022](29_references.md#source-2157); E2, a 2020 mixed workload).

**Allocation** is how much hardware is reserved against the work that arrives. In Alibaba's model marketplace 17.7% of 30,000 GPUs served 1.35% of requests, and pooling cut the GPUs needed for a set of models from 1,192 to 213 ([2158, Xiang et al., 2025](29_references.md#source-2158); E4, the authors' own system), the only serving measure in the record. [GAP: a measured utilisation of a production decode fleet, other than this one.]

The model uses a fifth quantity, the **billable-hour utilisation u**: billable output tokens divided by the benchmark's tokens per second times the paid seconds. It folds idle hours, partial load, latency headroom and workload mismatch into one measured ratio, and a driver reading of 97% is compatible with a u of 30%. The anchor is the MLPerf Server scenario, where queries arrive at a Poisson rate for 600 seconds and the result is the highest rate that still meets the 99th-percentile first-token and per-token limits ([2182, MLCommons, 2026](29_references.md#source-2182); E2); u = 100% is therefore the saturation point. Read against the series' default (*AI Operations*, Chapter 15), 60% is within an interactive pool's range and 90% suits batch work; the reading is the book's.

## Proposition 2: capital recovery and utilisation set the cost of a token

Proposition 2 states that, for capacity the buyer owns or has committed to, cost per token is dominated by capital recovery and by the share of paid hours that carry tokens, and that electricity is second-order. The test is a model whose every input is a graded ledger value or a marked assumption, so that a reader can substitute a quotation.

### The model and its inputs

The cost per hour is capital recovery, plus a facility charge on provisioned power, plus energy at the wall, scaled by an operations uplift, and it is paid whether or not tokens flow. Capital recovery is the dollar price over the euro-dollar rate, times the capital recovery factor CRF(n, r) = r / (1 - (1 + r)^-n), over 8,760 hours. The cost per million tokens is the hourly cost divided by u times the million tokens the anchor produces in an hour. Table 21.2 gives the inputs and their status.

**Table 21.2: Inputs of the model and their status (as of 4 December 2026)**

| Input | Value | Status | Source | Limitation |
|---|---|---|---|---|
| Throughput anchors, MLPerf Server, per 8-GPU system | Llama 2 70B: H200 fp8 34,029.4 tokens/s (v5.1), B200 fp4 99,123 (v5.1); Llama 3.1 405B: B200 1,240.42; gpt-oss-120b: B200 90,204.7 (v6.1) | Ledger, E1 | [2181, MLCommons, 2025](29_references.md#source-2181); [2180, MLCommons, 2026](29_references.md#source-2180) | Per system; fp4 against fp8 is not like for like; H200 anchors are from v5.1 because v6.1 has no H200 row |
| Server power at load, B200 | 10.437 kW mean at the wall | Ledger, E1 derived | [2181, MLCommons, 2025](29_references.md#source-2181) | Power from a Lenovo run at 99,203.9 tokens/s, throughput from NVIDIA's at 99,123: different systems, 0.08% apart |
| Provisioned power | 14.3 kW (DGX B200 maximum), 1.37 times load | Ledger, E3 | [2190, NVIDIA, 2026](29_references.md#source-2190) | Factor applied to the H200 by assumption |
| H200 server power | 7.0 kW | Assumption | [2187, NVIDIA, 2026](29_references.md#source-2187); [2188, NVIDIA, 2026](29_references.md#source-2188) | 8 x 700 W TDP (E3) x 1.25; no H100 or H200 power log in the record |
| Server price | H100-class USD 250,000; H200 the same; B200 USD 400,000 | Ledger E5, then assumptions | [2151, Patel & Nishball, 2025](29_references.md#source-2151) | H200 equal to H100 and B200 at 1.6 times are assumptions; E5 estimate at hyperscaler volume, not a European quotation |
| Facility | Capex USD 11,433 per kW of IT; opex USD 309 per kW-year; 14 years | Ledger, E5 | [2150, Michael & Cottier, 2026](29_references.md#source-2150) | US taxes in opex; one cost of capital for IT and facility, where Epoch's two recovery factors imply about 6.4% and 9.2% |
| Electricity | EUR 0.0728 per kWh, Sweden, band IF, excluding taxes, 2025-S2 | Ledger, E2 | [2145, Eurostat, 2026](29_references.md#source-2145) | Applies to 8 to 17 MW sites, about 590 to 1,260 B200 servers |
| Rent per GPU-hour | H200 USD 5.40 on-demand, 3.76 index; B200 USD 8.50, 7.64 | Ledger, E3 and E5 | [2130, Nebius, 2026](29_references.md#source-2130); [2119, Silicon Data, 2026](29_references.md#source-2119) | A neocloud list and an analyst index; other offers in Table 21.5 |
| Life, cost of capital, PUE, operations uplift, euro-dollar rate | 5 years, 8%, 1.3, 10%, USD 1.15 per EUR | Assumptions | none | The rate is illustrative, not an ECB reference rate. [GAP: ECB reference rate for the date of the price lists.] |

### A worked cell

Take the Llama 2 70B anchor on an 8-GPU B200 server, owned and colocated, at u = 60%. The capital recovery factor for 5 years at 8% is 0.08 / (1 - 1.08^-5) = 0.08 / 0.319417 = 0.2505. Capital is USD 400,000 / 1.15 = EUR 347,826, times 0.2505, divided by 8,760 h: EUR 9.945 an hour. The facility charge is USD 11,433 x CRF(14 years, 8%) of 0.1213, plus USD 309, which is USD 1,695.8 per kW-year or EUR 1,474.6; times 14.3 kW provisioned, divided by 8,760 h: EUR 2.407 an hour. Energy is 10.437 kW x 1.3 x EUR 0.0728 = EUR 0.988 an hour. The sum is EUR 13.340, and the 10% uplift makes EUR 14.674 an hour. At 99,123 tokens/s the system produces 99,123 x 3,600 = 356.8 million tokens an hour, and 60% of that is 214.1 million. EUR 14.674 / 214.1 = **EUR 0.0685 per million output tokens**. For the H200 against Nebius on-demand rent, EUR 9.342 an hour against 8 x USD 5.40 / 1.15 = EUR 37.57 gives u* = 24.9%.

The short model that prints these cells follows. Appendix A holds the full model, its tables and its limits.

```python
# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [21x-nn] = ledger row; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
FX, WACC, LIFE, PUE, OPS = 1.15, 0.08, 5, 1.3, 0.10   # all A: USD per EUR, cost of capital, life (y), PUE, ops uplift
KWH = 0.0728                  # EUR/kWh, Sweden band IF excl. taxes, H2 2025 [21H-26]
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)          # capital recovery factor
FAC = 11433 * crf(14) + 309   # USD per kW-year: facility capex [21H-10], 14 y [21H-12], opex ex energy [21H-11]
PROV = 14.3 / 10.437          # provisioned kW per loaded kW: DGX B200 max [21K-17] / measured wall [21K-14]
HW = {"H200": (250e3, 7.0), "B200": (400e3, 10.437)}   # USD per 8-GPU server, kW at load
# H200: A = H100 server [21H-18]; kW = 8 x 700 W [21K-16] x 1.25 (A). B200: A = 1.6 x H100 [21H-18]; kW [21K-14]
RENT = {"H200": (5.40, 3.76), "B200": (8.50, 7.64)}    # USD per GPU-h: on-demand [21G-22], market index [21G-25]
ANCHORS = [("Llama2-70B  H200 fp8", "H200", 34029.4),  # MLPerf Server tokens/s per 8-GPU system [21K-03]
           ("Llama2-70B  B200 fp4", "B200", 99123.0),  # [21K-04]
           ("Llama3.1-405B B200 fp4", "B200", 1240.42),  # [21K-08]
           ("gpt-oss-120b B200 fp4", "B200", 90204.7)]  # [21K-10]

def own_hour(hw):             # EUR per server-hour, paid whether used or not
    capex, kw = HW[hw]
    cap = capex / FX * crf(LIFE) / 8760
    fac = kw * PROV * FAC / FX / 8760
    return (cap + fac + kw * PUE * KWH) * (1 + OPS)

print("EUR per million output tokens; u = billable tokens / (anchor tokens/s x paid seconds)")
print(f"{'anchor':24}{'own/h':>6}{'u*':>5} | own u=30/60/90 | committed-rent | on-demand rent")
for name, hw, tps in ANCHORS:
    mt, h = tps * 3.6e-3, own_hour(hw)            # million tokens per hour at u = 1
    od = 8 * RENT[hw][0] / FX / mt                # on-demand: pay only for hours used
    res = [8 * RENT[hw][1] / FX / (u * mt) for u in (.3, .6, .9)]   # committed: pay all hours
    own = [h / (u * mt) for u in (.3, .6, .9)]
    print(f"{name:24}{h:6.2f}{h / (8 * RENT[hw][0] / FX):5.0%} | " + "/".join(f"{x:.3g}" for x in own)
          + " | " + "/".join(f"{x:.3g}" for x in res) + f" | {od:.3g}")
```

The bracketed codes in the comments are the evidence rows behind each input; Table 21.2 names the sources.

### What the model gives

**Table 21.3: Model results, EUR per million output tokens (illustrative; inputs in Table 21.2)**

| Anchor | Own, EUR per hour | Break-even u* against on-demand | Own at u = 30 / 60 / 90% | Committed rent at u = 30 / 60 / 90% | On-demand rent, any u |
|---|---|---|---|---|---|
| Llama 2 70B, 8x H200 fp8 | 9.34 | 25% | 0.254 / 0.127 / 0.0847 | 0.712 / 0.356 / 0.237 | 0.307 |
| Llama 2 70B, 8x B200 fp4 | 14.67 | 25% | 0.137 / 0.0685 / 0.0457 | 0.496 / 0.248 / 0.165 | 0.166 |
| Llama 3.1 405B, 8x B200 fp4 | 14.67 | 25% | 11.0 / 5.48 / 3.65 | 39.7 / 19.8 / 13.2 | 13.2 |
| gpt-oss-120b, 8x B200 fp4 | 14.67 | 25% | 0.151 / 0.0753 / 0.0502 | 0.546 / 0.273 / 0.182 | 0.182 |

The committed column pays every hour at the Silicon Data index (USD 3.76 and 7.64), so it scales with 1/u as the own cost does. The on-demand column pays only for hours used, at the Nebius list, which assumes instances can be released at no cost and are available when wanted. Owning is cheaper than on-demand above u*, the own cost per hour divided by the on-demand cost per hour.

Two results follow. Capital is the largest block of the own cost: 68% for the B200 server and about 65 to 75% across lives of 3 to 6 years. And there is no break-even against committed rent: both sides scale with 1/u, so the comparison is the ratio of own to rent per GPU-hour, 0.28 for the B200 and 0.36 for the H200 at any u, and a committed renter pays about 3.6 times the owner's cost per token. The model omits staff beyond the 10% uplift, software licences, lead time, financing, insurance, data transfer and residual value (set to zero), so it also reports the multiple of the assumed capital cost at which owning equals rent: 2.9 times against on-demand rent at u = 60%, 3.5 times (H200) and 4.5 times (B200) against committed rent, and only 1.28 times at u = 30%.

**Table 21.4: Sensitivity of the own cost per token (8x B200, Llama 2 70B, u = 60%, base EUR 0.0685; ranges chosen by the book, partly assumed)**

| Rank | Input and range | Cost at the two ends, EUR per million tokens | Swing against base | Elasticity |
|---|---|---|---|---|
| 1 | Utilisation u, 30% to 90% | 0.137 and 0.0457 | 133% | -1.00 |
| 2 | Life, 3 to 6 years | 0.0966 and 0.0616 | 51% | -0.61 |
| 3 | Realised tokens/s, -20% to +20% (assumed) | 0.0857 and 0.0571 | 42% | -1.00 |
| 4 | Server capex, -25% to +25% (assumed) | 0.0558 and 0.0813 | 37% | +0.75 |
| 5 | Cost of capital, 4% to 12% | 0.061 and 0.0765 | 23% | +0.23 |
| 6 | Operations uplift, 0% to 20% (assumed) | 0.0623 and 0.0748 | 18% | +0.09 |
| 7 | Euro-dollar rate, 1.05 to 1.25 | 0.0746 and 0.0635 | 16% | -0.93 |
| 8 | Facility cost, half to colocation rent (CBRE read as monthly, assumed) | 0.0624 and 0.0708 | 12% | +0.18 |
| 9 | Electricity, Sweden excluding taxes to Germany including taxes | 0.0685 and 0.0765 | 12% | +0.07 |
| 10 | PUE, 1.14 to 1.54 | 0.0679 and 0.0695 | 2% | +0.07 |

The ranking supports the proposition with two qualifications. Utilisation leads and electricity price and PUE are last, but the swing depends on the range chosen; the range-free elasticities agree that capital terms (price, life, exchange rate) outweigh energy. And between u = 60% and 90% the swing is 33%, smaller than the 51% for the life taken, so "utilisation dominates" holds over a wide range of u and not a narrow one. Epoch's sensitivity agrees: a 3-year life lifts its annual cost from USD 8.5 billion to about USD 12 to 13 billion ([2150, Michael & Cottier, 2026](29_references.md#source-2150); E5). Sweden against Germany shows how small: the German price excluding taxes is 1.76 times the Swedish, yet the cost per token rises only 5.7%, to EUR 0.0724, and 11.7%, to 0.0765, with German taxes included ([2145, Eurostat, 2026](29_references.md#source-2145); E2 inputs, model output E5).

Three results do not show in the table. *Software moves the anchor more than silicon.* The same 8x B200 system measured 18,592 tokens/s on DeepSeek-R1 in MLPerf v5.1 and 56,121 in v6.1, which cuts the cost per token to a third (EUR 0.365 to 0.121 at u = 60%); on Llama 2 70B it moved 3% ([2181, MLCommons, 2025](29_references.md#source-2181); [2180, MLCommons, 2026](29_references.md#source-2180); E1). A ledger entry must name the round and the stack. *Price is not cost.* For gpt-oss-120b on the B200 the owned cost is USD 0.173, 0.087 and 0.058 per million output tokens at u = 30, 60 and 90%, against hosted list output prices of USD 0.60 at Together AI and Fireworks AI and USD 0.17 at DeepInfra ([2192, Together AI, 2026](29_references.md#source-2192); [2193, Fireworks AI, 2026](29_references.md#source-2193); [2194, DeepInfra, 2026](29_references.md#source-2194); E3). Owning matches USD 0.60 at u = 8.7% and USD 0.17 at u = 30.6%. A hosted price below a committed renter's modelled cost does not show a subsidy; the provider's utilisation, throughput, caching or margin may differ from the model's. *Reasoning tokens are billed as output* ([2195, OpenAI, 2026](29_references.md#source-2195); [2196, Anthropic, 2026](29_references.md#source-2196); E3), and neither provider says how many are emitted. If a request emits r reasoning tokens per visible token (illustrative r = 2, 5, 10), a visible token costs 3, 6 or 11 times a billed output token: for DeepSeek-R1 on the B200 at u = 60%, EUR 0.121 becomes 0.363, 0.726 or 1.33, a sensitivity and not a forecast.

Four limits bear on how far to read the numbers: the B200 anchor combines throughput and power from two submitters, and fp4 results sit beside fp8; server prices are E5 estimates at hyperscaler volume; the model counts output tokens only, so a long-input workload loads **W2 Prefill** harder than the benchmark does; and the benchmark is the best a vendor stack achieved in a closed division, not what a customer gets. The proposition is supported as a statement about structure; the numbers are illustrations to be replaced by quotations.

## Proposition 3: own against rent has a break-even, and it depends on form, term and who bears idle time

Proposition 3 states that a break-even utilisation exists and is low against on-demand lists, that the comparison turns on sourcing form, term and the party that bears idle hours, and that prices for the same accelerator differ by a factor of several.

**Table 21.5: Price per accelerator-hour by sourcing form (retrieved 4 December 2026; USD unless stated)**

| Form and provider | Accelerator and per accelerator-hour | Term | What is included | Grade | Source |
|---|---|---|---|---|---|
| Hyperscaler on-demand, AWS p5, us-east-1 | H100 6.88 (55.04 per 8-GPU instance-hour); Stockholm 7.36 | None | Instance only; storage, transfer, support and tax extra | E3 | [2121, Amazon Web Services, 2026](29_references.md#source-2121) |
| Hyperscaler on-demand, Azure ND H100 v5 | East US 12.29; Sweden Central 15.98 (list unchanged since 1 December 2023) | None | Instance; retail list | E3 | [2123, Microsoft, 2026](29_references.md#source-2123) |
| Hyperscaler on-demand, Google a3-highgpu-8g | H100 11.06 (region presumed us-central1) | None | GPUs, vCPU, memory and local SSD bundled | E3 | [2126, Google Cloud, 2026](29_references.md#source-2126) |
| Hyperscaler committed | AWS p5 3-year all upfront 2.59; Azure H100 East US 1-year 7.87, 3-year 5.40, 5-year 4.92; Google a3-highgpu 3-year 4.86 | 1 to 5 years | As above; prepayment on some | E3 | [2121, Amazon Web Services, 2026](29_references.md#source-2121); [2123, Microsoft, 2026](29_references.md#source-2123); [2126, Google Cloud, 2026](29_references.md#source-2126) |
| Hyperscaler fixed period, AWS Capacity Blocks | p5 H100 5.97; p5en H200 7.90; p6-b200 B200 14.21 | Reserved block | Reservation fee; operating-system fee separate | E3 | [2122, Amazon Web Services, 2026](29_references.md#source-2122) |
| Neocloud on-demand, CoreWeave | H100 8.07; H200 8.14; B200 14.38 | None; committed up to 60% lower, prices not public | 8-GPU node with 128 vCPUs and 2,048 GB | E3 | [2128, CoreWeave, 2026](29_references.md#source-2128) |
| Neocloud on-demand, Nebius | H100 4.50; H200 5.40; B200 8.50; preemptible from 0.79 | None | Per GPU; egress free | E3 | [2130, Nebius, 2026](29_references.md#source-2130) |
| Neocloud on-demand, Lambda | H100 4.59; B200 7.69 (8-GPU) | None | Tax extra | E3 | [2129, Lambda, 2026](29_references.md#source-2129) |
| European provider, OVHcloud and Scaleway (EUR) | OVHcloud H100 EUR 2.80, H200 EUR 5.25; Scaleway H100 EUR 3.17 | None | OVHcloud excluding VAT; Scaleway's tax treatment not stated | E3 | [2131, OVHcloud, 2026](29_references.md#source-2131); [2132, Scaleway, 2026](29_references.md#source-2132) |
| Neocloud index, Silicon Data (SDH100RT) | H100 3.19 on 4 December 2026; H200 3.76; B200 7.64 | Standardised to a common contract | Basis-adjusted index, not a transaction record | E5 | [2119, Silicon Data, 2026](29_references.md#source-2119) |
| SemiAnalysis, H100 one-year contract | 1.70 in October 2025; 2.35 in March 2026 | 1 year | Survey of more than 100 participants, 25th to 75th percentile | E5 | [2115, Nishball, 2026](29_references.md#source-2115) |
| This chapter's model, own and colocated (EUR) | H200 1.17; B200 1.83; GB200 NVL72 1.96 (USD 1.34, 2.11, 2.25) | 5-year life | Not a price: modelled cost at 100% of paid hours | E5 inputs | Table 21.2 |

Lists are not transaction prices, and nodes differ in vCPUs, memory and fabric.

**The spread is a factor of several.** For the H100 the on-demand lists run from USD 4.50 (Nebius) to USD 15.98 (Azure Sweden Central), and the neocloud index reads USD 3.19, so the Azure list is about five times the index. Silicon Data's tiers say the same: about USD 7.4 for hyperscalers and USD 2.47 to 2.76 for neoclouds in April and May 2026 ([9015, Silicon Data, 2026](29_references.md#source-9015); E5).

**The trend turned in 2026.** Every H100 series in the record fell to late 2025 and rose after it, under different definitions. SemiAnalysis's hyperscale-weighted composite fell from USD 6.62 in the second half of 2023 to 2.80 in March 2026 ([2136, SemiAnalysis, 2026](29_references.md#source-2136); E5). Its one-year contract index bottomed at USD 1.70 in October 2025 and reached USD 2.35 in March 2026, up 38%, with on-demand capacity "sold out across all GPU types" ([2115, Nishball, 2026](29_references.md#source-2115); E5). Silicon Data's neocloud index rose 57% in the year to USD 3.08 on 29 November 2026, against a November 2025 forward curve that had put it at USD 1.58 ([2134, Silicon Data, 2026](29_references.md#source-2134); E5, the vendor on its own curve). AWS had cut on-demand prices on 1 June 2025, by up to 45% for P5 ([2120, Amazon Web Services, 2025](29_references.md#source-2120); E3), while Azure's H100 list stayed at its 2023 level.

**The break-even.** At the model's inputs u* is 25% against Nebius on-demand, 22% against OVHcloud's H200, 16% to 17% against the AWS p5en lists, and 10% against Azure Sweden Central's H200; the GB200 NVL72 rack breaks even at 16% against CoreWeave. Three conditions limit it. The buyer must reach the scale at which the inputs apply (590 to 1,260 B200 servers for the power price used), and on-demand capacity must exist when wanted, which the survey above found it did not. And against committed rent there is no u*: the choice is who bears the idle hours, which a committed renter does as an owner does, without an owner's control. Between rent forms the series' rule applies: a reserved price at a fraction c of on-demand pays above u = c, so Azure's three-year H100 price at 43.9% of list needs 44% use ([10, Nordqvist, 2026](29_references.md#source-10); [2123, Microsoft, 2026](29_references.md#source-2123)).

## Proposition 4: the accounting life and the economic life differ, and both can be wrong

Proposition 4 states that a depreciation life is an estimate, reviewed at least annually where IAS 16.51 applies ([2114, IFRS Foundation, 2026](29_references.md#source-2114); E2), that disclosed lives differ, and that the evidence on economic life supports both "too slow" and "too fast". Table 21.6 records practice as filed. It is not a ranking, and the effects are not netted: they are on different bases and years.

**Table 21.6: Server and network depreciation practice as filed (filings 2023 to 2026; all E2)**

| Company and life in latest filing | Change | Effect as the company quantifies it | Source | Limitation |
|---|---|---|---|---|
| Alphabet: servers and network "generally" 6 years | January 2023: servers 4 to 6 years, certain network 5 to 6 | 2023 depreciation USD 3.9 billion lower; net income USD 3.0 billion higher | [2101, Alphabet, 2026](29_references.md#source-2101); [2102, Alphabet, 2024](29_references.md#source-2102) | No operating-income figure filed; base is carrying value at 31 December 2022 plus 2023 additions |
| Microsoft: servers and network 2 to 6 years | 1 July 2022: 4 to 6 | FY2023 operating income USD 3.7 billion higher; net income USD 3.0 billion higher | [2103, Microsoft, 2026](29_references.md#source-2103); [2104, Microsoft, 2023](29_references.md#source-2104) | The filing does not say which assets sit at which end of the range |
| Oracle: servers and networking 6 years | 1 June 2024: 5 to 6 (4 to 5 in FY2023) | FY2025 operating expenses USD 733 million lower; FY2023 change USD 434 million lower | [2109, Oracle, 2026](29_references.md#source-2109); [2110, Oracle, 2025](29_references.md#source-2110) | Base is carrying value at 31 May 2024 |
| Amazon: 5 to 6 years | 1 January 2024: servers 5 to 6; 1 January 2025: a subset 6 to 5 | 2024 D&A USD 3.2 billion lower; 2025 D&A USD 1.4 billion higher, net income USD 1.0 billion lower, mainly AWS | [2105, Amazon, 2026](29_references.md#source-2105); [2106, Amazon, 2025](29_references.md#source-2106) | The subset's size is not stated; different bases and years; USD 920 million of accelerated depreciation for early retirements in Q4 2024 |
| Meta: servers and network 5 to 5.5 years | 1 January 2025: most to 5.5 | 2025 depreciation USD 2.92 billion lower; net income USD 2.59 billion higher | [2107, Meta, 2026](29_references.md#source-2107) | Assets in service at 31 December 2024 only; the full-year effect is larger |
| CoreWeave: technology equipment 6 years | 1 January 2023: 5 to 6 | 2023 total expenses USD 20 million lower | [2111, CoreWeave, 2026](29_references.md#source-2111) | Small fleet in 2023; GPUs not broken out |
| Nebius: GPUs 4 years, 5 from 2026 | January 2026: 4 to 5, prospective | About USD 167.6 million lower depreciation expected for 2026 | [2113, Nebius, 2026](29_references.md#source-2113) | The filing says "is considering"; a forecast; US GAAP |
| OVHcloud: servers 5 years (IFRS) | None found | Not applicable | [2118, OVHcloud, 2025](29_references.md#source-2118) | A general cloud provider; GPUs not broken out |

Seven of these filers extended a server life, and one of them, Amazon, then shortened a subset. On the author's arithmetic the extensions cut the charge for the year by roughly 16 to 25% of what it would otherwise have been on each filer's stated base; the bases differ and the figures are not additive. Depreciation is rising fast whatever the life: Microsoft's from USD 22.0 billion to 34.3 billion in FY2026, Oracle's from 3.9 to 7.6 billion ([2103, Microsoft, 2026](29_references.md#source-2103); [2109, Oracle, 2026](29_references.md#source-2109); E2). Buildings are written off far more slowly than servers, over 25 to 30 years at Meta against 5 to 5.5 ([2107, Meta, 2026](29_references.md#source-2107); E2), which is T3 as an accounting fact. The filings state policy; none states an economic life.

**The case that books depreciate too slowly.** Amazon shortened a subset from six years to five because of "the increased pace of technology development, particularly in the area of artificial intelligence and machine learning" ([2105, Amazon, 2026](29_references.md#source-2105); E2), and booked about USD 920 million of accelerated depreciation for servers retired early ([2106, Amazon, 2025](29_references.md#source-2106); E2): its books and its operations had separated. Epoch found the median time from a chip's release to its last use in a frontier training run was 3.9 years for chips from the V100 on ([2117, Emberson et al., 2025](29_references.md#source-2117); E5). A 3-year life instead of 5 raises the model's cost per token 1.41 times. IAS 16.56 lists technical or commercial obsolescence as a factor ([2114, IFRS Foundation, 2026](29_references.md#source-2114); E2), and a private individual's petition of 7 July 2026 asked the US Securities and Exchange Commission for a one-year sensitivity ([9020, SEC, 2026](29_references.md#source-9020); E5). An investor's estimate of USD 176 billion of understated depreciation in 2026 to 2028, reported by Fortune, is an allegation at second hand ([9019, Fortune, 2025](29_references.md#source-9019); E5); the chapter does not adopt it.

**The case that books depreciate too fast, or about right.** CoreWeave said on 10 November 2026 that Ampere and Hopper pricing rose 30 to 50% quarter on quarter in Q3 and stood above original contract prices, and that it had signed an A100 contract into 2029 for a SKU introduced in 2020 ([2112, CoreWeave, 2026](29_references.md#source-2112); [9017, CoreWeave, 2026](29_references.md#source-9017); E4, a lessor's statements on its calls). SemiAnalysis reports H100 contracts renewed at the rate signed two to three years earlier, and that its expected fall in Hopper prices as Blackwell ramped did not happen ([2115, Nishball, 2026](29_references.md#source-2115); E5). Epoch's measure is use in frontier training, not service life, and its authors call it "a weak upper bound" ([2117, Emberson et al., 2025](29_references.md#source-2117)). Both can hold at once: a GPU can leave frontier training at three to four years and be re-let for inference for years after.

**What the evidence settles.** Little. The CoreWeave statements describe a supply-constrained quarter, and its own filing names the useful life of its GPUs and any "inability to redeploy components" past their contracted life as a risk; committed contracts average about five years against a six-year book life ([2111, CoreWeave, 2026](29_references.md#source-2111); E2). Whether Hopper rents hold when Rubin-class systems ship in volume is *speculation*: NVIDIA says Vera Rubin shipments began in August 2026 ([2153, NVIDIA, 2026](29_references.md#source-2153); E4), and the record holds no case of a Hopper price fall under a new generation in this period. A ledger entry therefore states the life used and the range tried.

## Proposition 5: financing concentrates risk in the supplier, and the filings state it without a verdict

Proposition 5 states that rented capacity rests on a financing structure whose risk sits in secured debt, leases not yet commenced and links between vendors and customers, and that the filings record these in ways that cannot be summed. The figures below have different scopes, dates and fiscal calendars and are not added.

**Secured debt.** CoreWeave reported recourse debt of USD 41,600 million and non-recourse debt of USD 5,273 million at 30 September 2026, against USD 20,726 million and USD 647 million at 31 December 2025, with effective rates of 9% to 15% on its recourse delayed-draw facilities. The DDTL 5.0 facility is sized by a percentage "based upon the depreciable cost of graphics processing unit servers" and secured by pledges over the borrowers' equity and substantially all their assets; the filing states no loan-to-value and no residual-value assumption. Net interest expense was USD 846 million in the quarter against revenue of USD 3,661 million ([2138, CoreWeave, 2026](29_references.md#source-2138); E2). Remaining performance obligations were USD 132.3 billion, 36% within 24 months, and two unnamed customers were 24% and 30% of the quarter's revenue; Microsoft had been about 67% in 2025 ([2138, CoreWeave, 2026](29_references.md#source-2138); [2111, CoreWeave, 2026](29_references.md#source-2111); E2). RPO is contracted revenue, not delivered capacity or margin.

**Leases not yet commenced.** As filed, undiscounted, and commitments for buildings and power rather than accelerators: Oracle USD 288 billion at 31 August 2026 ([2161, Oracle, 2026](29_references.md#source-2161)); Microsoft USD 364.6 billion at 30 September 2026, some conditional ([2164, Microsoft, 2026](29_references.md#source-2164)); Meta USD 355.73 billion ([2108, Meta, 2026](29_references.md#source-2108)); Alphabet USD 130.5 billion ([2165, Alphabet, 2026](29_references.md#source-2165)); Amazon USD 164.9 billion ([2166, Amazon, 2026](29_references.md#source-2166)); all E2. Meta also guarantees residual value on two data-centre ventures it part-owns, with a maximum exposure of USD 41.5 billion and no liability recorded because payment is not probable ([2108, Meta, 2026](29_references.md#source-2108); E2); "maximum" is a cap, not an expected loss.

**Vendors and customers.** NVIDIA's filing records equity investments of USD 99 billion and commitments of USD 25 billion at 26 July 2026; "AI cloud agreements" of USD 36 billion, under which AI clouds buy NVIDIA infrastructure and NVIDIA commits to cloud services that the clouds "can unilaterally stop providing"; and guarantees capped at USD 105 billion for leases on behalf of an OpenAI affiliate ([2167, NVIDIA, 2026](29_references.md#source-2167); E2). It bought about 23 million CoreWeave shares for USD 2.0 billion in January 2026 ([2138, CoreWeave, 2026](29_references.md#source-2138); E2), and Microsoft holds about 24% of OpenAI on the equity method ([2164, Microsoft, 2026](29_references.md#source-2164); E2). Analysts have called such flows "circular", as Reuters reported ([9026, Reuters, 2025](29_references.md#source-9026); E5): a characterisation, not a finding, which the filings do not use and this chapter does not test.

**Power and counterparty.** Nscale's registration statement records that a Microsoft statement of work worth USD 3.22 billion was terminated after the local power provider withdrew the connection date for its Loughton site, and that it had no binding financing commitments for services agreements worth up to USD 44.6 billion ([2170, Nscale, 2026](29_references.md#source-2170); E2, an unsettled registration statement). It is the one documented cancellation of contracted compute for want of power in the record. The record holds no verified foreclosure of GPU-backed debt or operator insolvency.

A buyer's exposure is to the supplier's ability to build, finance and energise. The filings do not show that the ability is lacking; they show a dependence, with customer concentration beside it. For a buyer under DORA the series records concentration risk, exit strategy and a register as the duties (*AI Solver*, Chapter 29); Chapter 22 treats the instruments.

## Proposition 6: optionality has a price, and it can be read from lists

Proposition 6 states that the option to release hours, to change supplier or to hold data in a region is bought, that its price can be read from lists as a ratio, and that the model gives it a second reading: the utilisation at which rent equals owning.

The price of releasing hours is the ratio of on-demand to committed rent. For the H100, AWS p5 on-demand is 2.66 times the three-year all-upfront price, Azure East US is 2.28 times the three-year price and 1.56 times the one-year price, and Google's committed discounts are 30 to 31% for one year and 56% for three ([2121, Amazon Web Services, 2026](29_references.md#source-2121); [2123, Microsoft, 2026](29_references.md#source-2123); [2126, Google Cloud, 2026](29_references.md#source-2126); E3). In the neocloud market the ratio is smaller: Nebius's on-demand B200 at USD 8.50 against Silicon Data's contract-adjusted 7.64 is 1.11, and 1.44 for the H200. The discount for committing also moves: the 36-month H100 rate was 7% below spot at the end of November 2026, where a year earlier it was 22% below ([2134, Silicon Data, 2026](29_references.md#source-2134); E5), so in that month flexibility cost about 7% over a three-year commitment.

Term lock-in has a supplier side: CoreWeave's contracts are take-or-pay over about five years ([2111, CoreWeave, 2026](29_references.md#source-2111); E2), so a commitment of that length runs through at least one generation turn, the T3 gap again. Nebius states free network egress and CoreWeave lists storage without egress fees ([2130, Nebius, 2026](29_references.md#source-2130); [2128, CoreWeave, 2026](29_references.md#source-2128); E3); the egress prices of the three hyperscalers were not retrieved.

Location and sovereignty are documented only as region differences. AWS Stockholm on-demand is 7.0% above us-east-1 for p5 and 25.7% for p6-b200; Azure Sweden Central is 30% above East US for the H100 size; Google's TPUs are 10% dearer in European regions ([2121, Amazon Web Services, 2026](29_references.md#source-2121); [2123, Microsoft, 2026](29_references.md#source-2123); [2127, Google Cloud, 2026](29_references.md#source-2127); E3, percentages the author's arithmetic). European specialist lists sit near the neocloud index: OVHcloud's H100 at EUR 2.80 and Scaleway's at EUR 3.17 are about USD 3.2 and 3.6 at the illustrative rate, against USD 3.19 ([2131, OVHcloud, 2026](29_references.md#source-2131); [2132, Scaleway, 2026](29_references.md#source-2132); [2119, Silicon Data, 2026](29_references.md#source-2119); E3 and E5). No provider states a sovereign-cloud premium, and the 3.5 times of Azure Sweden Central over Nebius bundles region, service, brand and support in a way the lists cannot split.

The model prices optionality in two more ways: as u*, below which the option to rent is worth more than the asset, and as the capex multiple, which says how wrong the purchase estimate may be before the answer flips.

## Proposition 7: in Europe procurement rules set the method, and public funding is a ceiling, not a price

Proposition 7 states that a European public buyer's cost per token is constrained by procurement law and funding rules more than by price lists, and that the record on sovereignty and State aid is narrow.

**Procurement.** Directive 2014/24/EU, consolidated at 1 January 2026, sets thresholds for supply and service contracts of EUR 140,000 for central government authorities and EUR 216,000 for sub-central ones, net of VAT, for 2026 and 2027 under Delegated Regulation (EU) 2025/2152 ([2171, European Union, 2014](29_references.md#source-2171); [9028, European Commission, 2025](29_references.md#source-9028); E2). Article 42(4) bars specifications that refer to a make, source or origin with the effect of favouring or eliminating products unless justified by the subject matter, and Article 42(3)(a) allows performance requirements, which is what a ledger target is. Article 67(2) awards on price or cost using a cost-effectiveness approach such as life-cycle costing under Article 68, which lists acquisition, use (energy and other resources), maintenance and end-of-life costs and requires the documents to state data and method. The Directive prescribes no depreciation life, discount rate or utilisation: those are the authority's disclosed method, and Table 21.2 lists the inputs to state. Lag (2016:1145) om offentlig upphandling, 16 kap. 1 §, requires award to the most economically advantageous tender, and 19 a kap. 2 § allows direct award below SEK 700,000 ([2172, Sveriges riksdag, 2016](29_references.md#source-2172); E2). The Commission's proposal of 9 September 2026 for a Public Procurement Act would make best price-quality ratio the standard; it is *expected* at most, being a proposal in the legislative procedure, and the Directive stays in force until a regulation is adopted ([9022, European Commission, 2026](29_references.md#source-9022); E4).

**Sovereignty.** The Commission's Cloud Sovereignty Framework, version 1.2.1 of October 2025, defines assurance levels SEAL-0 to SEAL-4; the SEAL is a minimum, a sovereignty score enters the quality score, supply chain weighs 20% and technology 15%, and a factor in the latter is EU independence in processors, accelerators and software ([2173, European Commission, 2025](29_references.md#source-2173); E2, an instrument for one tender, not legislation). The April 2026 award of four contracts for up to EUR 180 million over six years required SEAL-2 and four consortia reached SEAL-3 ([2174, European Commission, 2026](29_references.md#source-2174); E4); the services are managed cloud, not GPU rental, and no price premium is published. That non-EU accelerators would score lower is the author's inference. Sweden's procurement agency advised against making a European-added-value criterion mandatory in the Cloud and AI Development Act proposal, stating that it could raise prices in the short term, which is its view and not a measurement ([2179, European Commission, 2026](29_references.md#source-2179); [9025, Upphandlingsmyndigheten, 2026](29_references.md#source-9025); E2).

**Public funding.** Under Regulation (EU) 2024/1732 the Union contribution covers up to 50% of acquisition and up to 50% of operating costs of AI factories, and ownership may pass to the host after five years against the residual value ([2175, Council of the European Union, 2024](29_references.md#source-2175); E2); under Regulation (EU) 2026/150 it covers up to 17% of capital expenditure on the computing infrastructure of an AI gigafactory, at least matched by participating states ([2176, Council of the European Union, 2026](29_references.md#source-2176); E2). These are ceilings. Mimer in Linköping has a total budget of EUR 29.76 million, half from EuroHPC and half from the Swedish Research Council, with a contract signed on 21 April 2026 ([2143, EuroHPC JU, 2026](29_references.md#source-2143); E2); its dedicated Swedish AI Factory system is *expected* in 2027 on the programme's own label ([9001, EuroHPC JU, 2026](29_references.md#source-9001); E2). None of the budget pages states a GPU count, so no price per accelerator follows. The gigafactory call draws the bulk of its funds from the 2028 to 2035 financial framework, whose adoption was not established, so the amounts are *expected*, not committed ([9024, EuroHPC JU, 2026](29_references.md#source-9024); E4). Access is free for AI SMEs and publicly funded research, and other industry pays per use at an unpublished price ([2139, EuroHPC JU, 2026](29_references.md#source-2139); [9003, EuroHPC JU, 2026](29_references.md#source-9003); E2).

**State aid.** Article 107(1) TFEU declares incompatible aid granted by a Member State or through State resources that distorts competition and affects trade between Member States, and Article 107(3)(b) and (c) allows compatible aid ([2177, European Union, 2016](29_references.md#source-2177); E2). The one Commission precedent in the record is the IPCEI on cloud infrastructure and services, up to EUR 1.2 billion from seven Member States, for cloud and edge software, not accelerators ([2178, European Commission, 2023](29_references.md#source-2178); E2). The record holds no Commission statement on the State-aid treatment of EuroHPC funding or of a Member State's co-funding of an AI factory, and the chapter says neither that it is nor that it is not aid. Swedish funding cases were not searched.

## What this means

These are the author's conclusions on the seven propositions. Proposition 1 holds: a ledger entry needs u defined. Proposition 2 holds as a statement about structure, on E5 inputs; over a narrow range of u the life taken matters more. Proposition 3 holds in a weak form: the break-even of about 25% needs a scale most European public buyers lack and a form of rent that was scarce in 2026. Proposition 4 holds in its first half, that lives differ and are estimates, and is open in its second. Proposition 5 holds as a description of where risk sits; the filings do not show distress. Proposition 6 holds for term and is open for sovereignty. Proposition 7 holds: procurement law requires a disclosed method, funding shares are ceilings, and the State-aid position is not established. A cost-per-token entry has to carry its life, u definition, anchor round and sourcing form. For buyers, the largest lever is how full the paid hours are, and the largest unknown is the price of capacity when the generation turns.

### Practical guide: a cost-per-token review

**Purpose.** To establish, for one workload and one sourcing decision, the cost per million tokens as a function of utilisation, with assumptions recorded and a review date, so that a price change or a new benchmark round reopens the decision on a named trigger.

**Roles.** The capacity owner holds the record and the measured u. The architect sets the unit and the anchor. The finance partner owns life and cost of capital. The procurement lead owns prices, terms and life-cycle costing data (Directive 2014/24/EU Article 68(2)). The third-party risk manager owns concentration and exit.

**Steps.**

1. Fix the unit: model, precision, context length, first-token and per-token limits, and whether input tokens are priced. Record it as a TKL entry.
2. Take the throughput anchor from an audited Server-scenario result for the same model class, with round, precision and submitter. Apply a realisation factor from your own load test (the model's default sensitivity is plus or minus 20%).
3. Measure u for 30 days per pool. Record driver utilisation beside it and do not use it for cost.
4. Price every sourcing form on one boundary: own or colocate, committed rent, on-demand rent and a hosted per-token price, with date, term and exclusions.
5. Compute cost per million tokens at the measured u and at 30% and 90%, the break-even u against each rent form, and the capex multiple at which the answer flips.
6. Run the sensitivity of Table 21.4 with your own ranges, including lives of 3 and 6 years.
7. Price the optionality: on-demand over committed rent, the premium over the cheapest source on the same boundary, and the exit cost (notice, termination, egress).
8. Set a review date. Defaults are 90 days and a trigger for a 20% move in a rent index, a new benchmark round for the model class, or a supplier notice; adapt both.

**Definition of done.** The record names the unit, anchor round, u definition and measured value, the life and range tried, every price with date and term, the break-even and flip multiple, the optionality ratios and the exit cost. Assumptions are marked and graded, the record is in version control and signed by the capacity owner and the finance partner, and the first review is in the calendar. The example is illustrative.

```yaml
record: TKL-NR-2101
status: illustrative            # every value is an assumption unless marked
as_of: 2026-12-04
owner: architecture board       # role, not a person
workload:
  classes: [W2 Prefill, W3 Decode]
  usage_mode: Mode 4 Built AI applications
  model: open-weight 120B-class mixture-of-experts model
  precision: fp4
  context_tokens: 8000
  latency_limit_ms: {ttft: 3000, tpot: 80}
demand:
  output_tokens_per_month: 2000000000
  peak_to_mean: 3
sourcing:
  chosen: hosted per-token service
  alternatives: [committed rent, colocation]
model_inputs:
  anchor_tokens_per_s: 90204.7        # MLPerf v6.1 Server, 8x B200, gpt-oss-120b (E1)
  server_capex_usd: 400000            # E5-based assumption
  fx_usd_per_eur: 1.15                # illustrative, not an ECB rate
  wacc: 0.08
  life_years: 5
  pue: 1.3
  ops_uplift: 0.10
utilisation:
  definition: billable output tokens / (anchor tokens per s x paid seconds)
  expected_u: 0.0084
  break_even_u_vs_hosted_price: 0.087
target:
  eur_per_million_output_tokens_max: 0.52   # hosted list USD 0.60 at 1.15
  boundary: output tokens only, excluding input tokens and VAT
review:
  by: 2027-03-31
  triggers: [rent index moves 20 percent, new MLPerf round for the model class, model retired by supplier]
grades: {anchor: E1, server_price: E5, hosted_price: E3, fx: assumption}
```

### Across the usage modes

The table is the book's reading of how the cost structure reaches each mode.

| Mode | How cost arises | Which lever the buyer holds |
|---|---|---|
| Mode 0 Ambient AI | A licence or device cost; capacity is the vendor's and u is not visible | Vendor choice at renewal; no cost-per-token control |
| Mode 1 Conversational assistants | Seat or metered tokens at a provider's list price; the provider carries utilisation | Plan tier, a second provider, the budget envelope |
| Mode 2 Embedded workplace assistants | Bundled into a suite price; token cost is not itemised | Renewal terms and exit |
| Mode 3 Agentic work tools | Bursty use; billed reasoning and tool-loop tokens multiply the output count | Usage caps, a fallback model, commitments sized below peak |
| Mode 4 Built AI applications | A choice among hosted, committed and owned capacity; the measured u determines which is cheapest | Sourcing form, term, measured u, portability |
| Mode 5 Autonomous production agents | Continuity needs reserved capacity paid for all hours; idle time is the price | Reserved capacity sized to the floor, a tested second path |

### Nordvik Region and Hansa Mutual

*Illustrative: every figure below is an assumption or a model output at the inputs of Table 21.2, not a quotation and not a fact about either organisation. The profiles in `docs/EXAMPLE_ORGANISATIONS.md` give no demand volumes, and the figures extend them only as marked.*

**Nordvik Region** has no data centre of its own, runs on a regional shared-services platform and a public cloud contract, has modest mixed demand, and uses a national or EuroHPC allocation for its heaviest work. Assume (A) 2 billion output tokens a month from its assistants and retrieval services on a 120B-class open-weight model, recorded as TKL-NR-2101. One 8x B200 server at the gpt-oss-120b anchor (90,204.7 tokens/s, so 324.7 million tokens an hour, 237.1 billion a month at 730 hours) would run at u = 2,000 / 237,058 = 0.84%. Its own cost is EUR 14.67 x 730 = EUR 10,709 a month, or EUR 5.35 per million tokens, against a hosted list output price of USD 0.60 (EUR 0.52), about EUR 1,043 a month before input tokens, which are priced separately. Owning breaks even with that price at u = 8.7%, about 20.6 billion tokens a month, ten times the assumed demand, so the form is a hosted per-token service and the board's trigger is a tenfold rise in demand. Procurement shapes the rest: a service above the sub-central threshold of EUR 216,000 (Directive 2014/24/EU Article 4, on the usual reading) is awarded under Article 67, with Table 21.2 as the Article 68(2) method, and specifies the ledger target, not an accelerator brand (Article 42). For the Analytics and Optimisation Unit's simulation and model development the form is a national or EuroHPC allocation; the Swedish AI Factory states free access for public organisations ([9001, EuroHPC JU, 2026](29_references.md#source-9001)), which is free only for as long as the programme says so.

**Hansa Mutual** runs commercial cloud inside the Union for its agents and assistants, German colocation for a fixed-size inference estate for regulated workloads, and a research cluster. Its measure is cost per claim handled, TKL-HM-2101. Assume (A) an estate of two 8x B200 servers, 4 million agent-handled claims a year, and 200,000 output tokens a claim including reasoning and tool-loop steps. On the DeepSeek-R1 anchor (56,121.3 tokens/s, 202.0 million tokens an hour) the estate's capacity is 2 x 202.0 x 8,760 = 3,539 billion tokens a year and it carries 800 billion, so u = 22.6%. Its cost is 2 x EUR 14.67 x 8,760 = EUR 257,018 a year at the Swedish power price: EUR 0.321 per million tokens and EUR 0.0643 per claim. On-demand rent for the same work costs EUR 0.293 per million tokens at any u, or EUR 0.0586 per claim, so the estate costs about EUR 0.0057 more a claim, roughly EUR 23,000 a year: the price of control over residency and DORA third-party risk, consistent with a u just below the u* of about 25%. German electricity and colocation rent would raise the cost of a token by roughly 3 to 12% on the Llama anchor (rows 8 and 9 of Table 21.4) and are not included above. The research cluster's cost is governed by MFU and effective training time, about 0.37 of peak in the best published case, which u does not describe; the model does not price **W1 Train**.

## Summary

Cost per token is the last term of the token ledger. This chapter built it as euro per million tokens from the cost layers of **L1 Silicon** to **L5 Energy**, staff and capital, for **W2 Prefill** and **W3 Decode**. In the book's model the own cost of a token is about two thirds capital recovery and 6 to 8% electricity, and utilisation and the life assumed for the hardware move the result most: at 60% of paid hours an 8-GPU B200 server costs EUR 0.0685 per million Llama 2 70B tokens, and double that at 30%. Measured "utilisation" differs by a factor of 2.4 within one cluster, depending on the definition. T2 is supported: an entry has to carry the round, the life, the u definition and the sourcing form, and the support is limited by E5 inputs, estimated server prices and an illustrative exchange rate.

Own against rent has a break-even of about 25% against pay-per-use lists, none against committed rent, and an outcome that depends on who bears idle hours. H100 rents differ by up to about five times between lists and neocloud markets, and every series rose in 2026 after falling to late 2025. Seven filers extended a server life and Amazon shortened a subset; the filings state policy without an economic life, and the evidence for books too slow and too fast is both filed and unreconciled. Financing concentrates risk in suppliers, and the filings record it without a verdict. T3 is supported as an accounting fact, with buildings written off over 25 to 30 years at Meta against 5 to 5.5 for servers, and open as an economic claim.

T5 is supported where optionality is measurable: on-demand rent was 1.1 to 2.7 times committed rent in the lists, and the market discount for a three-year commitment fell from 22% to 7% in a year. It is open for sovereignty, where no premium is documented beyond region differences of 7 to 30% on hyperscaler lists. In Europe, procurement law requires the life-cycle method to be disclosed, public funding shares are ceilings of 50% and 17%, and the State-aid position of compute funding was not established. Chapter 22 sets out the legal and reporting obligations that bear on these choices.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Operations.* The Transformed Architecture, Book 10. ([10, Nordqvist, 2026](29_references.md#source-10))
3. **Nordqvist, G. (2026).** *AI Solver: Using Artificial Intelligence to Solve Extremely Complex Problems in European Enterprises and Public Authorities.* The Transformed Architecture, Book 16. ([16, Nordqvist, 2026](29_references.md#source-16))
4. **Michael, A. and Cottier, B. (Epoch AI) (2026).** *Servers account for 60% of the total cost of ownership of a one-gigawatt AI data center.* Epoch AI Data Insight, 14 May 2026. ([2150, Michael & Cottier, 2026](29_references.md#source-2150))
5. **Cottier, B., Rahman, R., Fattorini, L., Maslej, N., Besiroglu, T. and Owen, D. (2024).** *The rising costs of training frontier AI models.* arXiv:2405.21015 (v2, 7 February 2025). ([2141, Cottier et al., 2024](29_references.md#source-2141))
6. **Pilz, K. F., Sanders, J., Rahman, R. and Heim, L. (2025).** *Trends in AI Supercomputers.* arXiv:2504.16026 (v2, 23 April 2025). ([2152, Pilz et al., 2025](29_references.md#source-2152))
7. **Eurostat (2026).** *Electricity prices for non-household consumers - bi-annual data* (dataset nrg_pc_205; data updated 19 October 2026). Eurostat dissemination API. ([2145, Eurostat, 2026](29_references.md#source-2145))
8. **CBRE (2026).** *Data centre capacity pricing in Europe set for double-digit growth amid supply constraints.* CBRE press release, 14 May 2026. ([2149, CBRE, 2026](29_references.md#source-2149))
9. **Donnellan, D. et al. (Uptime Institute) (2025).** *Uptime Institute Global Data Center Survey 2025.* Uptime Institute Keynote Report 180, July 2025. ([2147, Donnellan et al., 2025](29_references.md#source-2147))
10. **Grattafiori, A. et al. (Meta) (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([2140, Grattafiori et al., 2024](29_references.md#source-2140))
11. **Chowdhery, A. et al. (Google) (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 (v5, 5 October 2022). ([2155, Chowdhery et al., 2022](29_references.md#source-2155))
12. **Jiang, Z. et al. (ByteDance and Peking University) (2024).** *MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs.* arXiv:2402.15627 (v1, 23 February 2024). ([2154, Jiang et al., 2024](29_references.md#source-2154))
13. **CoreWeave (2025).** *CoreWeave leads the charge in AI infrastructure efficiency with up to 20% higher GPU cluster performance than alternative solutions.* CoreWeave blog, 19 March 2025. ([2159, CoreWeave, 2025](29_references.md#source-2159))
14. **Hu, Q. et al. (Shanghai AI Laboratory) (2024).** *Characterization of Large Language Model Development in the Datacenter.* arXiv:2403.07648 (v2, 3 April 2024). ([2156, Hu et al., 2024](29_references.md#source-2156))
15. **Weng, Q. et al. (2022).** *MLaaS in the Wild: Workload Analysis and Scheduling in Large-Scale Heterogeneous GPU Clusters.* In: Proceedings of the 19th USENIX Symposium on Networked Systems Design and Implementation (NSDI 22), Renton, WA, 4-6 April 2022. ([2157, Weng et al., 2022](29_references.md#source-2157))
16. **Xiang, Y. et al. (2025).** *Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market.* Alibaba Group and Peking University (SOSP 2025). ([2158, Xiang et al., 2025](29_references.md#source-2158))
17. **MLCommons (2026).** *MLPerf Inference Rules (inference_rules.adoc).* MLCommons. ([2182, MLCommons, 2026](29_references.md#source-2182))
18. **MLCommons (2025).** *MLPerf Inference v5.1 results (inference_results_v5.1, summary_results.json).* MLCommons. ([2181, MLCommons, 2025](29_references.md#source-2181))
19. **MLCommons (2026).** *MLPerf Inference v6.1 results (inference_results_v6.1, summary.csv).* MLCommons. ([2180, MLCommons, 2026](29_references.md#source-2180))
20. **NVIDIA (2026).** *NVIDIA DGX B200.* NVIDIA Corporation. ([2190, NVIDIA, 2026](29_references.md#source-2190))
21. **NVIDIA (2026).** *H100 GPU.* NVIDIA Corporation. ([2187, NVIDIA, 2026](29_references.md#source-2187))
22. **NVIDIA (2026).** *H200 GPU.* NVIDIA Corporation. ([2188, NVIDIA, 2026](29_references.md#source-2188))
23. **Patel, D. and Nishball, D. (SemiAnalysis) (2025).** *H100 vs GB200 NVL72 Training Benchmarks.* SemiAnalysis newsletter, 20 August 2025. ([2151, Patel & Nishball, 2025](29_references.md#source-2151))
24. **Nebius (2026).** *AI Cloud pricing.* Nebius Group N.V. ([2130, Nebius, 2026](29_references.md#source-2130))
25. **Silicon Data (2026).** *H100 Rental Price Index (Neo-Cloud, SDH100RT).* Silicon Data. ([2119, Silicon Data, 2026](29_references.md#source-2119))
26. **Together AI (2026).** *Together AI pricing.* Together AI. ([2192, Together AI, 2026](29_references.md#source-2192))
27. **Fireworks AI (2026).** *Fireworks AI pricing.* Fireworks AI. ([2193, Fireworks AI, 2026](29_references.md#source-2193))
28. **DeepInfra (2026).** *openai/gpt-oss-120b.* DeepInfra. ([2194, DeepInfra, 2026](29_references.md#source-2194))
29. **OpenAI (2026).** *Reasoning models.* OpenAI API documentation. ([2195, OpenAI, 2026](29_references.md#source-2195))
30. **Anthropic (2026).** *Extended thinking.* Claude API documentation. ([2196, Anthropic, 2026](29_references.md#source-2196))
31. **Amazon Web Services (2026).** *AWS Price List Bulk API, Amazon EC2 offer file, regions us-east-1 and eu-north-1 (publicationDate 2026-12-03T19:01:39Z).* Amazon Web Services. ([2121, Amazon Web Services, 2026](29_references.md#source-2121))
32. **Microsoft (2026).** *Azure Retail Prices REST API (prices.azure.com), queries on armSkuName Standard_ND96isr_H100_v5, Standard_ND96isr_H200_v5, Standard_ND96is_MI300X_v5 and Standard_ND128isr_NDR_GB200_v6, currency USD.* Microsoft Azure. ([2123, Microsoft, 2026](29_references.md#source-2123))
33. **Google Cloud (2026).** *Accelerator-optimized pricing (GPU-accelerated machines pricing).* Google Cloud. ([2126, Google Cloud, 2026](29_references.md#source-2126))
34. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML pricing.* Amazon Web Services. ([2122, Amazon Web Services, 2026](29_references.md#source-2122))
35. **CoreWeave (2026).** *CoreWeave Cloud Pricing.* CoreWeave, Inc. ([2128, CoreWeave, 2026](29_references.md#source-2128))
36. **Lambda (2026).** *GPU cloud pricing: rent NVIDIA H100, H200, and B200.* Lambda, Inc. ([2129, Lambda, 2026](29_references.md#source-2129))
37. **OVHcloud (2026).** *OVHcloud public order catalogue for Public Cloud, subsidiary FR, currency EUR (api.ovh.com/1.0/order/catalog/public/cloud).* OVHcloud. ([2131, OVHcloud, 2026](29_references.md#source-2131))
38. **Scaleway (2026).** *Public product catalogue, product type instance (api.scaleway.com product-catalog v2alpha1).* Scaleway. ([2132, Scaleway, 2026](29_references.md#source-2132))
39. **Nishball, D. (2026).** *The Great GPU Shortage – Rental Capacity – Launching our H100 1 Year Rental Price Index.* SemiAnalysis. ([2115, Nishball, 2026](29_references.md#source-2115))
40. **Silicon Data (2026).** *H100 index, May 2026: two tiers, two regimes.* ([9015, Silicon Data, 2026](29_references.md#source-9015))
41. **SemiAnalysis (2026).** *H100 Daily & Contract Pricing Index: GPU Spot-Contract Composite Index methodology.* SemiAnalysis. ([2136, SemiAnalysis, 2026](29_references.md#source-2136))
42. **Silicon Data (2026).** *GPU rental term structure, H100 and B200, Nov 2025 to Nov 2026 (note on rents against the forward curve).* Silicon Data Inc. ([2134, Silicon Data, 2026](29_references.md#source-2134))
43. **Amazon Web Services (2025).** *Pricing and usage model updates for Amazon EC2 instances accelerated by NVIDIA GPUs* (posted 5 June 2025). Amazon Web Services, What's New. ([2120, Amazon Web Services, 2025](29_references.md#source-2120))
44. **IFRS Foundation (2026).** *International Accounting Standard 16 Property, Plant and Equipment.* IFRS Foundation. ([2114, IFRS Foundation, 2026](29_references.md#source-2114))
45. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2101, Alphabet, 2026](29_references.md#source-2101))
46. **Alphabet Inc. (2024).** *Form 10-K for the fiscal year ended December 31, 2023.* U.S. Securities and Exchange Commission. ([2102, Alphabet, 2024](29_references.md#source-2102))
47. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026.* U.S. Securities and Exchange Commission. ([2103, Microsoft, 2026](29_references.md#source-2103))
48. **Microsoft Corporation (2023).** *Form 10-K for the fiscal year ended June 30, 2023.* U.S. Securities and Exchange Commission. ([2104, Microsoft, 2023](29_references.md#source-2104))
49. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended May 31, 2026.* U.S. Securities and Exchange Commission. ([2109, Oracle, 2026](29_references.md#source-2109))
50. **Oracle Corporation (2025).** *Form 10-K for the fiscal year ended May 31, 2025.* U.S. Securities and Exchange Commission. ([2110, Oracle, 2025](29_references.md#source-2110))
51. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2105, Amazon, 2026](29_references.md#source-2105))
52. **Amazon.com, Inc. (2025).** *Form 10-K for the fiscal year ended December 31, 2024.* U.S. Securities and Exchange Commission. ([2106, Amazon, 2025](29_references.md#source-2106))
53. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2107, Meta, 2026](29_references.md#source-2107))
54. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2111, CoreWeave, 2026](29_references.md#source-2111))
55. **Nebius Group N.V. (2026).** *Form 20-F for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2113, Nebius, 2026](29_references.md#source-2113))
56. **OVHcloud (2025).** *Document d'enregistrement universel 2025 (exercice clos le 31 août 2025).* OVHcloud / Autorité des marchés financiers. ([2118, OVHcloud, 2025](29_references.md#source-2118))
57. **Emberson, L., Snodin, B. and Owen, D. (2025).** *Leading AI chip designs are used for around four years in frontier training.* Epoch AI. ([2117, Emberson et al., 2025](29_references.md#source-2117))
58. **U.S. Securities and Exchange Commission (2026).** *Petition for rulemaking 4-910 (AI compute asset disclosure), 7 July 2026.* ([9020, SEC, 2026](29_references.md#source-9020))
59. **Fortune (2025).** *The Big Short investor closing Scion, AI bubble and depreciation explained.* ([9019, Fortune, 2025](29_references.md#source-9019))
60. **CoreWeave, Inc. (2026).** *CoreWeave Inc - Q3 2026 Earnings Call (Proofread Transcript).* CoreWeave investor relations. ([2112, CoreWeave, 2026](29_references.md#source-2112))
61. **CoreWeave, Inc. (2026).** *CoreWeave Q2 2026 Earnings Call (corrected transcript, 11 August 2026).* ([9017, CoreWeave, 2026](29_references.md#source-9017))
62. **NVIDIA Corporation (2026).** *NVIDIA Corp. (NVDA) Q2 2027 Earnings Call, 26 August 2026* (corrected transcript, FactSet CallStreet). NVIDIA investor relations. ([2153, NVIDIA, 2026](29_references.md#source-2153))
63. **CoreWeave, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 12 November 2026). U.S. Securities and Exchange Commission. ([2138, CoreWeave, 2026](29_references.md#source-2138))
64. **Oracle Corporation (2026).** *Form 10-Q for the quarterly period ended August 31, 2026* (filed 11 September 2026). U.S. Securities and Exchange Commission. ([2161, Oracle, 2026](29_references.md#source-2161))
65. **Microsoft Corporation (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 28 October 2026). U.S. Securities and Exchange Commission. ([2164, Microsoft, 2026](29_references.md#source-2164))
66. **Meta Platforms, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission. ([2108, Meta, 2026](29_references.md#source-2108))
67. **Alphabet Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 29 October 2026). U.S. Securities and Exchange Commission. ([2165, Alphabet, 2026](29_references.md#source-2165))
68. **Amazon.com, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 30 October 2026). U.S. Securities and Exchange Commission. ([2166, Amazon, 2026](29_references.md#source-2166))
69. **NVIDIA Corporation (2026).** *Form 10-Q for the quarterly period ended July 26, 2026* (filed 26 August 2026). U.S. Securities and Exchange Commission. ([2167, NVIDIA, 2026](29_references.md#source-2167))
70. **Reuters (2025).** *Nvidia to invest up to $100 billion in OpenAI, linking two AI titans.* Reuters, as published by RTE, 23 September 2025. ([9026, Reuters, 2025](29_references.md#source-9026))
71. **Nscale plc (2026).** *Amendment No. 1 to Form S-1 Registration Statement* (filed 12 November 2026). U.S. Securities and Exchange Commission. ([2170, Nscale, 2026](29_references.md#source-2170))
72. **Google Cloud (2026).** *Cloud TPU pricing.* Google Cloud. ([2127, Google Cloud, 2026](29_references.md#source-2127))
73. **European Parliament and Council of the European Union (2014).** *Directive 2014/24/EU of 26 February 2014 on public procurement and repealing Directive 2004/18/EC* (consolidated version of 1 January 2026). Publications Office of the European Union. ([2171, European Union, 2014](29_references.md#source-2171))
74. **European Commission (2025).** *Commission Delegated Regulation (EU) 2025/2152 of 22 October 2025 amending Directive 2014/24/EU in respect of the thresholds for public supply, service and works contracts, and design contests for the years 2026-2027.* OJ L, 23.10.2025. ([9028, European Commission, 2025](29_references.md#source-9028))
75. **Sveriges riksdag (2016).** *Lag (2016:1145) om offentlig upphandling.* Svensk författningssamling. ([2172, Sveriges riksdag, 2016](29_references.md#source-2172))
76. **European Commission (2026).** *Commission proposes simpler and more strategic Public Procurement rules* (press release IP/26/1817, Brussels, 9 September 2026; proposal COM(2026) 590 final). European Commission. ([9022, European Commission, 2026](29_references.md#source-9022))
77. **European Commission, Directorate-General for Digital Services (2025).** *Cloud Sovereignty Framework, Version 1.2.1 (October 2025).* European Commission. ([2173, European Commission, 2025](29_references.md#source-2173))
78. **European Commission (2026).** *Commission advances cloud sovereignty through strategic procurement.* European Commission, 17 April 2026. ([2174, European Commission, 2026](29_references.md#source-2174))
79. **European Commission (2026).** *Proposal for a Regulation of the European Parliament and of the Council establishing a framework of measures for strengthening Europe's cloud and AI ecosystem (Cloud and AI Development Act), COM(2026) 502 final* (Brussels, 3 June 2026; Council document 10104/26, 4 June 2026). Council of the European Union. ([2179, European Commission, 2026](29_references.md#source-2179))
80. **Upphandlingsmyndigheten (2026).** *Yttrande: Remiss av Europeiska kommissionens förslag till förordning om utveckling av moln och AI KOM(2026)502* (diarienummer UHM-2026-0343, 2 October 2026). Upphandlingsmyndigheten. ([9025, Upphandlingsmyndigheten, 2026](29_references.md#source-9025))
81. **Council of the European Union (2024).** *Council Regulation (EU) 2024/1732 of 17 June 2024 amending Regulation (EU) 2021/1173 as regards a EuroHPC initiative for start-ups in order to boost European leadership in trustworthy artificial intelligence.* Official Journal of the European Union, L, 19.6.2024. ([2175, Council of the European Union, 2024](29_references.md#source-2175))
82. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 of 16 January 2026 amending Regulation (EU) 2021/1173 on establishing the European High Performance Computing Joint Undertaking.* Official Journal of the European Union, L, 19.1.2026. ([2176, Council of the European Union, 2026](29_references.md#source-2176))
83. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy a New AI-Optimised Supercomputer in Sweden.* EuroHPC JU, 21 April 2026. ([2143, EuroHPC JU, 2026](29_references.md#source-2143))
84. **EuroHPC Joint Undertaking (2026).** *Sweden (AI Factories).* European High Performance Computing Joint Undertaking. ([9001, EuroHPC JU, 2026](29_references.md#source-9001))
85. **EuroHPC Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call.* 30 July 2026. ([9024, EuroHPC JU, 2026](29_references.md#source-9024))
86. **EuroHPC Joint Undertaking (2026).** *AI Factories Access Modes.* European High Performance Computing Joint Undertaking. ([2139, EuroHPC JU, 2026](29_references.md#source-2139))
87. **EuroHPC Joint Undertaking (2026).** *Supercomputers Access Policy and FAQ.* ([9003, EuroHPC JU, 2026](29_references.md#source-9003))
88. **European Union (2016).** *Consolidated version of the Treaty on the Functioning of the European Union, Article 107.* Official Journal of the European Union, C 202, 7.6.2016, p. 91. ([2177, European Union, 2016](29_references.md#source-2177))
89. **European Commission (2023).** *Commission approves up to €1.2 billion of State aid by seven Member States for an Important Project of Common European Interest in cloud and edge computing technologies* (press release IP/23/6246, Brussels, 5 December 2023). European Commission. ([2178, European Commission, 2023](29_references.md#source-2178))
