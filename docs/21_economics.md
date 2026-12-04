# Economics: total cost, utilisation and cost per token {#economics}

Cost per token is an hourly cost, fixed once capacity is committed, divided by the useful tokens per hour, which depend on the model, the software and how full the system is kept. This chapter builds the last term of the token ledger, euro per million tokens, from the cost layers: servers (**L1 Silicon**, **L2 Memory**, and **L3 Interconnect** only as the node-level share of the server price), the building (**L4 Facility**), power (**L5 Energy**), staff and capital. It applies the result to **W2 Prefill** and **W3 Decode** at stated latency limits; **W1 Train** enters only where utilisation has been measured. It bears on T2 (the token ledger is the unit), on T3 through accounting life against economic life, and on T5 (dependency has a price in rent: term and region); the verdicts are in the Summary. Figures are as of 4 December 2026.

*Research question: What share of the cost of a million tokens is set by capital recovery and utilisation rather than by electricity, and what do the price lists charge for renting on a different term or in a different region?*

*Answer in brief: In the book's model capital recovery is about two thirds of the own cost of a token; electricity is 6.7 to 7.1% at the Swedish price excluding taxes and 15.5 to 16.2% at the German price including taxes. Cost per token is proportional to 1/u, billable utilisation, on which the record is thin. Owning equals pay-per-use rent at 25% of paid hours with load (u* of 25% with no renter headroom, 20% at headroom 0.8); across pay-per-use lists the break-even is 10% to 27%, and variants reach 30%. Index rent is 2.8 to 3.6 times the modelled own cost and price-list committed offers 1.9 to 6.7 times. Accounting lives are policies; the evidence on economic life points both ways. T0 is open: not tested in this chapter, because the model prices a server as one block. T2 is open on its disconfirmer, which was not run. T3 is open: the accounting fact is not a test, and delivery time is untested. T5 is open on its disconfirmer, priced for term and region on price lists and an index; sovereignty and lock-in are not priced.*

![Flow diagram. Owned capacity cost per hour, set by hardware, facility, power, staff and useful life, and committed rent are divided by utilisation; pay-per-use rent is divided by renter headroom; each is divided by tokens per hour at benchmark throughput to give euro per million tokens. Owned cost and pay-per-use rent cross at break-even utilisation; committed rent is paid for every hour and does not cross.](images/diagram_21_economics.png)

*Figure 21.1: Owned and committed capacity are divided by utilisation, pay-per-use rent by renter headroom, and each by tokens per hour to give euro per million tokens. Owned cost and pay-per-use rent cross at break-even utilisation; committed rent does not cross.*

## What the chapter does not claim

The model is arithmetic on stated inputs and gives no price or forecast. It prices NVIDIA systems only, because no other vendor's accelerator price was found, counts output tokens only, and has no model of lead time or residual value. No vendor quotation or primary document for an H200 or B200 server price was found; the record holds only E5 estimates for an H100 server and a GB200 NVL72 rack. Own cost uses the total upfront capital cost per server (USD 250,000 per H100-class server, of which the server itself is about USD 190,000; the source does not itemise the rest, and reading it as all-in is the author's) plus facility and energy, with no storage or network beyond what that price includes, no spares or licences, and staff only through a 10% uplift, an assumption. It judges no company's accounting or financing, claims no sovereignty premium, gives no legal advice, and does not price moving beyond a change of region, stopping or lock-in.

## The cost layers and what earlier volumes established

The series supplies the demand-side rules: provisioned capacity billed whether used or not can cost more per token than on-demand use at low utilisation (*AI Governance*, Chapter 16A ([2, Nordqvist, 2026](29_references.md#source-2))), and a reservation at 60% of on-demand pays only above 60% use (*AI Operations*, Chapter 15 ([10, Nordqvist, 2026](29_references.md#source-10))).

An AI system has six cost layers: servers, network, building, energy, staff and capital. Table 21.1 gives published shares; the rows are not comparable.

**Table 21.1: Cost-structure shares and their boundaries (as of 4 December 2026)**

| Source and scope | Shares | Boundary | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Epoch AI, 1 GW US hyperscale site, up-front capex of USD 37.9 billion | Servers 55.9%, facility 30.2%, network 13.0%, land and utility works 0.9% | Per GW of IT nameplate; GB200 NVL72 servers assumed; network is a residual | E5 | ([2150, Michael et al., 2026](29_references.md#source-2150)) | Stylised model, not a measured site; shares are the author's arithmetic on Epoch's table; servers and network together are 68.9% |
| Epoch AI, same site, annualised cost of USD 8.5 billion a year | Servers USD 5 billion (60% as headlined, 59.0% on the table); energy USD 594 million (7.0%, author's arithmetic) | IT over 5 years, facility over 14 years | E5 | ([2150, Michael et al., 2026](29_references.md#source-2150)) | The page gives USD 12 billion and USD 13 billion for the 3-year case; servers and network together are about 73% |
| Epoch AI, annual operating cost of USD 907 million | Energy 65.5%, maintenance 13.2%, labour 4.4% | 8.34 US cents per kWh, PUE 1.14, 71% power utilisation | E5 | ([2150, Michael et al., 2026](29_references.md#source-2150)) | US prices; listed items sum to USD 903 million; no European staffing figure in the record |
| Cottier et al., amortised hardware plus energy of frontier training runs | Accelerator chips 44%, rest of server 29%, interconnect 17%, energy 9% | Excludes facility, staff and maintenance | E5 | ([2141, Cottier et al., 2024](29_references.md#source-2141)) | Models up to the GPT-4 and Gemini Ultra generation |
| Cottier et al., whole cost of model development | R&D staff 29 to 49%, hardware 47 to 64%, energy 2 to 6% | Includes staff, excludes facility | E5 | ([2141, Cottier et al., 2024](29_references.md#source-2141)) | Range depends on whether equity compensation is counted |
| Network share, four definitions | 13% (Epoch, residual), 17% (Cottier, amortised), 19% (Pilz et al., of acquisition), 23% (Cottier, overhead on hardware) | Each as its author defines it | E5 | ([2150, Michael et al., 2026](29_references.md#source-2150)) ([2141, Cottier et al., 2024](29_references.md#source-2141)) ([2152, Pilz et al., 2025](29_references.md#source-2152)) | Do not mix |
| This chapter's model, own 8-GPU B200 server, per hour | Capital 68%, facility 16%, energy 6.7% (15.5% at the German price including taxes), operations uplift 9% | Server, facility share and energy at the wall | E5 inputs | Table 21.2 | Illustrative; assumptions marked in Table 21.2 |

Servers are the largest block in Epoch's site (55.9% of capex, 60% of annualised cost) and chips in Cottier et al.'s amortised row (44%); in their whole-development row the ranges for hardware (47 to 64%) and R&D staff (29 to 49%) overlap, so no ranking follows. Energy is small in all three models (7.0%, 9% and 6.7%), and the network share runs from 13% to 23% by definition.

Two inputs need a European anchor. Eurostat's second-half 2025 price for consumers of 70 to 150 GWh a year is EUR 0.0728 per kWh in Sweden excluding taxes and EUR 0.0917 including them; Germany's is EUR 0.1283 and EUR 0.1869 ([2145, Eurostat, 2026](29_references.md#source-2145)) (E2). A broker puts new capacity of 20 MW or more at up to EUR 145 per kW in the four other largest European markets, period and power inclusion not stated ([2149, CBRE, 2026](29_references.md#source-2149)) (E5); no other European colocation rent was found. Uptime's 2025 survey puts average PUE at 1.54, against Epoch's 1.14 ([2147, Donnellan et al., 2025](29_references.md#source-2147)).

## Proposition 1: utilisation is five different numbers

Proposition 1 states that "utilisation" names five quantities (MFU, driver utilisation, SM activity, allocation and billable utilisation), of which the one measured pair differs by 2.4 to 2.5 times, and that a cost per token needs one defined. A fleet in which model-FLOPs utilisation, driver utilisation and billable utilisation agreed within 20% would refute it.

**MFU** is the share of a chip's peak arithmetic rate that the model's arithmetic uses in training: Meta reported 38 to 43% in BF16 for Llama 3 405B on up to 16,000 H100 GPUs, with more than 90% effective training time in a 54-day snapshot ([2140, Grattafiori et al., 2024](29_references.md#source-2140)) (E4). The run was tuned by its operator, so this is a ceiling for untuned fleets; the record holds no MFU for decode.

**Driver "GPU utilisation"** is, on the author's reading (the cited paper defines neither term), the share of time a kernel runs, and **SM activity** the share of multiprocessor cycles with work: two Shanghai AI Laboratory clusters showed driver medians of 97% and 99% against SM activity of about 40%, a factor of 2.4 to 2.5 ([2156, Hu et al., 2024](29_references.md#source-2156)) (E4). **Allocation** is hardware reserved against arriving work: in Alibaba's model marketplace 17.7% of 30,000 GPUs served 1.35% of requests ([2158, Xiang et al., 2025](29_references.md#source-2158)) (E4, the authors' own system), the only production decode fleet with a measured figure.

The model uses the fifth, **billable utilisation u**, defined as billable output tokens divided by the benchmark's tokens per second times the paid seconds. It folds idle hours, partial load and headroom into one ratio, so a driver reading of 97% fits a u of 30%; no source measures billable u beside the other four. The anchor is the MLPerf Server scenario, the highest Poisson arrival rate meeting the 99th-percentile latency limits ([2182, MLCommons, 2026](29_references.md#source-2182)) (E2); u = 100% is saturation.

## Proposition 2: cost per token is proportional to 1/u, and capital terms outrank electricity

Proposition 2 states that, for capacity the buyer owns or has committed to, cost per token is proportional to 1/u by construction, so the empirical question is the distribution of u, and that among the other inputs capital terms outrank electricity. A measured owned system whose cost varied more with the electricity price than with server price, life or cost of capital would refute it. T2's disconfirmer is evidence that peak operations or list prices predict cost per token as well as the token ledger does; it was not run.

### The model and its inputs

Cost per hour is capital recovery, a facility charge on provisioned power and energy at the wall, scaled by an operations uplift; it is paid whether or not tokens flow. Capital recovery is the dollar price over the euro-dollar rate, times CRF(n, r) = r / (1 - (1 + r)^-n), over 8,760 hours. Cost per million tokens is the hourly cost divided by u times the million tokens the anchor produces in an hour.

**Table 21.2: Inputs of the model and their status (as of 4 December 2026)**

| Input | Value | Status | Source | Limitation |
|---|---|---|---|---|
| Throughput anchors, MLPerf Server, per 8-GPU system | Llama 2 70B: H200 fp8 34,029.4 tokens/s (v5.1, Nebius), B200 fp4 99,123 (v5.1, NVIDIA); Llama 3.1 405B B200 1,240.42 (v5.1, NVIDIA); gpt-oss-120b B200 90,204.7 (v6.1, CoreWeave) | E1 | ([2181, MLCommons, 2025](29_references.md#source-2181)) ([2180, MLCommons, 2026](29_references.md#source-2180)) | Per system; fp4 beside fp8 is not like for like; minimum tokens per second per user at the limit is 5.0 (Llama 2 70B), 5.7 (405B) and 12.5 (gpt-oss-120b); H200 anchors are v5.1 because v6.1 has no single-node 8x H200 row for these models |
| Throughput anchor of the Hansa case and the InferenceX comparison, MLPerf Server, 8x B200 fp4 | DeepSeek-R1: 56,121.3 tokens/s (v6.1, CoreWeave; first-token limit 2,000 ms, per-token limit 80 ms, so at least 12.5 tokens/s per user); v5.1, NVIDIA: 18,592.2 | E1 | ([2180, MLCommons, 2026](29_references.md#source-2180)) ([2181, MLCommons, 2025](29_references.md#source-2181)) | Reasoning tokens count as output; 3.0 times between rounds on the same hardware class, which the author reads as software (TensorRT-LLM with Dynamo in v6.1, TensorRT 10.11 in v5.1; submitters differ, so the cause is not isolated); computed outside the printed code, and the Hansa figures move with it |
| Server power at load, B200 | 10.437 kW mean at the wall | E1 derived | ([2181, MLCommons, 2025](29_references.md#source-2181)) | Power from a Lenovo run at 99,203.9 tokens/s, throughput from NVIDIA's at 99,123: different systems, 0.08% apart; applied to the other anchors too, which matters little as energy is about 7% of cost |
| Provisioned power | 14.3 kW (DGX B200 maximum), 1.37 times load | E3 | ([2190, NVIDIA, 2026](29_references.md#source-2190)) | Factor applied to the H200 by assumption |
| H200 server power | 7.0 kW | Assumption | ([2187, NVIDIA, 2026](29_references.md#source-2187)) ([2188, NVIDIA, 2026](29_references.md#source-2188)) | 8 x 700 W TDP (E3) x 1.25; no H100 or H200 power log in the record |
| Server price | H100-class USD 250,000; H200 the same; B200 USD 400,000 | E5, then assumptions | ([2151, Patel et al., 2025](29_references.md#source-2151)) | E5 estimate at hyperscaler volume, not a European quotation; the record gives USD 250,000 as the total upfront capital cost per server, the server itself about USD 190,000, and does not itemise the rest. H200 equal to H100 and B200 at 1.6 times are assumptions; 1.6 comes from the per-GPU ratio of an all-in GB200 NVL72 to an H100 (1.6 to 1.7 stated, 1.73 by arithmetic), applied to an HGX server. Epoch's server costs rest on SemiAnalysis estimates, so 2150 and 2151 are not independent |
| Facility | Capex USD 11,433 per kW of IT; opex USD 309 per kW-year; 14 years | E5 | ([2150, Michael et al., 2026](29_references.md#source-2150)) | US taxes in opex; one cost of capital for IT and facility, where Epoch's two recovery factors imply about 6.4% and 9.2%; the Hansa base reads CBRE's EUR 145 per kW as monthly rent on provisioned kW, power added (assumption) |
| Electricity | EUR 0.0728 per kWh, Sweden, band IF, excluding taxes, 2025-S2; EUR 0.1869 Germany including taxes for the Hansa case | E2 | ([2145, Eurostat, 2026](29_references.md#source-2145)) | Published for 8 to 17 MW consumers, about 590 to 1,260 B200 servers at 10.437 kW x PUE 1.3 |
| Rent per GPU-hour | H200 USD 5.40 on-demand, 3.76 index; B200 USD 8.50, 7.64 | E3 and E5 | ([2130, Nebius, 2026](29_references.md#source-2130)) ([2119, Silicon Data, 2026](29_references.md#source-2119)) | A pay-per-use list and a vendor index, not a contract |
| Life, cost of capital, PUE, operations uplift, headroom b, euro-dollar rate | 5 years, 8% (12% and 15% variants), 1.3, 10%, 1.0 and 0.8 (0.75 in the Hansa case), USD 1.15 per EUR | Assumptions | none | 8% is a hyperscaler-type rate; CoreWeave's recourse facilities carry effective rates of 9% to 15% ([2138, CoreWeave & Inc, 2026](29_references.md#source-2138)). The rate is illustrative, not an ECB reference rate. No ECB reference rate was retrieved. |

### A worked cell

Take the Llama 2 70B anchor on an 8-GPU B200 server at u = 60%. CRF for 5 years at 8% is 0.2505. Capital is USD 400,000 / 1.15 = EUR 347,826, times 0.2505, over 8,760 h: EUR 9.945 an hour. The facility charge is USD 11,433 x CRF(14 years, 8%) of 0.1213 plus USD 309, USD 1,695.8 per kW-year or EUR 1,474.6; times 14.3 kW provisioned, over 8,760 h: EUR 2.407. Energy is 10.437 kW x 1.3 x EUR 0.0728 = EUR 0.988. The sum is EUR 13.340, and the 10% uplift makes EUR 14.674 an hour. At 99,123 tokens/s the system produces 356.8 million tokens an hour, 214.1 million at 60%, so EUR 14.674 / 214.1 = **EUR 0.0685 per million output tokens**. For the H200 against Nebius on-demand rent, EUR 9.342 against EUR 37.57 an hour gives a* = 24.9%, defined below. Appendix A holds the full model.

```python
# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [21x-nn] = row of the evidence record research/claims_21.md; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
FX, WACC, LIFE, PUE, OPS = 1.15, 0.08, 5, 1.3, 0.10   # all A: USD/EUR, cost of capital, life (y), PUE, ops uplift
KWH = 0.0728                  # EUR/kWh, Sweden band IF excl. taxes, H2 2025 [21H-26]; Germany incl. taxes 0.1869
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)          # capital recovery factor
FAC = 11433 * crf(14) + 309   # USD per kW-year: facility capex [21H-10], 14 y [21H-12], opex ex energy [21H-11]
PROV = 14.3 / 10.437          # provisioned kW per loaded kW: DGX B200 max [21K-17] / measured wall [21K-14]
HW = {"H200": (250e3, 7.0), "B200": (400e3, 10.437)}   # USD per 8-GPU server, kW at load
# H200: A = H100 server [21H-18]; kW = 8 x 700 W [21K-16] x 1.25 (A). B200: A = 1.6 x H100 [21H-18]; kW [21K-14]
RENT = {"H200": (5.40, 3.76), "B200": (8.50, 7.64)}    # USD per GPU-h: on-demand list [21G-22] (E3), Silicon Data index [21G-25] (E5)
ANCHORS = [("Llama2-70B  H200 fp8 Nebius", "H200", 34029.4),  # MLPerf Server tokens/s per 8-GPU system [21K-03]
           ("Llama2-70B  B200 fp4 NVIDIA", "B200", 99123.0),  # [21K-04]; power is a Lenovo run [21K-14]
           ("Llama3.1-405B B200 NVIDIA", "B200", 1240.42),    # [21K-08]
           ("gpt-oss-120b B200 CoreWeave", "B200", 90204.7)]  # [21K-10]

def own_hour(hw):             # EUR per server-hour, paid whether used or not
    capex, kw = HW[hw]
    cap = capex / FX * crf(LIFE) / 8760
    fac = kw * PROV * FAC / FX / 8760
    return (cap + fac + kw * PUE * KWH) * (1 + OPS)

print("EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds); b = headroom of a pay-per-use renter (A)")
print("pay-per-use = R/(b*M), paid only for hours with load; u* = b * own/h / R/h; committed = R/(u*M), paid every hour, same u as own")
print(f"{'anchor':28}{'own/h':>6} | own u=30/60/90 | pay-per-use b=1.0 (u*) | pay-per-use b=0.8 (u*) | committed u=30/60/90")
for name, hw, tps in ANCHORS:
    mt, h = tps * 3.6e-3, own_hour(hw)            # million tokens per hour at u = 1
    r = 8 * RENT[hw][0] / FX                      # EUR per hour, on-demand list for 8 GPUs
    pu = [f"{r / (b * mt):.3g} ({b * h / r:.0%})" for b in (1.0, 0.8)]
    own = [h / (u * mt) for u in (.3, .6, .9)]
    res = [8 * RENT[hw][1] / FX / (u * mt) for u in (.3, .6, .9)]
    print(f"{name:28}{h:6.2f} | " + "/".join(f"{x:.3g}" for x in own) + f" | {pu[0]:>22} | {pu[1]:>22} | " + "/".join(f"{x:.3g}" for x in res))
print("Index rent / own cost = %.1f (B200), %.1f (H200) at any u (E5 index, not a contract); u* does not depend on the anchor." % tuple(
    8 * RENT[k][1] / FX / own_hour(k) for k in ("B200", "H200")))
```

### What the model gives

**Table 21.3: Model results, EUR per million output tokens (illustrative; inputs in Table 21.2; the third figure is arithmetic, not precision; u* in brackets; printed by the code above)**

| Anchor (system, precision, submitter, minimum tokens/s per user) | Own, EUR per hour | Own at u = 30 / 60 / 90% | Pay-per-use rent, b = 1.0 (u*) | Pay-per-use rent, b = 0.8 (u*) | Index rent at u = 30 / 60 / 90% |
|---|---|---|---|---|---|
| Llama 2 70B, 8x H200 fp8, Nebius, 5.0 | 9.34 | 0.254 / 0.127 / 0.0847 | 0.307 (25%) | 0.383 (20%) | 0.712 / 0.356 / 0.237 |
| Llama 2 70B, 8x B200 fp4, NVIDIA, 5.0 | 14.67 | 0.137 / 0.0685 / 0.0457 | 0.166 (25%) | 0.207 (20%) | 0.496 / 0.248 / 0.165 |
| Llama 3.1 405B, 8x B200 fp4, NVIDIA, 5.7 | 14.67 | 11 / 5.48 / 3.65 | 13.2 (25%) | 16.6 (20%) | 39.7 / 19.8 / 13.2 |
| gpt-oss-120b, 8x B200 fp4, CoreWeave, 12.5 | 14.67 | 0.151 / 0.0753 / 0.0502 | 0.182 (25%) | 0.228 (20%) | 0.546 / 0.273 / 0.182 |

*Index rent* is the Silicon Data index (E5, not a contract) paid for every hour and divided by the same u as the owner's cost, so its ratio to own cost is a ratio of hourly prices, independent of u: 3.6 times for the B200 and 2.8 times for the H200 at 8%. *Pay-per-use rent* is R / (b M), paid only for hours with load, where b is the renter's load in busy hours as a share of saturation (headroom, assumed); it assumes instances can be released at no cost and found again. Owning is cheaper when the occupancy a, the share of paid hours with load, exceeds a* = own cost per hour over rent per hour, or in u terms when u = a x b exceeds u* = b x a*.

Four limits qualify a* (E5 inputs). It is a ratio of a modelled hourly cost to a list price, independent of anchor and model, so four equal values are one result; across the pay-per-use lists of Table 21.5 it runs from 10% to 27% (9.7% to 27.4%), the reciprocal of rent over own cost of 3.65 to 10.3, and values of 28% to 30% occur only in the variants below and against committed offers and indexes, where there is no break-even. The H200 and B200 agreement (24.9% and 24.8%) follows from the assumed capex ratio of 1.6 being near the rent ratio of 1.57: at 1.3 and 2.0 the B200 value is 21.3% and 29.4%, and at a 12% and 15% cost of capital 27.7% and 30.0%. A small buyer's a* is 29.4% to 29.7% (colocation, German price including taxes, PUE 1.54). Own capex must reach about 2.9 times the base to equal pay-per-use rent at u = 60%, and 3.5 and 4.5 times (H200, B200) to equal committed rent.

The 3.6 needs reconciling with the index, which puts B200 rent at USD 7.64 (E5, a vendor index standardised for term, not a contract) against a modelled cost of USD 2.11. Price-list committed offers (E3) are 1.9 times the modelled own cost for AWS p5 three-year all upfront, 3.4 to 3.5 for Google's three-year H200 and B200 (column assignment inferred), 3.6 for Google a3-highgpu three-year, 4.0 for Azure's three-year H100 (the H100 offers against the H200 cost, by assumption equal), 5.1 for Azure's three-year H200 and AWS Capacity Blocks (H200) and 6.7 for AWS Capacity Blocks (B200), so 1.9 to 6.7 ([2121, AWS, 2026](29_references.md#source-2121)) ([2126, Google Cloud, 2026](29_references.md#source-2126)) ([2123, Microsoft, 2026](29_references.md#source-2123)) ([2122, AWS, 2026](29_references.md#source-2122)). Pay-per-use lists give 4.0 to 10.3 (H200) and 3.65 to 8.5 (B200), with Azure Sweden Central at 10.3 (a* of 10%), AWS Stockholm at 6.3 (H200) and 8.5 (B200) (a* of 16% and 12%) and CoreWeave at 6.1 (H200, a* of 16%). At a 15% cost of capital the index multiples are 3.0 and 2.3, and under cumulative adverse assumptions (15%, 3-year life, capex 1.5 times, uplift 30%, German price, colocation) the B200 index ratio falls to 1.28. SemiAnalysis assumes USD 1.42 per GPU-hour excluding rental margin, GPU and life not stated ([2151, Patel et al., 2025](29_references.md#source-2151)) (E5), which the model's USD 1.34 (H200) and 2.11 (B200) bracket. The model omits lead time, licences, failures and financing at observed rates, and 2026 rent may carry a scarcity premium; the model cannot separate the two as the explanation of the gap.

**Table 21.4: Sensitivity of the own cost per token (8x B200, Llama 2 70B, u = 60%, base EUR 0.0685; ranges chosen by the book, partly assumed; ranked by elasticity)**

| Rank | Input and range | Cost at the two ends, EUR per million tokens | Swing against base | Elasticity |
|---|---|---|---|---|
| 1 | Billable utilisation u, 1% to 90% (assumed range; no observation of billable utilisation) | 4.11 and 0.0457 | 5,933% | -1.00 |
| 1 | Realised tokens/s, 0.15 to 1.0 times the anchor (assumed) | 0.457 and 0.0685 | 567% | -1.00 |
| 3 | Euro-dollar rate, 1.05 to 1.25 (server priced in dollars) | 0.0746 and 0.0635 | 16% | -0.93 |
| 4 | Server capex, -25% to +25% (assumed) | 0.0558 and 0.0813 | 37% | +0.75 |
| 5 | Life, 3 to 6 years | 0.0966 and 0.0616 | 51% | -0.61 |
| 6 | Cost of capital, 4% to 15% | 0.061 and 0.0827 | 32% | +0.23 |
| 7 | Facility cost, half to colocation rent (CBRE read as monthly, assumed) | 0.0624 and 0.0708 | 12% | +0.18 |
| 8 | Operations uplift, 0% to 20% (assumed) | 0.0623 and 0.0748 | 18% | +0.09 |
| 9 | Electricity, Sweden excluding taxes to Germany including taxes | 0.0685 and 0.0765 | 12% | +0.07 |
| 9 | PUE, 1.14 to 1.54 | 0.0679 and 0.0695 | 2% | +0.07 |

The first two rows are proportional to 1/u by construction, so their rank is an identity. Without them the capital terms (dollar-euro rate, capex, life, cost of capital) rank above facility, operations and electricity. Electricity is 6.7% (B200) and 7.1% (H200) of own cost at the Swedish price excluding taxes and 15.5% and 16.2% at the German price including taxes, both at PUE 1.3; the German price including taxes raises cost per token by 11.6% (5.6% excluding taxes) ([2145, Eurostat, 2026](29_references.md#source-2145)) (E2 inputs, model output E5).

Two results are not in the table. *The benchmark anchor is a floor.* InferenceX models about USD 0.56 per million output tokens for DeepSeek-R1 on a B200 at 50 tokens/s per user ([2185, SemiAnalysis, 2026](29_references.md#source-2185)) (E1 method, E5 cost), against the model's USD 0.084 at u = 100% on the DeepSeek-R1 anchor of Table 21.2 (56,121.3 tokens/s, MLPerf v6.1, CoreWeave, 12.5 tokens/s per user): a factor of 6.7, which a throughput factor of 0.15 reproduces as a fit, not as independent corroboration. The anchor is itself unstable: the same 8x B200 hardware class measured 18,592.2 tokens/s in v5.1, so 3.0 times in two rounds, which the evidence record attributes to software ([2181, MLCommons, 2025](29_references.md#source-2181)) ([2180, MLCommons, 2026](29_references.md#source-2180)) (E1). The Hansa figures depend on this anchor and move with it. *Price is not cost.* For gpt-oss-120b on the B200 owned cost is USD 0.173, 0.087 and 0.058 per million output tokens at u = 30, 60 and 90%, against hosted list output prices of USD 0.60 (Together AI) and USD 0.17 (DeepInfra) ([2192, Together AI, 2026](29_references.md#source-2192)) ([2194, DeepInfra, 2026](29_references.md#source-2194)) (E3); owning matches them at u = 8.7% and 30.6%. Reasoning tokens are billed as output ([2195, OpenAI, 2026](29_references.md#source-2195)) (E3), so at an illustrative 2 to 10 per visible token a visible token costs 3 to 11 times an output token (a sensitivity, not a forecast).

Further limits: the B200 anchor combines throughput and power from two submitters and only output tokens are counted. MLPerf shows a Supermicro 8x MI355X system at 103,032 tokens/s on Llama 2 70B against 102,398 for the CoreWeave B200 ([2180, MLCommons, 2026](29_references.md#source-2180)) (E1), but no AMD price is in the record, so the table does not say Blackwell is cheapest.

## Proposition 3: the break-even against rent depends on form, term and who bears idle hours

Proposition 3 states that a break-even exists against pay-per-use rent and is low in utilisation terms, that none exists against committed rent, and that prices for one accelerator differ by a factor of several. Transaction prices showing pay-per-use capacity available when wanted at list with a break-even above 50%, or a server quotation above the flip multiples of Proposition 2, would refute it.

**Table 21.5: Price per accelerator-hour by sourcing form (retrieved 4 December 2026; USD unless stated)**

| Form and provider | Accelerator and per accelerator-hour | Term | What is included | Grade | Source |
|---|---|---|---|---|---|
| Hyperscaler on-demand, AWS p5, us-east-1 | H100 6.88 (55.04 per 8-GPU instance-hour); Stockholm 7.36 | None | Instance only; storage, transfer, support and tax extra | E3 | ([2121, AWS, 2026](29_references.md#source-2121)) |
| Hyperscaler on-demand, Azure ND H100 v5 | East US 12.29; Sweden Central 15.98 (list unchanged since 1 December 2023) | None | Instance; retail list | E3 | ([2123, Microsoft, 2026](29_references.md#source-2123)) |
| Hyperscaler on-demand, Azure ND H200 v5 and AWS Stockholm | Azure Sweden Central H200 13.78; AWS Stockholm p5en H200 8.47 (us-east-1 7.91), p6-b200 B200 17.91 (us-east-1 14.24) | None | Instance only | E3 | ([2123, Microsoft, 2026](29_references.md#source-2123)) ([2121, AWS, 2026](29_references.md#source-2121)) |
| Hyperscaler on-demand, Google a3-highgpu-8g | H100 11.06 (region presumed us-central1) | None | GPUs, vCPU, memory and local SSD bundled | E3 | ([2126, Google Cloud, 2026](29_references.md#source-2126)) |
| Hyperscaler committed | AWS p5 3-year all upfront 2.59; Azure H100 East US 1-year 7.87, 3-year 5.40, 5-year 4.92; Google a3-highgpu 3-year 4.86 | 1 to 5 years | As above; prepayment on some | E3 | ([2121, AWS, 2026](29_references.md#source-2121)) ([2123, Microsoft, 2026](29_references.md#source-2123)) ([2126, Google Cloud, 2026](29_references.md#source-2126)) |
| Hyperscaler fixed period, AWS Capacity Blocks | p5 H100 5.97; p5en H200 7.90; p6-b200 B200 14.21 | Reserved block | Reservation fee; operating-system fee separate | E3 | ([2122, AWS, 2026](29_references.md#source-2122)) |
| Contract offers used for the committed-offer ratios (text after Table 21.3) | Google a3-ultragpu 3-year H200 4.65; Google a4-highgpu 3-year B200 7.09 (column assignment inferred); Azure ND H200 v5 Sweden Central 3-year 6.86; AWS Capacity Blocks p5e H200 6.87 | 3 years or fixed period | Google region presumed; Azure term total divided by hours | E3 | ([2126, Google Cloud, 2026](29_references.md#source-2126)) ([2123, Microsoft, 2026](29_references.md#source-2123)) ([2122, AWS, 2026](29_references.md#source-2122)) |
| Neocloud on-demand, CoreWeave | H100 8.07; H200 8.14; B200 14.38 per GPU, the inference-platform figure (8-GPU instance USD 64.56, 65.12, 115.04) | None; committed up to 60% lower, prices not public | 8-GPU node with 128 vCPUs and 2,048 GB | E3 | ([2128, CoreWeave, 2026](29_references.md#source-2128)) |
| Neocloud on-demand, Nebius | H100 4.50; H200 5.40; B200 8.50; preemptible from 0.79 | None | Per GPU; egress free | E3 | ([2130, Nebius, 2026](29_references.md#source-2130)) |
| Neocloud on-demand, Lambda | H100 4.59; B200 7.69 (8-GPU) | None | Tax extra | E3 | ([2129, Lambda, 2026](29_references.md#source-2129)) |
| European provider, OVHcloud and Scaleway (EUR) | OVHcloud H100 EUR 2.80, H200 EUR 5.25; Scaleway H100 EUR 3.17 | None | OVHcloud excluding VAT; Scaleway's tax treatment not stated | E3 | ([2131, OVHcloud, 2026](29_references.md#source-2131)) ([2132, Scaleway, 2026](29_references.md#source-2132)) |
| Neocloud index, Silicon Data (SDH100RT) | H100 3.19 on 4 December 2026; H200 3.76; B200 7.64 | Standardised for term, scale and interconnect | Basis-adjusted index, not a transaction record | E5 | ([2119, Silicon Data, 2026](29_references.md#source-2119)) |
| SemiAnalysis, H100 one-year contract | 1.70 in October 2025; 2.35 in March 2026 | 1 year | Survey of more than 100 participants, 25th to 75th percentile | E5 | ([2115, Nishball et al., 2026](29_references.md#source-2115)) |
| This chapter's model, own and colocated (EUR) | H200 1.17; B200 1.83 (USD 1.34, 2.11) | 5-year life | Not a price: modelled cost at 100% of paid hours | E5 inputs | Table 21.2 |

Lists are not transaction prices.

**The spread is a factor of several, on different definitions.** H100 on-demand lists run from about USD 3.2 (OVHcloud, EUR 2.80) to USD 15.98 (Azure Sweden Central) against a neocloud index of USD 3.19, about five times; within one index the tiers differ by about 2.7 to 3.0 times in April and May 2026 ([2120, Silicon Data, 2026](29_references.md#source-2120)) (E5).

**Two index series rose after late 2025; the composite and Azure's H100 list did not.** The one-year contract index went from its low of USD 1.70 in October 2025 to 2.35 in March 2026, up 38%, with on-demand capacity "sold out across all GPU types" in the same article ([2115, Nishball et al., 2026](29_references.md#source-2115)) (E5). Silicon Data's neocloud index rose 57% in the year to USD 3.08 on 29 November 2026, from USD 1.96, against a forward curve of USD 1.58 ([2134, Silicon Data, 2026](29_references.md#source-2134)) (E5, the vendor on its own curve). The hyperscale-weighted composite, down from USD 6.62 in 2023 to 2.79 in July 2025, was flat to March 2026 at 2.80 ([2136, SemiAnalysis, 2026](29_references.md#source-2136)) (E5). Azure's H100 list is unchanged since 1 December 2023; no time series of the AWS or Google lists was retrieved.

**The break-even.** a* is 25% against Nebius on-demand, 22% against OVHcloud's H200, 17% against the AWS p5en list in us-east-1 (16% in Stockholm) and 10% against Azure Sweden Central's H200 ([2121, AWS, 2026](29_references.md#source-2121)) ([2123, Microsoft, 2026](29_references.md#source-2123)); in u terms each is multiplied by b. On-demand capacity must exist when wanted; the same article reported that it did not in March 2026. Against committed rent there is no a*: the choice is who bears the idle hours. A reserved price at a fraction c of on-demand pays above u = c: Azure's three-year H100 price at 43.9% of list needs 44% use ([10, Nordqvist, 2026](29_references.md#source-10)) ([2123, Microsoft, 2026](29_references.md#source-2123)).

## Proposition 4: the accounting life and the economic life differ, and both can be wrong

Proposition 4 states that a depreciation life is an estimate, that disclosed lives differ and change, and that the evidence on economic life supports both "too slow" and "too fast". A documented collapse in Hopper re-letting prices once Rubin-class systems ship in volume, or renewals above original prices for further quarters, would support one side only.

Seven of the eight filers in Table 21.6 report under US GAAP (ASC 360 and ASC 250 were not opened); OVHcloud reports under IFRS, where IAS 16.51 requires residual value and useful life to be reviewed at least each year-end ([2114, IFRS Foundation, 2026](29_references.md#source-2114)) (E2). The effects are on different measures and years and are not netted.

**Table 21.6: Server and network depreciation practice as filed (filings 2023 to 2026; all E2)**

| Company and life in latest filing | Change | Effect as the company quantifies it | Measure | Share removed (author's arithmetic) | Source | Limitation |
|---|---|---|---|---|---|---|
| Alphabet: servers and network "generally" 6 years | January 2023: servers 4 to 6, certain network 5 to 6 | USD 3.9 billion lower; net income USD 3.0 billion higher | Depreciation expense; net income | 24.6% | ([2101, Alphabet Inc, 2026](29_references.md#source-2101)) ([2102, Alphabet Inc, 2024](29_references.md#source-2102)) | Base 2023 depreciation USD 11.9 billion plus the effect; no operating-income figure filed |
| Microsoft: servers and network 2 to 6 years | 1 July 2022: 4 to 6 | FY2023 USD 3.7 billion higher; net income USD 3.0 billion higher | Operating income; net income | 25.2% | ([2103, Microsoft, 2026](29_references.md#source-2103)) ([2104, Microsoft, 2023](29_references.md#source-2104)) | Assumes the whole operating-income effect is depreciation; base FY2023 depreciation USD 11.0 billion; the filing does not say which assets sit at which end of the range |
| Oracle: servers and networking 6 years | 1 June 2024: 5 to 6 (4 to 5 in FY2023) | FY2025 USD 733 million lower; FY2023 USD 434 million lower | Operating expenses | 15.8% | ([2109, Oracle Corporation, 2026](29_references.md#source-2109)) ([2110, Oracle Corporation, 2025](29_references.md#source-2110)) | Base FY2025 depreciation USD 3.9 billion plus the effect; carrying value at 31 May 2024 |
| Amazon: 5 to 6 years | 1 January 2024: servers 5 to 6; 1 January 2025: a subset 6 to 5 | 2024 USD 3.2 billion lower; 2025 USD 1.4 billion higher, net income USD 1.0 billion lower, mainly AWS | Depreciation and amortisation; net income | Not computed | ([2105, Amazon, 2026](29_references.md#source-2105)) ([2106, Amazon, 2025](29_references.md#source-2106)) | No server base filed; the subset's size is not stated; about USD 920 million of accelerated depreciation and related charges for early retirements in Q4 2024 |
| Meta: servers and network 5 to 5.5 years | 1 January 2025: most to 5.5 | 2025 USD 2.92 billion lower; net income USD 2.59 billion higher | Depreciation expense; net income | 17.9% | ([2107, Meta, 2026](29_references.md#source-2107)) | Effect covers assets in service at 31 December 2024 only; base USD 13.36 billion includes 2025 additions |
| CoreWeave: technology equipment 6 years | 1 January 2023: 5 to 6 | 2023 USD 20 million lower | Total expenses | 16.5% | ([2111, CoreWeave & Inc, 2026](29_references.md#source-2111)) | Base USD 101 million is 2023 depreciation; the share is of depreciation, not of total expenses; small fleet; GPUs not broken out |
| Nebius: servers and network 4 years; extension to 5 years under consideration | January 2026: assessment concluded 4 to 5; management "is considering the application" from 1 January 2026 | *Expected*: about USD 167.6 million lower 2026 depreciation | Depreciation | Not computed | ([2113, Nebius Group N.V, 2026](29_references.md#source-2113)) | A forecast in the filing, not an outcome; no base filed; US GAAP |
| OVHcloud: servers 5 years (IFRS) | None found | Not applicable | Not applicable | Not applicable | ([2118, OVHcloud, 2025](29_references.md#source-2118)) | A general cloud provider; GPUs not broken out |

Six filers extended a server life (Alphabet, Microsoft, Oracle, Amazon, Meta, CoreWeave) and Nebius is considering it. Five of the six filed a base (Amazon did not), and for these the extensions cut the charge by 15.8% to 25.2%, assuming the filed reduction is the whole difference; the bases differ. Meta writes off buildings over 25 to 30 years against 5 to 5.5 for servers ([2107, Meta, 2026](29_references.md#source-2107)) (E2), an accounting fact, not a test of T3. The filings state policy, not economic life.

**The case that books depreciate too slowly.** Amazon shortened a subset from six to five years because of "the increased pace of technology development, particularly in the area of artificial intelligence and machine learning" ([2105, Amazon, 2026](29_references.md#source-2105)) (E2), and booked about USD 920 million of accelerated depreciation for servers retired early ([2106, Amazon, 2025](29_references.md#source-2106)) (E2). On efficiency, an H100 processes 900,000 tokens a second per provisioned megawatt and a B200 2.8 million on gpt-oss-120b, at one interactivity level, on TDP-based power ([2184, SemiAnalysis, 2025](29_references.md#source-2184)) (E1 as a benchmark reading, E5 power basis). On those figures (the author's arithmetic) a megawatt of H100 yields about a third of the tokens of a B200 megawatt. Epoch found a median of 3.9 years (range 2.3 to 4.5) from a chip's release to the publication of the last frontier model trained on it, for chips from the V100 on, and 2.7 years with older chips ([2117, Ember, 2025](29_references.md#source-2117)) (E5).

**The case that books depreciate too fast, or about right.** CoreWeave said on 10 November 2026 that Ampere and Hopper pricing rose 30 to 50% quarter on quarter in Q3 and stood above original contract prices ([2112, CoreWeave & Inc, 2026](29_references.md#source-2112)) (E4, a lessor on its call), and on 11 August 2026 that it had signed an A100 contract into 2029 for a SKU introduced in 2020 ([2124, CoreWeave & Inc, 2026](29_references.md#source-2124)) (E4). SemiAnalysis reports H100 contracts renewed at the rate signed two to three years earlier ([2115, Nishball et al., 2026](29_references.md#source-2115)) (E5). Epoch's measure is frontier training, not service life. In the author's reading both can hold: a GPU can leave frontier training and be re-let for inference.

**What the evidence settles.** Little. CoreWeave's statements describe a supply-constrained quarter, and its committed contracts averaged about five years at 31 December 2025 against a six-year book life ([2111, CoreWeave & Inc, 2026](29_references.md#source-2111)) (E2). An impairment test would catch a life that is too long (IAS 36 and ASC 360-10 were not opened). Whether Hopper rents hold when Rubin-class systems ship in volume is *speculation* ([2153, NVIDIA Corporation, 2026](29_references.md#source-2153)) (E4).

## Proposition 5: the record shows where debt and customer concentration sit at one lessor, and the backlog beside them

Proposition 5 states that the filings read (one lessor's and two vendors', not other neoclouds') show rented capacity resting on secured debt and customer concentration at one supplier, with a contracted backlog beside them, and show no foreclosure of GPU-backed debt. A verified foreclosure or operator insolvency before the as-of date would refute it.

**Secured debt.** CoreWeave reported recourse debt of USD 41,600 million and non-recourse debt of USD 5,273 million at 30 September 2026, at effective rates of 9% to 15% on its recourse facilities. The DDTL 5.0 facility is sized on "the depreciable cost of graphics processing unit servers"; no loan-to-value is stated. Net interest expense was USD 846 million on revenue of USD 3,661 million in the quarter, and two unnamed customers were 24% and 30% of revenue ([2138, CoreWeave & Inc, 2026](29_references.md#source-2138)) (E2).

**The lessor's counter-evidence.** The same filing records USD 132.3 billion of unsatisfied performance obligations, 36% expected to be recognised within 24 months, 38% in months 25 to 48 and the rest by month 86 ([2138, CoreWeave & Inc, 2026](29_references.md#source-2138)) (E2), and its 10-K records committed contracts averaging about five years at 31 December 2025, when the backlog was USD 60.7 billion ([2111, CoreWeave & Inc, 2026](29_references.md#source-2111)) (E2). That is contracted revenue not yet delivered, net of estimated variable consideration, not cash, and the filing defines it as amounts that may not be recognised owing to delivery delays; it is the lessor's answer to the debt. The filings contain no verified foreclosure or insolvency.

**Vendors and guarantees.** NVIDIA's filing records guarantees capped at USD 105 billion for leases for an OpenAI affiliate ([2167, NVIDIA Corporation, 2026](29_references.md#source-2167)) (E2). Meta has maximum residual-value guarantees of USD 41.5 billion on two data-centre ventures and no liability ([2108, Meta, 2026](29_references.md#source-2108)) (E2).

## Proposition 6: optionality has a price, and it can be read from lists

Proposition 6 states that the option to release hours is bought at a price readable, as an upper bound, as the ratio of on-demand to committed rent, 1.27 to 2.66 on hyperscaler lists, 1.07 to 1.08 within Silicon Data's index and 1.11 to 1.44 between a neocloud list and that index (two sources), and that none of the price lists retrieved prices location or sovereignty beyond region differences. A list that prices a sovereign region separately would refute it.

For the H100, AWS p5 on-demand (USD 55.04 an instance-hour) is 2.66 times the three-year all-upfront price (USD 543,866 over 26,280 hours, 20.69 an hour) and 2.31 times the three-year no-upfront price (23.777), and 1.27 times its one-year convertible no-upfront price (43.344); Google's a3-highgpu one-year commitment is 30.6% below on-demand, 1.44 times; Azure East US is 2.28 times the three-year and 1.56 times the one-year price ([2121, AWS, 2026](29_references.md#source-2121)) ([2126, Google Cloud, 2026](29_references.md#source-2126)) ([2123, Microsoft, 2026](29_references.md#source-2123)) (E3). Each ratio exceeds the price of optionality: it includes a volume commitment and, where paid up front, financing, so it is an upper bound. The no-upfront figures are the closest to financing-neutral: 2.31 for three years and 1.27 to 1.56 for one year, the lower ratios belonging to the shorter terms. In the neocloud market the ratios are smaller. Nebius's B200 at USD 8.50 against Silicon Data's term-standardised 7.64 is 1.11, and 1.44 for the H200: cross-source comparisons, with the term of the index unstated, not term prices. Within the index the discount for 36 months was 7% below spot at the end of November 2026 against 22% a year earlier, a ratio of 1/0.93 = 1.08 from the vendor's rounded 7% (3.08 / 2.88 = 1.069 from the quoted prices) against 1.28 ([2134, Silicon Data, 2026](29_references.md#source-2134)) (E5). Egress is free at Nebius and not charged at CoreWeave ([2130, Nebius, 2026](29_references.md#source-2130)) ([2128, CoreWeave, 2026](29_references.md#source-2128)) (E3); hyperscaler egress was not retrieved.

In the lists retrieved, location appears only as region differences: AWS Stockholm on-demand is 7.0% above us-east-1 for p5 and 25.7% for p6-b200, Azure Sweden Central 30% above East US for the H100 size ([2121, AWS, 2026](29_references.md#source-2121)) ([2123, Microsoft, 2026](29_references.md#source-2123)) (E3, percentages the author's arithmetic). None of the price lists retrieved prices a sovereign region separately and no provider statement of a premium was found; the 3.55 times of Azure Sweden Central over Nebius bundles region, service and brand. T5 is open on its disconfirmer, priced for term and region on price lists and an index; sovereignty and lock-in are not priced. Second sources and a second site were not examined.

## Proposition 7: in Europe life-cycle costing requires the cost method to be disclosed, and public funding is a ceiling, not a price

Proposition 7 states that where an authority assesses cost by life-cycle costing, Article 68(2) requires it to disclose its method, that funding shares are ceilings and that the State-aid position of compute funding is not established in the record. A Directive provision prescribing a depreciation life, a funding act fixing a price per accelerator, or a Commission statement on the State-aid treatment of EuroHPC funding would refute it.

**Procurement.** Directive 2014/24/EU, consolidated at 1 January 2026, sets thresholds for supply and service contracts of EUR 140,000 for central government and EUR 216,000 for sub-central authorities, net of VAT, for 2026 and 2027 under Delegated Regulation (EU) 2025/2152 ([2171, European Union, 2014](29_references.md#source-2171)) ([2125, European Commission, 2025](29_references.md#source-2125)) (E2). Article 67(2) allows award on price or cost, and Article 68 life-cycle costing covers acquisition, use (energy), maintenance and end-of-life costs; where an authority assesses cost that way, Article 68(2) requires the documents to state data and method. The Directive prescribes no depreciation life, discount rate or utilisation. Lag (2016:1145) 19 a kap. 2 § allows direct award below SEK 700,000 ([2172, Sveriges riksdag, 2016](29_references.md#source-2172)) (E2).

**Sovereignty.** The Commission's Cloud Sovereignty Framework, version 1.2.1, defines assurance levels SEAL-0 to SEAL-4; the SEAL is a minimum, and a sovereignty score enters the quality score ([2173, European Commission, 2025](29_references.md#source-2173)) (E2, an instrument for one tender). The April 2026 award of four contracts, up to EUR 180 million over six years, required SEAL-2; three awardees reached SEAL-3 and one SEAL-2, and no price premium is published ([2174, European Commission, 2026](29_references.md#source-2174)) (E4).

**Public funding.** Regulation (EU) 2024/1732 lets the Union contribution cover up to 50% of acquisition and 50% of operating costs of AI-optimised supercomputers ([2175, Council of the European Union, 2024](29_references.md#source-2175)) (E2); Regulation (EU) 2026/150 covers up to 17% of capital expenditure on the computing infrastructure of an AI gigafactory ([2176, Council of the European Union, 2026](29_references.md#source-2176)) (E2). These are ceilings. Mimer in Linköping has a total budget of EUR 29.76 million ([2143, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-2143)) (E2), with its system *expected* in 2027 ([2116, EuroHPC JU, 2026](29_references.md#source-2116)) (E2); no GPU count is stated, so no price per accelerator follows. The programme's access pages differ on who is free of charge ([2139, EuroHPC JU, 2026](29_references.md#source-2139)) ([2116, EuroHPC JU, 2026](29_references.md#source-2116)); the programme must confirm which applies to a regional authority.

**State aid.** Article 107(1) TFEU declares incompatible State aid that distorts competition and affects trade between Member States, and Article 107(3)(b) and (c) allows compatible aid ([2177, European Union, 2016](29_references.md#source-2177)) (E2). The record holds no Commission statement on the State-aid treatment of EuroHPC funding or AI-factory co-funding, and the chapter takes no position.

## What this means

These are the author's conclusions. Propositions 1 and 7 hold as stated. Proposition 2 holds as structure, on E5 inputs: capital terms outrank electricity, and u is the first measurement. Proposition 3 holds in a weak form: the model cannot separate an omitted cost from a scarcity premium. Proposition 4 holds in its first half and is open in its second; the model's zero residual value is conservative for owning. Proposition 5 describes where one lessor's debt and customers sit, with its backlog beside them; the filings show no distress. Proposition 6 prices term and region from lists, as an upper bound on optionality, and is open for sovereignty and lock-in.

A token-ledger entry has to carry its model, life, u definition, anchor round and submitter, and sourcing form; the unknown the sensitivity does not cover is the price of capacity when the generation turns. An entry must name the model: at u = 60% the same system costs EUR 0.0685 for Llama 2 70B and EUR 5.48 for the 405B. T0 is open: not tested in this chapter, because the model prices a server as one block. T2 is open on its disconfirmer, which was not run. T3 is open: the accounting fact is not a test, and delivery time is untested. T5 is open on its disconfirmer, priced for term and region on price lists and an index; sovereignty and lock-in are not priced.

### Practical guide: a cost-per-token review

**Purpose.** To establish, for one workload and sourcing decision, the cost per million tokens as a function of utilisation, with assumptions recorded.

**Roles.** The capacity owner holds the record and u; the architect the unit and anchor; the finance partner life and cost of capital; the procurement lead prices and life-cycle costing data (Directive 2014/24/EU Article 68(2), where used); the third-party risk manager concentration and exit.

**Steps.**

1. Fix the unit: model, precision, context, latency limits, tokens per second per user, input tokens priced or not; record it as a TKL entry.
2. Take the anchor from an audited Server-scenario result, with round, precision and submitter; apply a realisation factor from your own load test.
3. Measure u for 30 days per pool; record driver utilisation beside it, not for cost.
4. Price every sourcing form on one boundary, with date, term and exclusions, and the optionality (on-demand over committed rent, exit cost).
5. Compute cost per million tokens at the measured u, 30% and 90%, a* and u* against each rent form, and the flip multiple of capex.
6. Run Table 21.4 with your own ranges.
7. Set a review date (default 90 days) and triggers: a 20% move in a rent index, a new benchmark round, a supplier notice.

**Definition of done.** The record names the unit, anchor round and submitter, measured u, life and range tried, every price with date and term, break-even, flip multiple, optionality ratios and exit cost, is signed by the capacity owner and the finance partner, and has a review date.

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
sourcing:
  chosen: hosted per-token service (conditional on an eligible supplier)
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
  budget_eur_per_month: 1500          # assumption, output tokens only
  eur_per_million_output_tokens_max: 0.75   # budget / 2,000 million tokens a month
  reference_price: hosted list USD 0.60 = EUR 0.52 (market reference only, not an eligible option)
  boundary: output tokens only, excluding input tokens and VAT
review:
  by: 2027-03-31
  triggers: [rent index moves 20 percent, new MLPerf round for the model class, model retired by supplier]
grades: {anchor: E1, server_price: E5, hosted_price: E3, fx: assumption}
```

### Across the usage modes

The table is the book's reading, not a finding.

| Mode | How cost arises (the book's reading) | Which lever the buyer holds |
|---|---|---|
| Mode 0 Ambient AI | A licence or device cost; capacity is the vendor's and u is not visible | Vendor choice at renewal; no cost-per-token control |
| Mode 1 Conversational assistants | Seat or metered tokens at a provider's list price; the provider carries utilisation | Plan tier, a second provider, the budget envelope |
| Mode 2 Embedded workplace assistants | Usually bundled into a suite price, so token cost may not be itemised | Renewal terms and exit |
| Mode 3 Agentic work tools | Bursty use; billed reasoning and tool-loop tokens multiply the output count (reported by providers; see the reasoning-token result after Table 21.4) | Usage caps, a fallback model, commitments sized below peak |
| Mode 4 Built AI applications | A choice among hosted, committed and owned capacity; the measured u determines which is cheapest | Sourcing form, term, measured u, portability |
| Mode 5 Autonomous production agents | Continuity needs capacity that is reserved, so idle hours are paid for | Reserved capacity sized to the floor, a tested second path |

### Nordvik Region and Hansa Mutual

*Illustrative: every figure below is an assumption or a model output at the inputs of Table 21.2, not a quotation and not a fact about either organisation. The profiles give no demand volumes. The power prices are published for 8 to 17 MW consumers and are the nearest indication.*

**Nordvik Region** uses a regional shared-services platform, a public cloud contract and a national or EuroHPC allocation for its heaviest work. Assume (A) 2 billion output tokens a month on a 120B-class open-weight model (TKL-NR-2101) and a budget of EUR 1,500 a month. One 8x B200 server at the gpt-oss-120b anchor produces 324.7 million tokens an hour, 237.1 billion a month, so u = 0.84%. Its own cost is EUR 14.674 x 730 = EUR 10,712 a month, EUR 5.36 per million tokens, against a hosted list output price of USD 0.60 (EUR 0.52), about EUR 1,043 a month before input tokens. Owning breaks even with that price at u = 8.7%, ten times the assumed demand. The price is a market reference only: its supplier is not an eligible option given Nordvik's residency constraint, and no EU-hosted price was retrieved. If an eligible EU-hosted per-token service is available at or below EUR 0.75 per million tokens, the form is hosted and the trigger is a rise in demand of about seven times (u* of 6.0%) at that price and ten times at the reference price; otherwise the options are the regional platform or the public cloud contract, whose Table 21.5 lines are not priced here.

At about EUR 12,500 a year the hosted option is below the EUR 216,000 sub-central threshold of Directive 2014/24/EU, Article 4, so its award rules do not apply. Swedish law applies instead: Lag (2016:1145) 19 a kap. 2 § allows direct award where the estimated value, calculated under the Act's valuation rules, is below SEK 700,000. The owned option, about EUR 129,000 a year, would pass EUR 216,000 within two years.

**Hansa Mutual** runs its agents and assistants on a commercial cloud inside the Union, priced by the cloud lines of Table 21.5, and a fixed-size inference estate for regulated workloads in German colocation space, priced here per claim handled, TKL-HM-2101. Compute for entities outside the Union is a separate arrangement under export-control review (the dependency register is in Chapter 20); this model prices the colocation estate only. Assume (A) the estate carries the regulated share of claims assessment on two 8x B200 servers, 4 million claims a year and 200,000 output tokens a claim including reasoning and tool-loop steps, on the DeepSeek-R1 anchor of Table 21.2 (56,121.3 tokens/s, MLPerf v6.1, CoreWeave), a benchmark workload and not a model recommendation ([2180, MLCommons, 2026](29_references.md#source-2180)). Capacity is 3,539.7 billion tokens a year and demand 800 billion: u = 22.6%. The base is colocation at EUR 145 per kW-month on provisioned power (A, power added). At the German power price the own cost is EUR 279,942 a year excluding taxes and EUR 295,265 including them, EUR 0.0700 and EUR 0.0738 a claim; the owned-facility variant is in Table 21.7.

Pay-per-use rent at the Nebius B200 list is EUR 234,137 a year, EUR 0.0585 a claim, for a renter with no headroom (b = 1.0); the sign of the gap depends on b (Table 21.7). At b = 0.8 the break-even u* is 21.6% to 22.8% (colocation base) against Hansa's 22.6%, so the colocation result is within EUR 13,000 of zero. The 10% uplift that stands for staff is about EUR 12,700 to 13,400 per server-year on this colocation base (EUR 25,000 to 27,000 for two servers; EUR 11,700 on the Table 21.2 base), author's arithmetic and an assumption, so the sign lies inside the model's uncertainty. Committed index rent (E5) is paid for every hour, so headroom does not enter it: the owner is cheaper in every case, at EUR 295,265 against EUR 931,150 a year for the same two servers, and against EUR 465,575 even for one committed server, which would carry the 800 billion tokens only at a headroom of 0.75. The gap rests on assumed inputs; pay-per-use rent does not buy residency or exit control, so the gap is not the price of control.

**Table 21.7: Hansa Mutual, own cost minus pay-per-use rent, EUR a year (illustrative; positive means rent is cheaper)**

| Renter headroom b | Colocation, German power excluding taxes | Colocation, including taxes | Owned facility, excluding taxes | Owned facility, including taxes |
|---|---|---|---|---|
| 1.0 | +45,805 | +61,128 | +37,455 | +52,778 |
| 0.8 | -12,729 | +2,594 | -21,079 | -5,756 |
| 0.75 | -32,241 | -16,918 | -40,590 | -25,267 |

The research cluster is not priced; the model does not cover **W1 Train**.

## Summary

The token ledger's last term, euro per million tokens, is built here from the cost layers of **L1 Silicon** to **L5 Energy**, staff and capital, for **W2 Prefill** and **W3 Decode**. In the book's model about two thirds of own cost per token is capital recovery; electricity is 6.7 to 7.1% at the Swedish price excluding taxes and 15.5 to 16.2% at the German price including taxes. Cost per token is proportional to 1/u by construction. "Utilisation" names five quantities; driver utilisation and SM activity differ by 2.4 to 2.5 times in two measured clusters, and no source measures billable utilisation beside them. A token-ledger entry must carry the model, round, submitter, life, u definition and sourcing form.

Owning equals pay-per-use rent at 25% of paid hours with load for a renter with no headroom (u* of 25%) and at 20% at headroom 0.8; across pay-per-use lists the break-even is 10% to 27%, moving with the server price and the cost of capital. Against committed rent there is no break-even: index rent is 2.8 to 3.6 times the modelled own cost and committed offers 1.9 to 6.7 times, and the model cannot tell an omitted cost from a scarcity premium. For Hansa Mutual the sign of the gap against pay-per-use rent turns on the renter's headroom and lies within the model's staff assumption; against committed index rent the owner is cheaper. Six filers extended a server life, five of them with a filed base, Nebius is considering it, and Amazon shortened a subset; the filings state no economic life, and the evidence on books too slow and too fast points both ways. One lessor's debt and customers are concentrated, with a contracted backlog beside them and no verdict in the filings.

On-demand rent was 1.27 to 2.66 times committed offers on hyperscaler lists, an upper bound on the price of optionality, and the three-year discount in the neocloud index fell from 22% to 7% in a year, a ratio of 1.07 to 1.08. T0 is open: not tested in this chapter, because the model prices a server as one block. T2 is open on its disconfirmer, which was not run. T3 is open: the accounting fact is not a test, and delivery time is untested. T5 is open on its disconfirmer, priced for term and region on price lists and an index; sovereignty and lock-in are not priced. In Europe, where an authority assesses life-cycle cost, Article 68(2) of Directive 2014/24/EU requires the method to be disclosed, funding shares are ceilings, and the State-aid position of compute funding is not established. Chapter 22 sets out the obligations that bear on these choices.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Operations.* The Transformed Architecture, Book 10. ([10, Nordqvist, 2026](29_references.md#source-10))
3. **Michael, A. and Cottier, B. (Epoch AI) (2026).** *Servers account for 60% of the total cost of ownership of a one-gigawatt AI data center.* Epoch AI Data Insight, 14 May 2026. ([2150, Michael et al., 2026](29_references.md#source-2150))
4. **Cottier, B., Rahman, R., Fattorini, L., Maslej, N., Besiroglu, T. and Owen, D. (2024).** *The rising costs of training frontier AI models.* arXiv:2405.21015 (v2, 7 February 2025). ([2141, Cottier et al., 2024](29_references.md#source-2141))
5. **Pilz, K. F., Sanders, J., Rahman, R. and Heim, L. (2025).** *Trends in AI Supercomputers.* arXiv:2504.16026 (v2, 23 April 2025). ([2152, Pilz et al., 2025](29_references.md#source-2152))
6. **Eurostat (2026).** *Electricity prices for non-household consumers - bi-annual data* (dataset nrg_pc_205; data updated 19 October 2026). Eurostat dissemination API. ([2145, Eurostat, 2026](29_references.md#source-2145))
7. **CBRE (2026).** *Data centre capacity pricing in Europe set for double-digit growth amid supply constraints.* CBRE press release, 14 May 2026. ([2149, CBRE, 2026](29_references.md#source-2149))
8. **Donnellan, D. et al. (Uptime Institute) (2025).** *Uptime Institute Global Data Center Survey 2025.* Uptime Institute Keynote Report 180, July 2025. ([2147, Donnellan et al., 2025](29_references.md#source-2147))
9. **Grattafiori, A. et al. (Meta) (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([2140, Grattafiori et al., 2024](29_references.md#source-2140))
10. **Hu, Q. et al. (Shanghai AI Laboratory) (2024).** *Characterization of Large Language Model Development in the Datacenter.* arXiv:2403.07648 (v2, 3 April 2024). ([2156, Hu et al., 2024](29_references.md#source-2156))
11. **Xiang, Y. et al. (2025).** *Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market.* Alibaba Group and Peking University (SOSP 2025). ([2158, Xiang et al., 2025](29_references.md#source-2158))
12. **MLCommons (2026).** *MLPerf Inference Rules (inference_rules.adoc).* MLCommons. ([2182, MLCommons, 2026](29_references.md#source-2182))
13. **MLCommons (2025).** *MLPerf Inference v5.1 results (inference_results_v5.1, summary_results.json).* MLCommons. ([2181, MLCommons, 2025](29_references.md#source-2181))
14. **MLCommons (2026).** *MLPerf Inference v6.1 results (inference_results_v6.1, summary.csv).* MLCommons. ([2180, MLCommons, 2026](29_references.md#source-2180))
15. **NVIDIA (2026).** *NVIDIA DGX B200.* NVIDIA Corporation. ([2190, NVIDIA, 2026](29_references.md#source-2190))
16. **NVIDIA (2026).** *H100 GPU.* NVIDIA Corporation. ([2187, NVIDIA, 2026](29_references.md#source-2187))
17. **NVIDIA (2026).** *H200 GPU.* NVIDIA Corporation. ([2188, NVIDIA, 2026](29_references.md#source-2188))
18. **Patel, D. and Nishball, D. (SemiAnalysis) (2025).** *H100 vs GB200 NVL72 Training Benchmarks.* SemiAnalysis newsletter, 20 August 2025. ([2151, Patel et al., 2025](29_references.md#source-2151))
19. **Nebius (2026).** *AI Cloud pricing.* Nebius Group N.V. ([2130, Nebius, 2026](29_references.md#source-2130))
20. **Silicon Data (2026).** *H100 Rental Price Index (Neo-Cloud, SDH100RT).* Silicon Data. ([2119, Silicon Data, 2026](29_references.md#source-2119))
21. **CoreWeave, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 12 November 2026). U.S. Securities and Exchange Commission. ([2138, CoreWeave & Inc, 2026](29_references.md#source-2138))
22. **SemiAnalysis (2026).** *InferenceX v2: NVIDIA Blackwell vs AMD vs Hopper.* SemiAnalysis. ([2185, SemiAnalysis, 2026](29_references.md#source-2185))
23. **Together AI (2026).** *Together AI pricing.* Together AI. ([2192, Together AI, 2026](29_references.md#source-2192))
24. **DeepInfra (2026).** *openai/gpt-oss-120b.* DeepInfra. ([2194, DeepInfra, 2026](29_references.md#source-2194))
25. **OpenAI (2026).** *Reasoning models.* OpenAI API documentation. ([2195, OpenAI, 2026](29_references.md#source-2195))
26. **Amazon Web Services (2026).** *AWS Price List Bulk API, Amazon EC2 offer file, regions us-east-1 and eu-north-1 (publicationDate 2026-12-03T19:01:39Z).* Amazon Web Services. ([2121, AWS, 2026](29_references.md#source-2121))
27. **Microsoft (2026).** *Azure Retail Prices REST API (prices.azure.com), queries on armSkuName Standard_ND96isr_H100_v5, Standard_ND96isr_H200_v5, Standard_ND96is_MI300X_v5 and Standard_ND128isr_NDR_GB200_v6, currency USD.* Microsoft Azure. ([2123, Microsoft, 2026](29_references.md#source-2123))
28. **Google Cloud (2026).** *Accelerator-optimized pricing (GPU-accelerated machines pricing).* Google Cloud. ([2126, Google Cloud, 2026](29_references.md#source-2126))
29. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML pricing.* Amazon Web Services. ([2122, AWS, 2026](29_references.md#source-2122))
30. **CoreWeave (2026).** *CoreWeave Cloud Pricing.* CoreWeave, Inc. ([2128, CoreWeave, 2026](29_references.md#source-2128))
31. **Lambda (2026).** *GPU cloud pricing: rent NVIDIA H100, H200, and B200.* Lambda, Inc. ([2129, Lambda, 2026](29_references.md#source-2129))
32. **OVHcloud (2026).** *OVHcloud public order catalogue for Public Cloud, subsidiary FR, currency EUR (api.ovh.com/1.0/order/catalog/public/cloud).* OVHcloud. ([2131, OVHcloud, 2026](29_references.md#source-2131))
33. **Scaleway (2026).** *Public product catalogue, product type instance (api.scaleway.com product-catalog v2alpha1).* Scaleway. ([2132, Scaleway, 2026](29_references.md#source-2132))
34. **Nishball, D. (2026).** *The Great GPU Shortage – Rental Capacity – Launching our H100 1 Year Rental Price Index.* SemiAnalysis. ([2115, Nishball et al., 2026](29_references.md#source-2115))
35. **Silicon Data (2026).** *H100 index, May 2026: two tiers, two regimes.* ([2120, Silicon Data, 2026](29_references.md#source-2120))
36. **Silicon Data (2026).** *GPU rental term structure, H100 and B200, Nov 2025 to Nov 2026 (note on rents against the forward curve).* Silicon Data Inc. ([2134, Silicon Data, 2026](29_references.md#source-2134))
37. **SemiAnalysis (2026).** *H100 Daily & Contract Pricing Index: GPU Spot-Contract Composite Index methodology.* SemiAnalysis. ([2136, SemiAnalysis, 2026](29_references.md#source-2136))
38. **IFRS Foundation (2026).** *International Accounting Standard 16 Property, Plant and Equipment.* IFRS Foundation. ([2114, IFRS Foundation, 2026](29_references.md#source-2114))
39. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2101, Alphabet Inc, 2026](29_references.md#source-2101))
40. **Alphabet Inc. (2024).** *Form 10-K for the fiscal year ended December 31, 2023.* U.S. Securities and Exchange Commission. ([2102, Alphabet Inc, 2024](29_references.md#source-2102))
41. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026.* U.S. Securities and Exchange Commission. ([2103, Microsoft, 2026](29_references.md#source-2103))
42. **Microsoft Corporation (2023).** *Form 10-K for the fiscal year ended June 30, 2023.* U.S. Securities and Exchange Commission. ([2104, Microsoft, 2023](29_references.md#source-2104))
43. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended May 31, 2026.* U.S. Securities and Exchange Commission. ([2109, Oracle Corporation, 2026](29_references.md#source-2109))
44. **Oracle Corporation (2025).** *Form 10-K for the fiscal year ended May 31, 2025.* U.S. Securities and Exchange Commission. ([2110, Oracle Corporation, 2025](29_references.md#source-2110))
45. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2105, Amazon, 2026](29_references.md#source-2105))
46. **Amazon.com, Inc. (2025).** *Form 10-K for the fiscal year ended December 31, 2024.* U.S. Securities and Exchange Commission. ([2106, Amazon, 2025](29_references.md#source-2106))
47. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2107, Meta, 2026](29_references.md#source-2107))
48. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2111, CoreWeave & Inc, 2026](29_references.md#source-2111))
49. **Nebius Group N.V. (2026).** *Form 20-F for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([2113, Nebius Group N.V, 2026](29_references.md#source-2113))
50. **OVHcloud (2025).** *Document d'enregistrement universel 2025 (exercice clos le 31 août 2025).* OVHcloud / Autorité des marchés financiers. ([2118, OVHcloud, 2025](29_references.md#source-2118))
51. **SemiAnalysis (2025).** *InferenceMAX open source inference benchmarking.* SemiAnalysis. ([2184, SemiAnalysis, 2025](29_references.md#source-2184))
52. **Emberson, L., Snodin, B. and Owen, D. (2025).** *Leading AI chip designs are used for around four years in frontier training.* Epoch AI. ([2117, Ember, 2025](29_references.md#source-2117))
53. **CoreWeave, Inc. (2026).** *CoreWeave Inc - Q3 2026 Earnings Call (Proofread Transcript).* CoreWeave investor relations. ([2112, CoreWeave & Inc, 2026](29_references.md#source-2112))
54. **CoreWeave, Inc. (2026).** *CoreWeave Q2 2026 Earnings Call (corrected transcript, 11 August 2026).* ([2124, CoreWeave & Inc, 2026](29_references.md#source-2124))
55. **NVIDIA Corporation (2026).** *NVIDIA Corp. (NVDA) Q2 2027 Earnings Call, 26 August 2026* (corrected transcript, FactSet CallStreet). NVIDIA investor relations. ([2153, NVIDIA Corporation, 2026](29_references.md#source-2153))
56. **NVIDIA Corporation (2026).** *Form 10-Q for the quarterly period ended July 26, 2026* (filed 26 August 2026). U.S. Securities and Exchange Commission. ([2167, NVIDIA Corporation, 2026](29_references.md#source-2167))
57. **Meta Platforms, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission. ([2108, Meta, 2026](29_references.md#source-2108))
58. **European Parliament and Council of the European Union (2014).** *Directive 2014/24/EU of 26 February 2014 on public procurement and repealing Directive 2004/18/EC* (consolidated version of 1 January 2026). Publications Office of the European Union. ([2171, European Union, 2014](29_references.md#source-2171))
59. **European Commission (2025).** *Commission Delegated Regulation (EU) 2025/2152 of 22 October 2025 amending Directive 2014/24/EU in respect of the thresholds for public supply, service and works contracts, and design contests for the years 2026-2027.* OJ L, 23.10.2025. ([2125, European Commission, 2025](29_references.md#source-2125))
60. **Sveriges riksdag (2016).** *Lag (2016:1145) om offentlig upphandling.* Svensk författningssamling. ([2172, Sveriges riksdag, 2016](29_references.md#source-2172))
61. **European Commission, Directorate-General for Digital Services (2025).** *Cloud Sovereignty Framework, Version 1.2.1 (October 2025).* European Commission. ([2173, European Commission, 2025](29_references.md#source-2173))
62. **European Commission (2026).** *Commission advances cloud sovereignty through strategic procurement.* European Commission, 17 April 2026. ([2174, European Commission, 2026](29_references.md#source-2174))
63. **Council of the European Union (2024).** *Council Regulation (EU) 2024/1732 of 17 June 2024 amending Regulation (EU) 2021/1173 as regards a EuroHPC initiative for start-ups in order to boost European leadership in trustworthy artificial intelligence.* Official Journal of the European Union, L, 19.6.2024. ([2175, Council of the European Union, 2024](29_references.md#source-2175))
64. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 of 16 January 2026 amending Regulation (EU) 2021/1173 on establishing the European High Performance Computing Joint Undertaking.* Official Journal of the European Union, L, 19.1.2026. ([2176, Council of the European Union, 2026](29_references.md#source-2176))
65. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy a New AI-Optimised Supercomputer in Sweden.* EuroHPC JU, 21 April 2026. ([2143, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-2143))
66. **EuroHPC Joint Undertaking (2026).** *Sweden (AI Factories).* European High Performance Computing Joint Undertaking. ([2116, EuroHPC JU, 2026](29_references.md#source-2116))
67. **EuroHPC Joint Undertaking (2026).** *AI Factories Access Modes.* European High Performance Computing Joint Undertaking. ([2139, EuroHPC JU, 2026](29_references.md#source-2139))
68. **European Union (2016).** *Consolidated version of the Treaty on the Functioning of the European Union, Article 107.* Official Journal of the European Union, C 202, 7.6.2016, p. 91. ([2177, European Union, 2016](29_references.md#source-2177))
