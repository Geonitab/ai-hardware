# Economics: total cost, utilisation and cost per token {#economics}

Cost per token is an hourly cost, fixed once capacity is committed, divided by the useful tokens per hour, which depend on the model, the software and how full the system is kept. This chapter builds the last term of the token ledger, euro per million tokens, from servers and network (**L1 Silicon**, **L2 Memory**, **L3 Interconnect**), the building (**L4 Facility**), power (**L5 Energy**), staff and capital, for **W2 Prefill** and **W3 Decode** at stated latency limits; **W1 Train** enters only where utilisation has been measured. It bears on T2, that the token ledger is the unit, and on the part of T5, that dependency is an architectural risk, that has a price in rent: term and region. It touches T3 only through accounting life against economic life. T3 reads: "Buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip." The chapter does not test T0, because the model prices a server as one block. Figures are as of 4 December 2026.

*Research question: What share of the cost of a million tokens is set by capital recovery and utilisation rather than by electricity or list price, and what does it cost to keep the option to rent, move or stop?*

*Answer in brief: In the book's model capital recovery is about two thirds of the own cost of a token and electricity 7% at the Swedish price excluding taxes (16% at the German price including taxes). Cost per token is proportional to 1/u, the billable utilisation, on which the record is thin. Owning beats pay-per-use rent above an occupancy of about 25% of paid hours with load; as a utilisation the break-even is 25% if the renter runs at saturation and 19% at a headroom of 0.75, and the Hansa verdict reverses between the two. Committed rent costs 2.8 to 3.6 times the modelled own cost. T2 is consistent for list price and open as stated, T3 open as stated, T5 consistent for term and region and open as stated, T0 not tested.*

![Flow diagram in which accelerators, facility and staff costs and capital recovery (set by the useful-life choice) form the hourly cost of owned capacity, cloud and neocloud list prices enter the same hourly cost, and utilisation divides that cost into euro per million tokens.](images/diagram_21_economics.png)

*Figure 21.1: How cost layers and sourcing forms meet in euro per million tokens, with utilisation as the lever and useful life as the input to capital recovery. Illustrative: the book's own arrangement of sources cited in the text.*

## What the chapter does not claim

The model is arithmetic on stated inputs and gives no price, quotation or forecast. It prices NVIDIA systems only, because no accelerator price from another vendor was found, counts output tokens only, and has no model of staff beyond an uplift, licences, lead time or residual value. [GAP: a vendor quotation or primary document for an H200 or B200 server price; the record holds only E5 estimates for an H100 server and a GB200 NVL72 rack.] It judges no company's accounting or financing, claims no sovereignty premium, and gives no legal advice.

## The cost layers and what earlier volumes established

The series supplies the demand-side rules: provisioned capacity billed whether used or not can cost more per token than on-demand use at low utilisation (*AI Governance*, Chapter 16A ([2, Nordqvist, 2026](29_references.md#source-2))), and a reservation at 60% of on-demand pays only above 60% use (*AI Operations*, Chapter 15 ([6, Nordqvist, 2026](29_references.md#source-6))).

An AI system has six cost layers: servers, network, building, energy, staff and capital. Table 21.1 sets out published shares; the rows are not comparable, each having its own boundary.

**Table 21.1: Cost-structure shares and their boundaries (as of 4 December 2026)**

| Source and scope | Shares | Boundary | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Epoch AI, 1 GW US hyperscale site, up-front capex of USD 37.9 billion | Servers 55.9%, facility 30.2%, network 13.0%, land and utility works 0.9% | Per GW of IT nameplate; GB200 NVL72 servers assumed; network is a residual | E5 | ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) | Stylised model, not a measured site; shares are the author's arithmetic on Epoch's table; servers and network together are 68.9% |
| Epoch AI, same site, annualised cost of USD 8.5 billion a year | Servers USD 5 billion (60% as headlined, 59.0% on the table); energy USD 594 million (7.0%, author's arithmetic) | IT over 5 years, facility over 14 years | E5 | ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) | The page gives USD 12 billion and USD 13 billion for the 3-year case; servers and network together are about 73% |
| Epoch AI, annual operating cost of USD 907 million | Energy 65.5%, maintenance 13.2%, labour 4.4% | 8.34 US cents per kWh, PUE 1.14, 71% power utilisation | E5 | ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) | US prices; listed items sum to USD 903 million; no European staffing figure in the record |
| Cottier et al., amortised hardware plus energy of frontier training runs | Accelerator chips 44%, rest of server 29%, interconnect 17%, energy 9% | Excludes facility, staff and maintenance | E5 | ([1165, Cottier et al., 2024](29_references.md#source-1165)) | Models up to the GPT-4 and Gemini Ultra generation |
| Cottier et al., whole cost of model development | R&D staff 29 to 49%, hardware 47 to 64%, energy 2 to 6% | Includes staff, excludes facility | E5 | ([1165, Cottier et al., 2024](29_references.md#source-1165)) | Range depends on whether equity compensation is counted |
| Network share, four definitions | 13% (Epoch, residual), 17% (Cottier, amortised), 19% (Pilz et al., of acquisition), 23% (Cottier, overhead on hardware) | Each as its author defines it | E5 | ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) ([1165, Cottier et al., 2024](29_references.md#source-1165)); ([1169, Pilz et al., 2025](29_references.md#source-1169)) | Do not mix |
| This chapter's model, own 8-GPU B200 server, per hour | Capital 68%, facility 16%, energy 6.7% (15.5% at the German price including taxes), operations uplift 9% | Server, facility share and energy at the wall | E5 inputs | Table 21.2 | Illustrative; assumptions marked in Table 21.2 |

Servers are the largest block wherever included: in Epoch's site 55.9% of up-front capex and 60% of annualised cost are servers alone, and servers with network are 68.9% and about 73% ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) (E5). Cottier et al.'s 90% for chips, server and interconnect excludes facility and staff and is not comparable. Energy is small in all three models (7.0%, 9% and 6.7%), and the network share runs from 13% to 23% by definition.

Two inputs need a European anchor. Eurostat's second-half 2025 price for non-household consumers of 70 to 150 GWh a year (about 8 to 17 MW) is EUR 0.0728 per kWh in Sweden excluding taxes and EUR 0.0917 including them; Germany's is EUR 0.1283 and EUR 0.1869 ([1166, Eurostat, 2026](29_references.md#source-1166)) (E2). A single server would not buy at these prices; they are the nearest indication. A broker puts new capacity of 20 MW or more at up to EUR 145 per kW in the other four largest European markets, period not stated ([1167, CBRE, 2026](29_references.md#source-1167)) (E5). [GAP: a European colocation rent per kW per month with its period and whether power is inside it.] Uptime's 2025 survey puts average PUE at 1.54, against Epoch's 1.14 ([834, Uptime Institute, 2025](29_references.md#source-834)) (E5).

## Proposition 1: utilisation is four different numbers

Proposition 1 states that "utilisation" names four quantities in the sources of this chapter (model-FLOPs utilisation, driver utilisation, allocation and billable utilisation), of which at least two readings are measured to differ by more than a factor of two, and that a cost per token needs one defined. A published fleet in which all four agreed within 20% would show that the gap is not general. Two further uses are left out: Epoch's 71% power utilisation (Table 21.1) is a share of facility power, not of tokens, and the "published utilisation" of Chapter 2 is delivered work over peak.

**MFU** is the share of a chip's peak arithmetic rate that the model's arithmetic uses in training: Meta reported 38 to 43% in BF16 for Llama 3 405B on up to 16,000 H100 GPUs, with more than 90% effective training time in a 54-day snapshot ([15, Llama Team, 2024](29_references.md#source-15)) (E4). The product is about 0.34 to 0.39 of peak (the author's arithmetic), from the operator that tuned the run, so an upper bound; the record holds no MFU for decode.

**Driver "GPU utilisation"** is, on the author's reading (the cited paper does not define it), the share of time a kernel runs, not how much of the chip it uses: two Shanghai AI Laboratory training clusters showed medians of 97% and 99% against SM activity of about 40%, a factor of 2.4 (SM activity is nearer to arithmetic use but is not MFU) ([1171, Hu et al., 2024](29_references.md#source-1171)) (E4). **Allocation** is hardware reserved against arriving work: in Alibaba's model marketplace 17.7% of 30,000 GPUs served 1.35% of requests ([1172, Xiang et al., 2025](29_references.md#source-1172)) (E4, the authors' own system), a third reading in a serving system. [GAP: a measured utilisation of a production decode fleet other than this one, and any fleet in which all four quantities were measured together.]

The model uses the fourth quantity, **billable utilisation u**: billable output tokens divided by the benchmark's tokens per second times the paid seconds. It folds idle hours, partial load, latency headroom and workload mismatch into one ratio, so a driver reading of 97% is compatible with a u of 30%. The anchor is the MLPerf Server scenario, the highest Poisson arrival rate meeting the 99th-percentile first-token and per-token limits ([29, MLCommons, 2026](29_references.md#source-29)) (E2); u = 100% is saturation.

## Proposition 2: cost per token is proportional to 1/u, and capital terms outrank electricity

Proposition 2 states that, for capacity the buyer owns or has committed to, cost per token is proportional to 1/u by construction, so the empirical question is the distribution of u, and that among the other inputs capital terms outrank electricity. A measured owned system whose cost varied more with the electricity price than with server price, life or cost of capital would refute it.

### The model and its inputs

The cost per hour is capital recovery, plus a facility charge on provisioned power, plus energy at the wall, scaled by an operations uplift, and is paid whether or not tokens flow. Capital recovery is the dollar price over the euro-dollar rate, times CRF(n, r) = r / (1 - (1 + r)^-n), over 8,760 hours. Cost per million tokens is the hourly cost divided by u times the million tokens the anchor produces in an hour.

**Table 21.2: Inputs of the model and their status (as of 4 December 2026)**

| Input | Value | Status | Source | Limitation |
|---|---|---|---|---|
| Throughput anchors, MLPerf Server, per 8-GPU system | Llama 2 70B: H200 fp8 34,029.4 tokens/s (v5.1, Nebius), B200 fp4 99,123 (v5.1, NVIDIA); Llama 3.1 405B B200 1,240.42 (v5.1, NVIDIA); gpt-oss-120b B200 90,204.7 (v6.1, CoreWeave); DeepSeek-R1 B200 56,121.3 (v6.1, CoreWeave; v5.1 NVIDIA 18,592.2) | E1 | ([786, MLCommons, 2025](29_references.md#source-786)) ([353, MLCommons, 2026](29_references.md#source-353)) | Per system; fp4 beside fp8 is not like for like; minimum tokens per second per user at the limit is 5.0 (Llama 2 70B), 5.7 (405B) and 12.5 (gpt-oss-120b and DeepSeek-R1); H200 anchors are v5.1 because v6.1 has no H200 row |
| Server power at load, B200 | 10.437 kW mean at the wall | E1 derived | ([786, MLCommons, 2025](29_references.md#source-786)) | Power from a Lenovo run at 99,203.9 tokens/s, throughput from NVIDIA's at 99,123: different systems, 0.08% apart |
| Provisioned power | 14.3 kW (DGX B200 maximum), 1.37 times load | E3 | ([45, NVIDIA, n.d.](29_references.md#source-45)) | Factor applied to the H200 by assumption |
| H200 server power | 7.0 kW | Assumption | ([43, NVIDIA, n.d.](29_references.md#source-43)) ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148)) | 8 x 700 W TDP (E3) x 1.25; no H100 or H200 power log in the record |
| Server price | H100-class USD 250,000; H200 the same; B200 USD 400,000 | E5, then assumptions | ([1168, Patel et al., 2025](29_references.md#source-1168)) | E5 estimate at hyperscaler volume, not a European quotation. H200 equal to H100 and B200 at 1.6 times are assumptions; 1.6 comes from the per-GPU ratio of an all-in GB200 NVL72 to an H100 (1.6 to 1.7 stated, 1.73 by arithmetic), applied to an HGX server. Epoch's server costs rest on SemiAnalysis estimates, so sources 881 and 1168 are not independent |
| Facility | Capex USD 11,433 per kW of IT; opex USD 309 per kW-year; 14 years | E5 | ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) | US taxes in opex; one cost of capital for IT and facility, where Epoch's two recovery factors imply about 6.4% and 9.2% |
| Electricity | EUR 0.0728 per kWh, Sweden, band IF, excluding taxes, 2025-S2; EUR 0.1869 Germany including taxes for the Hansa case | E2 | ([1166, Eurostat, 2026](29_references.md#source-1166)) | Published for 8 to 17 MW consumers, about 590 to 1,260 B200 servers at 10.437 kW x PUE 1.3 |
| Rent per GPU-hour | H200 USD 5.40 on-demand, 3.76 index; B200 USD 8.50, 7.64 | E3 and E5 | ([798, Nebius, 2026](29_references.md#source-798)) ([800, Silicon Data, 2026](29_references.md#source-800)) | A neocloud list and an analyst index; other offers in Table 21.5 |
| Life, cost of capital, PUE, operations uplift, headroom b, euro-dollar rate | 5 years, 8% (12% and 15% variants), 1.3, 10%, 0.75, USD 1.15 per EUR | Assumptions | none | 8% is a hyperscaler-type rate; CoreWeave's recourse facilities carry effective rates of 9% to 15% ([1164, CoreWeave & Inc, 2026](29_references.md#source-1164)). The rate is illustrative, not an ECB reference rate. [GAP: ECB reference rate for the date of the price lists.] |

**Why these inputs differ from Chapters 15 and 25.** The rate of USD 1.15 per EUR is illustrative; the European Central Bank's reference rate for 4 December 2026 is 1.0801 ([1289, ECB, 2026](29_references.md#source-1289)) (E2), which Chapter 15 uses and Chapter 25 keeps as its sensitivity, so dollar-priced inputs convert to about 6% fewer euro here. The life of 5 years is the middle of the filed lives of the neocloud and Meta cases in Table 21.6; Chapter 15 uses 6 years, following the Alphabet and CoreWeave filings. Neither is an economic life; Table 21.4 shows 3 and 6. Chapter 15's EUR 10,000 per accelerator is a unit step, not a price; this chapter's assumed USD 400,000 per 8-GPU B200 server is about EUR 43,500 per accelerator (E5-based). The results are not recomputed on the other chapters' inputs.

### A worked cell

Take the Llama 2 70B anchor on an 8-GPU B200 server at u = 60%. CRF for 5 years at 8% is 0.2505. Capital is USD 400,000 / 1.15 = EUR 347,826, times 0.2505, over 8,760 h: EUR 9.945 an hour. The facility charge is USD 11,433 x CRF(14 years, 8%) of 0.1213 plus USD 309, USD 1,695.8 per kW-year or EUR 1,474.6; times 14.3 kW provisioned, over 8,760 h: EUR 2.407. Energy is 10.437 kW x 1.3 x EUR 0.0728 = EUR 0.988. The sum is EUR 13.340, and the 10% uplift makes EUR 14.674 an hour. At 99,123 tokens/s the system produces 356.8 million tokens an hour, 214.1 million at 60%, so EUR 14.674 / 214.1 = **EUR 0.0685 per million output tokens**. For the H200 against Nebius on-demand rent, EUR 9.342 an hour against 8 x USD 5.40 / 1.15 = EUR 37.57 gives a* = 24.9%, defined below. Appendix A holds the full model.

```python
# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [N] = source number in Sources; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
FX, WACC, LIFE, PUE, OPS, B = 1.15, 0.08, 5, 1.3, 0.10, 0.75  # all A: USD/EUR, cost of capital, life (y), PUE, ops uplift, headroom
KWH = 0.0728                  # EUR/kWh, Sweden band IF excl. taxes, H2 2025 [1166]; Germany incl. taxes 0.1869
crf = lambda n: WACC / (1 - (1 + WACC) ** -n)          # capital recovery factor
FAC = 11433 * crf(14) + 309   # USD per kW-year: facility capex, 14 y, opex ex energy [881]
PROV = 14.3 / 10.437          # provisioned kW per loaded kW: DGX B200 max [45] / measured wall [786]
HW = {"H200": (250e3, 7.0), "B200": (400e3, 10.437)}   # USD per 8-GPU server, kW at load
# H200: A = H100 server [1168]; kW = 8 x 700 W [43, 148] x 1.25 (A). B200: A = 1.6 x H100 [1168]; kW [786]
RENT = {"H200": (5.40, 3.76), "B200": (8.50, 7.64)}    # USD per GPU-h: on-demand [798], market index [800]
ANCHORS = [("Llama2-70B  H200 fp8 Nebius", "H200", 34029.4),  # MLPerf Server tokens/s per 8-GPU system [786]
           ("Llama2-70B  B200 fp4 NVIDIA", "B200", 99123.0),  # [786]; power is a Lenovo run [786]
           ("Llama3.1-405B B200 NVIDIA", "B200", 1240.42),    # [786]
           ("gpt-oss-120b B200 CoreWeave", "B200", 90204.7),  # [353]
           ("DeepSeek-R1 B200 CoreWeave", "B200", 56121.3)]   # [353]; reasoning tokens counted as output

def own_hour(hw):             # EUR per server-hour, paid whether used or not
    capex, kw = HW[hw]
    cap = capex / FX * crf(LIFE) / 8760
    fac = kw * PROV * FAC / FX / 8760
    return (cap + fac + kw * PUE * KWH) * (1 + OPS)

print("EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds), same basis for own and rent.")
print("a* = own/h over on-demand rent/h (share of hours with load); u* = B x a* in saturation terms (B = headroom, A)")
print(f"{'anchor':28}{'own/h':>6}{'a*':>5}{'u*':>5} | own u=30/60/90 | committed rent | pay-per-use rent at b = 1 / b = B")
for name, hw, tps in ANCHORS:
    mt, h = tps * 3.6e-3, own_hour(hw)            # million tokens per hour at u = 1
    od = 8 * RENT[hw][0] / FX / mt                # pay per use, b = 1: only hours with load, at full saturation
    res = [8 * RENT[hw][1] / FX / (u * mt) for u in (.3, .6, .9)]   # committed: paid every hour, same u as own
    own = [h / (u * mt) for u in (.3, .6, .9)]
    a = h / (8 * RENT[hw][0] / FX)
    print(f"{name:28}{h:6.2f}{a:5.0%}{B * a:5.0%} | " + "/".join(f"{x:.3g}" for x in own)
          + " | " + "/".join(f"{x:.3g}" for x in res) + f" | {od:.3g} / {od / B:.3g}")   # b = B: rent per token R / (B x M)
print("Committed rent / own cost = %.1f (B200), %.1f (H200) at any u; a* does not depend on the anchor." % tuple(
    8 * RENT[k][1] / FX / own_hour(k) for k in ("B200", "H200")))
```

### What the model gives

**Table 21.3: Model results, EUR per million output tokens (illustrative; inputs in Table 21.2; the third figure is arithmetic, not precision)**

| Anchor (system, precision, submitter, minimum tokens/s per user) | Own, EUR per hour | a* | u* at b = 0.75 | Own at u = 30 / 60 / 90% | Committed rent at u = 30 / 60 / 90% | Pay-per-use rent, b = 1 | Pay-per-use rent, b = 0.75 |
|---|---|---|---|---|---|---|---|
| Llama 2 70B, 8x H200 fp8, Nebius, 5.0 | 9.34 | 25% | 19% | 0.254 / 0.127 / 0.0847 | 0.712 / 0.356 / 0.237 | 0.307 | 0.409 |
| Llama 2 70B, 8x B200 fp4, NVIDIA, 5.0 | 14.67 | 25% | 19% | 0.137 / 0.0685 / 0.0457 | 0.496 / 0.248 / 0.165 | 0.166 | 0.221 |
| Llama 3.1 405B, 8x B200 fp4, NVIDIA, 5.7 | 14.67 | 25% | 19% | 11.0 / 5.48 / 3.65 | 39.7 / 19.8 / 13.2 | 13.2 | 17.7 |
| gpt-oss-120b, 8x B200 fp4, CoreWeave, 12.5 | 14.67 | 25% | 19% | 0.151 / 0.0753 / 0.0502 | 0.546 / 0.273 / 0.182 | 0.182 | 0.243 |
| DeepSeek-R1, 8x B200 fp4, CoreWeave, 12.5 | 14.67 | 25% | 19% | 0.242 / 0.121 / 0.0807 | 0.877 / 0.438 / 0.292 | 0.293 | 0.390 |

*Committed rent* is paid for every hour and divided by the same u as the owner's cost, so its ratio to own cost is a ratio of hourly prices and does not depend on u: 3.6 times for the B200 and 2.8 times for the H200 at 8%. *Pay-per-use rent* is paid only for hours with load, which assumes instances can be released at no cost and found again when wanted. Owning is cheaper when the occupancy a, the share of paid hours with load, exceeds a* = own cost per hour over rent per hour, whatever the headroom. Utilisation is u = a x b, where b is the busy-hour load as a share of the anchor's saturation rate (headroom, assumed 0.75, not measured). The two pay-per-use columns are two bases. At b = 1 the rented instance runs at saturation in every busy hour, rent per token is R / M, and owning wins above u* = a* = 25%. At b = 0.75 the renter needs the same latency headroom as the owner, rent per token is R / (bM), a third higher, and owning wins above u* = b x a* = 19% (17 to 20% at b = 0.7 to 0.8). The first basis is the most favourable to rent, and Chapter 25 uses it. The record does not measure b, so any case with u between 19% and 25% has a verdict that depends on it; the Hansa case below is one.

Four limits qualify a* ([881, Michael & A. and Cottier, 2026](29_references.md#source-881)) (E5 inputs). It is a ratio of a modelled hourly cost to a list price, independent of anchor, model and precision, so equal values in five rows are one result; across the pay-per-use lists of Table 21.5 it runs from 10% to 27%. The H200 and B200 agreement (24.9% and 24.8%) follows from the assumed capex ratio of 1.6 being near the rent ratio of 1.57: at 1.3 and 2.0 times the H100 server the B200 value is 21.3% and 29.4%, and at 12% and 15% cost of capital 27.7% and 30.0%. With colocation rent and the German price including taxes at PUE 1.54 it is 29.4% (B200) and 29.7% (H200), so a small buyer lacks load and a volume server price, not a lower a*. Own capex must reach about 2.9 times the base to equal pay-per-use rent at u = 60%, 3.5 (H200) and 4.5 times (B200) to equal committed rent, and 1.28 times at u = 30%.

The 3.6 needs reconciling with the market, which has committed B200 rent at USD 7.64 against a modelled cost of USD 2.11. At a 15% cost of capital the multiples are 3.0 and 2.3, and under cumulative stress (15%, a 3-year life, capex 1.5 times, uplift 30%, German price including taxes at PUE 1.54, colocation rent) the B200 ratio falls to 1.28. SemiAnalysis assumes USD 1.42 per GPU-hour excluding rental margin, GPU and life not stated ([1168, Patel et al., 2025](29_references.md#source-1168)) (E5), which the model's USD 1.34 (H200) and 2.11 (B200) bracket. The model omits lead time, licences, staff beyond the uplift, failures and financing at observed rates, and 2026 rent may carry a scarcity premium (Proposition 3); it cannot say which explains the gap.

**Table 21.4: Sensitivity of the own cost per token (8x B200, Llama 2 70B, u = 60%, base EUR 0.0685; ranges chosen by the book, partly assumed; ranked by elasticity)**

| Rank | Input and range | Cost at the two ends, EUR per million tokens | Swing against base | Elasticity |
|---|---|---|---|---|
| 1 | Billable utilisation u, 1% to 90% (assumed range) | 4.11 and 0.0457 | 5,933% | -1.00 |
| 1 | Realised tokens/s, 0.15 to 1.0 times the anchor (assumed) | 0.457 and 0.0685 | 567% | -1.00 |
| 3 | Euro-dollar rate, 1.05 to 1.25 (server priced in dollars) | 0.0746 and 0.0635 | 16% | -0.93 |
| 4 | Server capex, -25% to +25% (assumed) | 0.0558 and 0.0813 | 37% | +0.75 |
| 5 | Life, 3 to 6 years | 0.0966 and 0.0616 | 51% | -0.61 |
| 6 | Cost of capital, 4% to 15% | 0.061 and 0.0827 | 32% | +0.23 |
| 7 | Facility cost, half to colocation rent (CBRE read as monthly, assumed) | 0.0624 and 0.0708 | 12% | +0.18 |
| 8 | Operations uplift, 0% to 20% (assumed) | 0.0623 and 0.0748 | 18% | +0.09 |
| 9 | Electricity, Sweden excluding taxes to Germany including taxes | 0.0685 and 0.0765 | 12% | +0.07 |
| 9 | PUE, 1.14 to 1.54 | 0.0679 and 0.0695 | 2% | +0.07 |

The first two rows are proportional to 1/u by construction, so their rank is an identity. Without them the elasticities place the capital terms (dollar-euro rate, capex, life, cost of capital) above facility, operations and electricity. Rows are ordered by elasticity, the comparable column; the Swing column orders differently (life above capex, the dollar-euro rate below both) because the ranges are the book's own and unequal in width. The u range is assumed: 1% is near Nordvik's assumed 0.84% (Chapter 25), 90% a ceiling, and the record holds no measured u of a serving fleet (SM activity of about 40% and Alibaba's allocation of 17.7% of GPUs for 1.35% of requests are not u). Electricity is 6.7% (B200) and 7.1% (H200) of own cost at the Swedish price excluding taxes and 15.5% and 16.2% at the German price including taxes, both at PUE 1.3; the German price raises cost per token by only 11.7% ([1166, Eurostat, 2026](29_references.md#source-1166)) (E2 inputs, model output E5).

Three results do not show in the table. *The benchmark anchor is a floor.* InferenceX models about USD 0.56 per million output tokens for DeepSeek-R1 on a B200 at 50 tokens/s per user ([187, Patel et al., 2026](29_references.md#source-187)) (E1 method, E5 cost), against the model's USD 0.084 at u = 100% on the DeepSeek-R1 anchor of Table 21.2 (56,121 tokens/s, guaranteeing 12.5 tokens/s per user): a factor of 6.7, which a throughput factor of 0.15 reproduces. *Software moves the anchor, not in isolation.* An 8x B200 system measured 18,592 tokens/s on DeepSeek-R1 in MLPerf v5.1 (NVIDIA) and 56,121 in v6.1 (CoreWeave), a third of the cost per token; submitters and stacks differ ([786, MLCommons, 2025](29_references.md#source-786)) ([353, MLCommons, 2026](29_references.md#source-353)); E1). *Price is not cost.* For gpt-oss-120b on the B200 owned cost is USD 0.173, 0.087 and 0.058 per million output tokens at u = 30, 60 and 90%, against hosted list output prices of USD 0.60 (Together AI) and USD 0.17 (DeepInfra) ([1177, Together AI, 2026](29_references.md#source-1177)) ([1178, DeepInfra, 2026](29_references.md#source-1178)); E3); owning matches them at u = 8.7% and 30.6%. Reasoning tokens are billed as output ([56, OpenAI, n.d.](29_references.md#source-56)) (E3), so at an illustrative 2 to 10 per visible token a visible token costs 3 to 11 times an output token, a sensitivity, not a forecast.

Further limits: the token is not a fixed quantity of work, since cost per token at one u differs by 1.8 times between the DeepSeek-R1 anchor and the Llama 2 70B anchor (99,123 and 102,398 tokens/s against 56,121 give 1.77 and 1.82, from different submitters); the B200 anchor combines throughput and power from two submitters, only output tokens are counted, and the model is NVIDIA-only. MLPerf shows an 8x MI355X system at 103,032 tokens/s on Llama 2 70B against 102,398 for the CoreWeave B200 ([353, MLCommons, 2026](29_references.md#source-353)) (E1), but no AMD price is in the record, so the table does not say Blackwell is cheapest. The numbers are illustrations to be replaced by quotations.

## Proposition 3: the break-even against rent depends on form, term and who bears idle hours

Proposition 3 states that a break-even exists against pay-per-use rent and is low in utilisation terms, that none exists against committed rent, and that prices for one accelerator differ by a factor of several. Transaction prices showing pay-per-use capacity available when wanted at list with a break-even above 50%, or a server quotation above the flip multiples of Proposition 2, would refute it.

**Table 21.5: Price per accelerator-hour by sourcing form (retrieved 4 December 2026; USD unless stated)**

| Form and provider | Accelerator and per accelerator-hour | Term | What is included | Grade | Source |
|---|---|---|---|---|---|
| Hyperscaler on-demand, AWS p5 and p5en, us-east-1 | H100 6.88 (55.04 per 8-GPU instance-hour); Stockholm 7.36; p5en H200 7.91 (63.30 per instance-hour; the price list does not name the GPU, H200 is taken from the Capacity Blocks page) | None | Instance only; storage, transfer, support and tax extra | E3 | ([1155, AWS, 2026](29_references.md#source-1155)) |
| Hyperscaler on-demand, Azure ND H100 v5 and H200 v5 | H100 East US 12.29; Sweden Central 15.98 (list unchanged since 1 December 2023); ND H200 v5 Sweden Central 13.78 (110.27 per 8-GPU instance-hour, effective 1 April 2025) | None | Instance; retail list | E3 | ([1156, Microsoft, 2026](29_references.md#source-1156)) |
| Hyperscaler on-demand, Google a3-highgpu-8g | H100 11.06 (region presumed us-central1) | None | GPUs, vCPU, memory and local SSD bundled | E3 | ([1157, Google Cloud, 2026](29_references.md#source-1157)) |
| Hyperscaler committed | AWS p5 3-year all upfront 2.59; Azure H100 East US 1-year 7.87, 3-year 5.40, 5-year 4.92; Google a3-highgpu 3-year 4.86 | 1 to 5 years | As above; prepayment on some | E3 | ([1155, AWS, 2026](29_references.md#source-1155)) ([1156, Microsoft, 2026](29_references.md#source-1156)); ([1157, Google Cloud, 2026](29_references.md#source-1157)) |
| Hyperscaler fixed period, AWS Capacity Blocks | p5 H100 5.97; p5en H200 7.90; p6-b200 B200 14.21 | Reserved block | Reservation fee; operating-system fee separate | E3 | ([234, AWS, 2026](29_references.md#source-234)) |
| Neocloud on-demand, CoreWeave | H100 8.07; H200 8.14; B200 14.38 per GPU, the inference-platform figure (8-GPU instance USD 64.56, 65.12, 115.04) | None; committed up to 60% lower, prices not public | 8-GPU node with 128 vCPUs and 2,048 GB | E3 | ([1159, CoreWeave, 2026](29_references.md#source-1159)) |
| Neocloud on-demand, Nebius | H100 4.50; H200 5.40; B200 8.50; preemptible from 0.79 | None | Per GPU; egress free | E3 | ([798, Nebius, 2026](29_references.md#source-798)) |
| Neocloud on-demand, Lambda | H100 4.59; B200 7.69 (8-GPU) | None | Tax extra | E3 | ([1160, Lambda, 2026](29_references.md#source-1160)) |
| European provider, OVHcloud and Scaleway (EUR) | OVHcloud H100 EUR 2.80, H200 EUR 5.25; Scaleway H100 EUR 3.17 | None | OVHcloud excluding VAT; Scaleway's tax treatment not stated | E3 | ([1161, OVHcloud, 2026](29_references.md#source-1161)) ([1162, Scaleway, 2026](29_references.md#source-1162)) |
| Neocloud index, Silicon Data (SDH100RT) | H100 3.19 on 4 December 2026; H200 3.76; B200 7.64 | Standardised for term, scale and interconnect | Basis-adjusted index, not a transaction record | E5 | ([800, Silicon Data, 2026](29_references.md#source-800)) |
| SemiAnalysis, H100 one-year contract | 1.70 in October 2025; 2.35 in March 2026 | 1 year | Survey of more than 100 participants, 25th to 75th percentile | E5 | ([802, SemiAnalysis, 2026](29_references.md#source-802)) |
| This chapter's model, own and colocated (EUR) | H200 1.17; B200 1.83; GB200 NVL72 1.96 (USD 1.34, 2.11, 2.26) | 5-year life | Not a price: modelled cost at 100% of paid hours | E5 inputs | Table 21.2 |

Lists are not transaction prices, and nodes differ in vCPUs, memory and fabric.

**The spread is a factor of several, on different definitions.** H100 on-demand lists run from about USD 3.2 (OVHcloud, EUR 2.80) to USD 15.98 (Azure Sweden Central) against a neocloud index of USD 3.19, about five times; within one index the tiers differ by about 2.7 times, USD 7.4 for hyperscalers and USD 2.47 to 2.76 for neoclouds in April and May 2026 ([1290, Silicon Data, 2026](29_references.md#source-1290)) (E5).

**Three index series fell to late 2025 and rose after it; the lists did not.** The one-year contract index went from USD 1.70 in October 2025 to 2.35 in March 2026, up 38%, with on-demand capacity "sold out across all GPU types" ([802, SemiAnalysis, 2026](29_references.md#source-802)) (E5). Silicon Data's neocloud index rose 57% in the year to USD 3.08 on 29 November 2026, against a forward curve of USD 1.58 ([1163, Silicon Data, 2026](29_references.md#source-1163)) (E5, the vendor on its own curve). The hyperscale-weighted composite was flat at USD 2.79 in July 2025 and 2.80 in March 2026 ([801, SemiAnalysis, 2026](29_references.md#source-801)) (E5). AWS cut P5 on-demand prices by up to 45% from 1 June 2025 ([1154, AWS, 2025](29_references.md#source-1154)) (E3); Azure's H100 list stayed at its 2023 level.

**The break-even.** For the H200, a* is 25% against Nebius on-demand, 22% against OVHcloud, 17% against the AWS p5en on-demand list (us-east-1, USD 7.91; the Capacity Blocks price of Table 21.5 is a reserved block and is not a pay-per-use comparator) and 10% against Azure Sweden Central (USD 13.78); the regions differ. On-demand capacity must exist when wanted, which the survey above found it did not. Against committed rent there is no a*: the choice is who bears the idle hours. A reserved price at a fraction c of on-demand pays above u = c, so Azure's three-year H100 price at 43.9% of list needs 44% use ([6, Nordqvist, 2026](29_references.md#source-6)) ([1156, Microsoft, 2026](29_references.md#source-1156)).

## Proposition 4: the accounting life and the economic life differ, and both can be wrong

Proposition 4 states that a depreciation life is an estimate, that disclosed lives differ and change, and that the evidence on economic life supports both "too slow" and "too fast". A documented Hopper re-letting price collapse (once Rubin-class systems ship in volume, a timing that is *speculation*), or renewals above original prices for further quarters, would support one side only and refute the second part.

Seven of the eight filers in Table 21.6 report under US GAAP, where a change in useful life is a prospective change in estimate (the codification, ASC 360 and ASC 250, was not opened). OVHcloud reports under IFRS, where IAS 16.51 requires residual value and useful life to be reviewed at least at each year-end ([1151, IFRS Foundation, 2026](29_references.md#source-1151)) (E2). The effects below are on different measures, bases and years, and are not netted or ranked.

**Table 21.6: Server and network depreciation practice as filed (filings 2023 to 2026; all E2)**

| Company and life in latest filing | Change | Effect as the company quantifies it | Measure | Share removed (author's arithmetic) | Source | Limitation |
|---|---|---|---|---|---|---|
| Alphabet: servers and network "generally" 6 years | January 2023: servers 4 to 6, certain network 5 to 6 | USD 3.9 billion lower; net income USD 3.0 billion higher | Depreciation expense; net income | 24.7% | ([141, Alphabet, 2026](29_references.md#source-141)) ([1144, Alphabet Inc, 2024](29_references.md#source-1144)) | Base 2023 depreciation USD 11.9 billion plus the effect; no operating-income figure filed |
| Microsoft: servers and network 2 to 6 years | 1 July 2022: 4 to 6 | FY2023 USD 3.7 billion higher; net income USD 3.0 billion higher | Operating income; net income | 25.2% | ([1145, Microsoft, 2026](29_references.md#source-1145)) ([1146, Microsoft, 2023](29_references.md#source-1146)) | Assumes the whole operating-income effect is depreciation; base FY2023 depreciation USD 11.0 billion; the filing does not say which assets sit at which end of the range |
| Oracle: computer, network, machinery and equipment 1 to 6 years, "comprised primarily of servers and networking equipment with estimated useful life of six years" | 1 June 2024: 5 to 6 (4 to 5 in FY2023) | FY2025 USD 733 million lower; FY2023 USD 434 million lower | Operating expenses | 15.8% | ([1148, Oracle Corporation, 2026](29_references.md#source-1148)) ([1149, Oracle Corporation, 2025](29_references.md#source-1149)) | Base FY2025 depreciation USD 3.9 billion plus the effect; carrying value at 31 May 2024 |
| Amazon: 5 to 6 years | 1 January 2024: servers 5 to 6; 1 January 2025: a subset 6 to 5 | 2024 USD 3.2 billion lower; 2025 USD 1.4 billion higher, net income USD 1.0 billion lower, mainly AWS | Depreciation and amortisation; net income | Not computed | ([3380, Amazon, 2026](29_references.md#source-3380)) ([1147, Amazon, 2025](29_references.md#source-1147)) | No server base filed; the subset's size is not stated; about USD 920 million of accelerated depreciation and related charges for early retirements in Q4 2024 |
| Meta: servers and network 5 to 5.5 years | 1 January 2025: most to 5.5 | 2025 USD 2.92 billion lower; net income USD 2.59 billion higher | Depreciation expense; net income | 17.9% | ([3381, Meta, 2026](29_references.md#source-3381)) | Effect covers assets in service at 31 December 2024 only; base USD 13.36 billion includes 2025 additions |
| CoreWeave: technology equipment 6 years | 1 January 2023: computing equipment in data centres 5 to 6 | 2023 USD 20 million lower | Total expenses | 16.5% | ([1142, CoreWeave & Inc, 2026](29_references.md#source-1142)) | Base USD 101 million; small fleet in 2023; GPUs not broken out |
| Nebius: servers and network 4 years, 5 from 2026 | January 2026: 4 to 5, prospective | Effect on 2026 expected; the amount was not verified | Depreciation | Not computed | ([3382, Nebius, 2026](29_references.md#source-3382)) | The filing says management "is considering the application of this change" prospectively from 1 January 2026 and gives no dollar amount in Note 1; US GAAP |
| OVHcloud: servers 5 years (IFRS) | None found | Not applicable | Not applicable | Not applicable | ([1153, OVHcloud, 2025](29_references.md#source-1153)) | A general cloud provider; GPUs not broken out |

For the five filers whose filings give a base, the extensions cut the charge by 15.8% to 25.2% of what it would otherwise have been, assuming the filed reduction is the whole difference between the lives; Amazon and Nebius file no server base, and the bases differ, so the figures are neither additive nor a ranking. Meta writes off buildings over 25 to 30 years against 5 to 5.5 for servers ([3381, Meta, 2026](29_references.md#source-3381)) (E2), an accounting fact about the buildings side of T3 and not the replacement cycle of chips: the filings state policy, none states an economic life or a replacement cycle.

**The case that books depreciate too slowly.** Amazon shortened a subset from six to five years because of "the increased pace of technology development, particularly in the area of artificial intelligence and machine learning" ([3380, Amazon, 2026](29_references.md#source-3380)) (E2), and booked about USD 920 million of accelerated depreciation and related charges for servers retired early ([1147, Amazon, 2025](29_references.md#source-1147)) (E2). An H100 processes 900,000 tokens a second per provisioned megawatt and a B200 2.8 million on gpt-oss-120b, on TDP-based power ([36, Chen et al., 2025](29_references.md#source-36)) (E1 as a benchmark reading, E5 power basis), and SemiAnalysis reports Blackwell at 9.7 to 65 times the tokens per dollar of Hopper under its own cost model ([187, Patel et al., 2026](29_references.md#source-187)) (E1 method, E5 cost). The argument is that where power is the limit an older chip can be uneconomic at any rent; the model's pair gives EUR 0.127 against 0.0685 per million tokens at u = 60%, H200 fp8 against B200 fp4, not like for like. Epoch found a median of 3.9 years (range 2.3 to 4.5) from a chip's release to the publication of the last frontier model trained on it, and 2.7 years with older chips ([1152, Ember, 2025](29_references.md#source-1152)) (E5). A private petition of 7 July 2026 asked the SEC for a one-year sensitivity ([1293, U.S. Securities and Exchange Commission, 2026](29_references.md#source-1293)) (E5); an investor's USD 176 billion estimate of understated depreciation, reported by Fortune, is an allegation at second hand and not adopted ([1292, Fortune, 2025](29_references.md#source-1292)) (E5).

**The case that books depreciate too fast, or about right.** CoreWeave said on 10 November 2026 that Ampere and Hopper pricing rose 30 to 50% quarter on quarter in Q3 and stood above original contract prices ([1150, CoreWeave & Inc, 2026](29_references.md#source-1150)) (E4, a lessor on its call), and on 11 August 2026 that it had signed an A100 contract into 2029 for a SKU introduced in 2020 ([1291, CoreWeave & Inc, 2026](29_references.md#source-1291)) (E4). SemiAnalysis reports H100 contracts renewed at the rate signed two to three years earlier ([802, SemiAnalysis, 2026](29_references.md#source-802)) (E5). Epoch's measure is use in frontier training, not service life, and its authors call the duration a weak upper bound. Both can hold: a GPU can leave frontier training and be re-let for inference.

**What the evidence settles.** Little. CoreWeave's statements describe a supply-constrained quarter; its filing names any change in its "components' useful lives", or "inability to redeploy components" past their contracted life, as a risk, and its committed contracts average about five years against a six-year book life ([1142, CoreWeave & Inc, 2026](29_references.md#source-1142)) (E2). An impairment test would catch a life that is too long, and residual value is the other half of the estimate; the standards (IAS 36, ASC 360-10) were not opened, and the model's zero residual value is conservative for owning. NVIDIA states that it has shipped Vera Rubin (production shipments began in August 2026, on its call of 26 August 2026); no delivery count is public ([1170, NVIDIA Corporation, 2026](29_references.md#source-1170)) (E4). Whether Hopper rents hold once Rubin-class systems are delivered in volume is *speculation*.

## Proposition 5: in the filings of one issuer of rented capacity, risk sits in secured debt and in two customers

Proposition 5 states that CoreWeave's filing, the only issuer of rented GPU capacity whose debt and customers the record reads, shows recourse and non-recourse debt secured on GPU servers and two customers at 24% and 30% of revenue, and that NVIDIA's and Meta's filings show vendor and guarantee exposure; whether the pattern holds for rented capacity as a market is not tested. A second issuer's filing (Nebius, Lambda or Nscale) in which no customer exceeded 10% of revenue and no debt was secured on GPUs would show the pattern is CoreWeave's own. The figures are not added.

**Secured debt.** CoreWeave reported recourse debt of USD 41,600 million and non-recourse debt of USD 5,273 million at 30 September 2026, against USD 20,726 million and USD 647 million at 31 December 2025, at effective rates of 9% to 15% on its recourse facilities. The DDTL 5.0 facility is sized on "the depreciable cost of graphics processing unit servers" and secured by pledges over equity and substantially all assets; no loan-to-value is stated. Net interest expense was USD 846 million against revenue of USD 3,661 million in the quarter, and two unnamed customers were 24% and 30% of revenue ([1164, CoreWeave & Inc, 2026](29_references.md#source-1164)) (E2).

**Vendors and guarantees.** NVIDIA's filing records equity investments of USD 99 billion, "AI cloud agreements" of USD 36 billion that the AI clouds "can unilaterally stop providing", and guarantees capped at USD 105 billion for leases on behalf of an OpenAI affiliate ([1123, NVIDIA Corporation, 2026](29_references.md#source-1123)) (E2). Meta has maximum residual-value guarantees of USD 41.5 billion on two data-centre ventures and records no liability ([143, Meta, 2026](29_references.md#source-143)) (E2).

**Power and counterparty.** Nscale's registration statement is reported to record that a Microsoft work order worth USD 3.22 billion was terminated after the local power provider withdrew the connection date for its Loughton site ([1173, Nscale plc, 2026](29_references.md#source-1173)) (E5, reported from secondary coverage; the filing text was not read). It is the one reported cancellation for want of power in the record and, resting on secondary coverage, is not relied on above; the record also holds no verified foreclosure of GPU-backed debt or operator insolvency, which is an absence in the sources read and not a finding.

## Proposition 6: optionality has a price, and it can be read from lists

Proposition 6 states that the option to release hours is bought at a price readable as the ratio of on-demand to committed rent, 1.11 to 2.66 in the record, and that no price for location or sovereignty is documented beyond region differences. A list that prices a sovereign region separately would refute it.

For the H100, AWS p5 on-demand is 2.66 times the three-year all-upfront price and Azure East US is 2.28 times the three-year and 1.56 times the one-year price ([1155, AWS, 2026](29_references.md#source-1155)) ([1156, Microsoft, 2026](29_references.md#source-1156)); E3). In the neocloud market the ratio is smaller: Nebius's B200 at USD 8.50 against Silicon Data's term-standardised 7.64 is 1.11, and 1.44 for the H200, and the market discount for 36 months was 7% below spot at the end of November 2026 against 22% a year earlier ([1163, Silicon Data, 2026](29_references.md#source-1163)) (E5). CoreWeave's contracts are take-or-pay over about five years ([1142, CoreWeave & Inc, 2026](29_references.md#source-1142)) (E2), so a commitment of that length will see a successor generation before it ends (*expected*: NVIDIA states an annual cadence of system generations ([965, NVIDIA, 2025](29_references.md#source-965)) (E4), and NVIDIA states that it has shipped Vera Rubin; no delivery count is public). Nebius states free egress and CoreWeave lists storage without egress fees ([798, Nebius, 2026](29_references.md#source-798)) ([1159, CoreWeave, 2026](29_references.md#source-1159)); E3); hyperscaler egress prices were not retrieved, so exit cost is not priced.

Location is documented only as region differences: AWS Stockholm on-demand is 7.0% above us-east-1 for p5 and 25.7% for p6-b200, Azure Sweden Central 30% above East US for the H100 size, and Google's TPUs 10% dearer in European regions for Ironwood and Trillium and 10% to 30% for v5e ([1155, AWS, 2026](29_references.md#source-1155)) ([1156, Microsoft, 2026](29_references.md#source-1156)) ([1158, Google Cloud, 2026](29_references.md#source-1158)); E3, percentages the author's arithmetic). OVHcloud's H100 at EUR 2.80 and Scaleway's at EUR 3.17 sit near the neocloud index ([1161, OVHcloud, 2026](29_references.md#source-1161)) ([1162, Scaleway, 2026](29_references.md#source-1162)) ([800, Silicon Data, 2026](29_references.md#source-800)); E3 and E5). No provider states a sovereign-cloud premium. T5 is therefore tested here for term and region only, not for second sources, portable software or a second site.

## Proposition 7: in Europe procurement law requires the cost method to be disclosed, and public funding is a ceiling, not a price

Proposition 7 states that procurement law requires the authority to disclose its cost method, that funding shares are ceilings, and that the State-aid position of compute funding is not established in the record. A Directive provision prescribing a depreciation life, a funding act fixing a price per accelerator, or a Commission statement on the State-aid treatment of EuroHPC funding would refute it.

**Procurement.** Directive 2014/24/EU, consolidated at 1 January 2026, sets thresholds for supply and service contracts of EUR 140,000 for central government authorities and EUR 216,000 for sub-central ones, net of VAT, for 2026 and 2027 under Delegated Regulation (EU) 2025/2152 ([675, European Union, 2014](29_references.md#source-675)) ([1294, European Commission, 2025](29_references.md#source-1294)); E2). Article 4 applies the Directive to procurements "estimated to be equal to or greater than" those thresholds, and Article 5(1) bases the estimate on the total amount payable, net of VAT, including options and renewals. Article 42(3)(a) allows performance requirements, which a token-ledger target is. Article 67(2) identifies the most economically advantageous tender on the basis of price or cost "using a cost-effectiveness approach, such as life-cycle costing in accordance with Article 68"; life-cycle costing covers acquisition, use (energy), maintenance and end-of-life costs, and Article 68(2) requires an authority that uses it to state in the procurement documents the data to be provided and the method. The Directive prescribes no depreciation life, discount rate or utilisation; those are the authority's disclosed method. In Sweden the thresholds are those of Article 4 (Lag (2016:1145) 5 kap. 1 §), a service of unstated total amount is valued over its term up to 48 months (5 kap. 13 §), and 19 a kap. 2 § allows direct award below SEK 700,000 ([1174, Sveriges riksdag, 2016](29_references.md#source-1174)) (E2). Statements are read as of 5 December 2026 and are organisational implications, not legal advice.

**Sovereignty.** The Commission's Cloud Sovereignty Framework, version 1.2.1, defines assurance levels SEAL-0 to SEAL-4; the SEAL is a minimum, and a sovereignty score including EU independence in processors, accelerators and software enters the quality score ([1175, European Commission, 2025](29_references.md#source-1175)) (E2, an instrument for one tender). The April 2026 award of four contracts, up to EUR 180 million over six years, required SEAL-2; three awardees reached SEAL-3 and one SEAL-2, for managed cloud rather than GPU rental, and no price premium is published ([765, European Commission, 2026](29_references.md#source-765)) (E4).

**Public funding.** Regulation (EU) 2024/1732 lets the Union contribution cover up to 50% of acquisition and 50% of operating costs of AI-optimised supercomputers, with ownership transferable to the host at the earliest five years after the acceptance test, the host reimbursing the residual value ([112, Council of the European Union, 2024](29_references.md#source-112)) (E2); Regulation (EU) 2026/150 covers up to 17% of capital expenditure on the computing infrastructure of an AI gigafactory, at least matched by participating states ([113, Council of the European Union, 2026](29_references.md#source-113)) (E2). These are ceilings. Mimer in Linköping has a total budget of EUR 29.76 million ([205, EuroHPC JU, 2026](29_references.md#source-205)) (E2), with its dedicated system *expected* in 2027 on the programme's own page ([766, EuroHPC JU, 2026](29_references.md#source-766)) (E2); no budget page states a GPU count, so no price per accelerator follows. The Swedish page states free access for public organisations, the access-modes page free access for AI SMEs and publicly funded research ([733, EuroHPC JU, 2026](29_references.md#source-733)); which applies to a regional authority is for the programme to confirm.

**State aid.** Article 107(1) TFEU declares incompatible aid granted by a Member State or through State resources that distorts competition and affects trade between Member States; Article 107(3)(b) and (c) lists aid that may be considered compatible with the internal market ([1176, European Union, 2016](29_references.md#source-1176)) (E2). The record holds no Commission statement on the State-aid treatment of EuroHPC funding or of a Member State's co-funding of an AI factory, and the chapter says neither that it is nor that it is not aid.

## What this means

These are the author's conclusions. Proposition 1 holds as far as two readings are measured. Proposition 2 holds as structure, on E5 inputs: the first measurement for any buyer is u, and capital terms outrank electricity. Proposition 3 holds in a weak form: the break-even moves with server price, cost of capital and headroom (Hansa's verdict reverses with b), and the committed-rent gap of 2.8 to 3.6 times is an omitted cost or a 2026 scarcity premium that the model cannot separate. Proposition 4 holds in its first half and is open in its second. Proposition 5 describes where one issuer's risk sits; the filings do not show distress. Proposition 6 holds for term and region and is open for sovereignty and lock-in. Proposition 7 holds as stated.

A token-ledger entry has to carry its life, u definition, anchor round and submitter, and sourcing form; the unknown that matters most to a buyer is the price of capacity when the generation turns. The thesis verdicts use the vocabulary supported, consistent, open and not tested. T2 is consistent with the model in one narrow respect: an owned server's cost per million tokens and a hosted list price differ by a factor of several and cross at a utilisation the buyer must measure (Proposition 2), so a ledger entry needs u. That shows what the ledger needs, not that the token beats other units. T2's disconfirmer, that peak figures predict token cost as well as the ledger does, needs a ranking by peak operations set against one by cost per token; none is in this chapter's record, so T2 is not tested here and open as stated.

### What the opposing views hold

**Power binds, not price.** The operator and grid-engineer view is that availability of power, not its price, decides whether a site exists. Epoch's operating cost puts energy at 65.5% (Table 21.1), against the model's 6.7 to 7.1%; the boundaries differ, since Epoch's figure is a share of operating cost at a US price with server capital outside it, and its annualised full cost has energy at 7.0%. The model prices a kilowatt-hour and has no connection queue or price for a megawatt that cannot be had, so it cannot show whether availability binds; Chapters 17 and 18 report connection times and queues, which this chapter neither confirms nor refutes. The T3 clause that the site and the power are decided before the chip is therefore not tested by any calculation here. [GAP: a cost model that prices a year of delay, such as capital recovery on servers waiting for a connection.]

**A peak-operations unit.** At its best, a ranking by peak operations per dollar needs no workload, utilisation or software stack: it can be read from a datasheet before purchase and compared across vendors, which a ledger entry cannot. Its weakness is that delivered throughput depends on memory, precision and software: Chapter 15 finds peak ratios of 2.3 and 4.5 bracketing a measured 3.2 for B200 against H100 without predicting it, and two DeepSeek-R1 rounds in Table 21.2 differ by 3.0 times between submitters. One pair does not settle it. [GAP: a set of systems ranked both ways on one workload.]

**A sovereign premium exists.** For it: the Commission's framework scores sovereignty in a tender and the April 2026 award required SEAL-2 (Proposition 7), and Azure Sweden Central's H100 list is 3.55 times Nebius's. Against it: OVHcloud's and Scaleway's H100 lists (EUR 2.80, EUR 3.17) sit near the neocloud index, no provider publishes a premium, and the 3.55 bundles region, service and brand. The premium is neither documented nor excluded. [GAP: one service priced under sovereign and ordinary terms by the same provider.]

### Practical guide: a cost-per-token review

**Purpose.** To establish, for one workload and sourcing decision, the cost per million tokens as a function of utilisation, with assumptions recorded and a review date.

**Roles.** The capacity owner holds the record and u; the architect the unit and anchor; the finance partner life and cost of capital; the procurement lead prices and life-cycle costing data (Directive 2014/24/EU Article 68(2)); the third-party risk manager concentration and exit.

**Steps.**

1. Fix the unit (model, precision, context, latency limits, tokens per second per user, input tokens priced or not) as a TKL entry.
2. Take the anchor from an audited Server-scenario result with round, precision and submitter; apply a realisation factor from your own load test (0.15 to 1.0).
3. Measure u for 30 days per pool; record driver utilisation beside it, not for cost.
4. Price every sourcing form on one boundary, with date, term and exclusions, and the optionality (on-demand over committed rent, exit cost).
5. Compute cost per million tokens at the measured u, 30% and 90%, a* and u* against each rent form at b = 1 and at your own b, and the capex multiple at which the answer flips.
6. Run Table 21.4 with your own ranges, including lives of 3 and 6 years and a cost of capital up to 15%.
7. Set a review date (default 90 days) and triggers: a 20% move in a rent index, a new benchmark round, a supplier notice.

**Definition of done.** The record names the unit, anchor round and submitter, u and its measured value, life and range tried, every price with date and term, break-even, flip multiple, optionality ratios and exit cost, is signed by the capacity owner and the finance partner, and has its first review in the calendar. The example is illustrative.

```yaml
record: TKL-NR-2101
status: illustrative            # every value is an assumption unless marked
superseded_by: TKL-NR-2501      # Chapter 25 holds the ledger record of the worked case
as_of: 2026-12-04
owner: architecture board       # role, not a person
workload:
  classes: [W2 Prefill, W3 Decode]
  usage_mode: Mode 1 Conversational assistants   # citizen-facing assistant of Nordvik
  model: open-weight 120B-class mixture-of-experts model
  precision: fp4
  context_tokens: 8000
  latency_limit_ms: {ttft: 3000, tpot: 80}
demand:
  output_tokens_per_month: 2000000000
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
  budget_eur_per_month: 1500          # assumption, output tokens only
  eur_per_million_output_tokens_max: 0.75   # budget / 2,000 million tokens a month
  reference_price: hosted list USD 0.60 = EUR 0.52 (a price reference, not an eligible supplier)
  boundary: output tokens only, excluding input tokens and VAT
review:
  by: 2027-03-31
  triggers: [rent index moves 20 percent, new MLPerf round for the model class, model retired by supplier]
grades: {anchor: E1, server_price: E5, hosted_price: E3, fx: assumption}
```

### Across the usage modes

The table is the book's reading, a conclusion and not a finding; none of its statements about vendor pricing practice was checked against a price list.

| Mode | How cost arises (the book's reading) | Which lever the buyer holds |
|---|---|---|
| Mode 0 Ambient AI | A licence or device cost; capacity is the vendor's and u is not visible | Vendor choice at renewal; no cost-per-token control |
| Mode 1 Conversational assistants | Seat or metered tokens at a provider's list price; the provider carries utilisation | Plan tier, a second provider, the budget envelope |
| Mode 2 Embedded workplace assistants | Usually bundled into a suite price, so token cost may not be itemised | Renewal terms and exit |
| Mode 3 Agentic work tools | Bursty use; billed reasoning and tool-loop tokens multiply the output count (the OpenAI guide, Proposition 2) | Usage caps, a fallback model, commitments sized below peak |
| Mode 4 Built AI applications | A choice among hosted, committed and owned capacity; the measured u determines which is cheapest | Sourcing form, term, measured u, portability |
| Mode 5 Autonomous production agents | Continuity needs capacity that is reserved, so idle hours are paid for | Reserved capacity sized to the floor, a tested second path |

### Nordvik Region and Hansa Mutual

*Illustrative: every figure below is an assumption or a model output at the inputs of Table 21.2, not a quotation and not a fact about either organisation. The profiles give no demand volumes. The power prices are published for 8 to 17 MW consumers and are the nearest indication.*

**Nordvik Region** uses a regional shared-services platform, a public cloud contract and a national or EuroHPC allocation for its heaviest work. Assume (A) 2 billion output tokens a month from assistants and retrieval on a 120B-class open-weight model and a budget of EUR 1,500 a month for output tokens. The record above, TKL-NR-2101, is an illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25, which keeps the volume, adds input tokens and sets its own ceiling. One 8x B200 server at the gpt-oss-120b anchor produces 324.7 million tokens an hour, 237.1 billion a month, so u = 0.84%. Its own cost is EUR 14.67 x 730 = EUR 10,712 a month, EUR 5.36 per million tokens, against a hosted list output price of USD 0.60 (EUR 0.52), about EUR 1,043 a month before input tokens. Owning breaks even with that price at u = 8.7%, ten times the assumed demand, so the form is a hosted per-token service and the trigger a tenfold rise in demand. The hosted list is a price reference, not an eligible supplier: its hosting location was not checked.

At about EUR 12,500 a year for output tokens alone the hosted option is far below the EUR 216,000 sub-central threshold of Directive 2014/24/EU, Article 4. Chapter 25 supersedes this sentence for the worked case: with input tokens the hosted cost is EUR 59,478 a year, and its Table 25.5 shows that a four-year term passes EUR 216,000. Below the threshold the Directive's award rules, Article 67 among them, do not apply and Swedish law governs: Lag (2016:1145) 19 a kap. 2 § allows direct award where the value is estimated to fall below SEK 700,000, but for a service listed in Annex 2 to the Act the threshold of 5 kap. 1 § applies instead. The owned option, about EUR 129,000 a year, would pass EUR 216,000 within two years, and Table 21.2 would then be the Article 68(2) method.

**Hansa Mutual** runs German colocation for a fixed inference estate for regulated workloads; its measure is cost per claim (Chapter 25 holds the ledger record of the worked case, TKL-HM-2501). Assume (A) two 8x B200 servers, 4 million agent-handled claims a year and 200,000 output tokens a claim including reasoning and tool-loop steps, on the DeepSeek-R1 anchor (56,121.3 tokens/s), used as the benchmark's reasoning workload and not as a model recommendation. Capacity is 3,539.7 billion tokens a year and demand 800 billion, so u = 22.6%. At the German power price the own cost is EUR 271,593 a year excluding taxes and EUR 286,916 including them, EUR 0.0679 and 0.0717 a claim, against EUR 0.0585 for pay-per-use rent at b = 1 (EUR 234,137 a year). There rent is cheaper by EUR 37,000 to 53,000 a year, because u = 22.6% is below u* = a* = 26.2% to 27.7%. At b = 0.75 rent is EUR 0.0780 a claim (EUR 312,183 a year) and owning is cheaper by EUR 40,600 (excluding taxes) or EUR 25,300 (including), because u* = 0.75 a* = 19.7% to 20.8% is below 22.6%; in occupancy terms a = u / b = 30.1% exceeds a*. The bases meet at b = 0.86 (excluding taxes) and 0.82 (including): rent wins above that busy-hour load and owning below it. The record holds no measured b, so the verdict is open. Chapter 25 states its result, an owned server with a cloud second route at EUR 0.039 to 0.041 a claim against EUR 0.0585, on the b = 1 basis, the most favourable to rent; on b = 0.75 its comparator would be EUR 0.078 and it is not recomputed here. Pay-per-use rent does not buy residency, exit control or committed capacity, so neither gap is the price of control. This estate case is not the cloud agent of Chapter 2, which makes five calls of 30,000 input and 1,500 output tokens, 7,500 output tokens a claim, against a placeholder ceiling of EUR 0.20 a claim that prices input and output tokens. The estate case has 200,000 output tokens a claim, about 27 times as many, because it assumes reasoning and tool-loop steps on a large mixture-of-experts anchor, and its EUR 0.0679 to 0.0717 is a modelled own cost of output tokens, not a price. Workload, boundary and kind differ, so the larger workload costing less per claim is no contradiction; Chapter 25 treats them as two workloads. The research cluster is not priced: the model does not cover **W1 Train**.

## Summary

Cost per token is the last term of the token ledger, built here as euro per million tokens from the cost layers of **L1 Silicon** to **L5 Energy**, staff and capital, for **W2 Prefill** and **W3 Decode**. About two thirds of the own cost of a token is capital recovery; electricity is 6.7 to 7.1% at the Swedish price excluding taxes and 15.5 to 16.2% at the German price including taxes. Cost per token is proportional to 1/u by construction: at 60% of paid hours an 8-GPU B200 server costs EUR 0.0685 per million Llama 2 70B tokens, and double that at 30%. "Utilisation" names at least two readings that differ by 2.4 times in two training clusters; the one external measurement of a serving fleet is Alibaba's allocation, 17.7% of 30,000 GPUs serving 1.35% of requests, in the authors' own system. T2 is consistent for the narrow claim that a ledger entry needs u, not tested against a peak-operations ranking, and open as stated; the support rests on E5 inputs.

Owning equals pay-per-use rent at an occupancy a* of about 25% of paid hours with load (10 to 27% across pay-per-use lists). As a utilisation the break-even is 25% if the renter runs at saturation and 17 to 20% at headroom 0.7 to 0.8, and Hansa's verdict reverses between the two (rent cheaper at b = 1, owning cheaper below b of 0.82 to 0.86). a* moves with the assumed server price (21 to 29% at 1.3 to 2.0 times) and the cost of capital (27.7% to 30.0% at 12% and 15%). There is no break-even against committed rent, which costs 2.8 to 3.6 times the modelled own cost, about 1.3 under stacked adverse assumptions; the model cannot tell an omitted cost from a scarcity premium. Seven filers extended a server life and Amazon shortened a subset; the filings state policy without an economic life. Financing concentrates risk in suppliers and in two customers of one issuer, without a verdict in the filings. T3 reads: "Buildings are slower than the vendor cadence of chips: grid connection and construction take years and the buildings last decades, while vendors release a new generation about once a year (*expected*) and buyers keep accelerators for about five to six years (accounting life). The site and the power are decided before the chip." Its outlasting clause is consistent with Meta's filing (buildings over 25 to 30 years against 5 to 5.5 for servers), an accounting fact that is not the replacement cycle; filed server lives run from 2 to 6 years (Table 21.6), the basis of "about five to six years". The cadence and the late-binding clause are not tested here, so T3 is open as stated.

T5 is consistent for term and region and open as stated: on-demand rent was 1.11 to 2.66 times committed rent in the lists, and the market discount for a three-year commitment fell from 22% to 7% in a year. That is a price of optionality, not evidence that dependency is an architectural risk. It is open for sovereignty, where no premium is documented beyond region differences of 7 to 30% on hyperscaler lists, and for lock-in and sourcing, which the chapter did not price. T0 is not tested here. In Europe procurement law requires the cost method to be disclosed, funding shares are ceilings of 50% and 17%, and the State-aid position of compute funding is not established. Chapter 22 sets out the obligations that bear on these choices.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Operations.* The Transformed Architecture, Book 10. ([6, Nordqvist, 2026](29_references.md#source-6))
3. **Michael, A. and Cottier, B. (Epoch AI) (2026).** *Servers account for 60% of the total cost of ownership of a one-gigawatt AI data center.* Epoch AI Data Insight, 14 May 2026. ([881, Michael & A. and Cottier, 2026](29_references.md#source-881))
4. **Cottier, B., Rahman, R., Fattorini, L., Maslej, N., Besiroglu, T. and Owen, D. (2024).** *The rising costs of training frontier AI models.* arXiv:2405.21015 (v2, 7 February 2025). ([1165, Cottier et al., 2024](29_references.md#source-1165))
5. **Pilz, K. F., Sanders, J., Rahman, R. and Heim, L. (2025).** *Trends in AI Supercomputers.* arXiv:2504.16026 (v2, 23 April 2025). ([1169, Pilz et al., 2025](29_references.md#source-1169))
6. **Eurostat (2026).** *Electricity prices for non-household consumers - bi-annual data* (dataset nrg_pc_205; data updated 19 October 2026). Eurostat dissemination API. ([1166, Eurostat, 2026](29_references.md#source-1166))
7. **CBRE (2026).** *Data centre capacity pricing in Europe set for double-digit growth amid supply constraints.* CBRE press release, 14 May 2026. ([1167, CBRE, 2026](29_references.md#source-1167))
8. **Donnellan, D. et al. (Uptime Institute) (2025).** *Uptime Institute Global Data Center Survey 2025.* Uptime Institute Keynote Report 180, July 2025. ([834, Uptime Institute, 2025](29_references.md#source-834))
9. **Grattafiori, A. et al. (Meta) (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([15, Llama Team, 2024](29_references.md#source-15))
10. **Hu, Q. et al. (Shanghai AI Laboratory) (2024).** *Characterization of Large Language Model Development in the Datacenter.* arXiv:2403.07648 (v2, 3 April 2024). ([1171, Hu et al., 2024](29_references.md#source-1171))
11. **Xiang, Y. et al. (2025).** *Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market.* Alibaba Group and Peking University (SOSP 2025). ([1172, Xiang et al., 2025](29_references.md#source-1172))
12. **MLCommons (2026).** *MLPerf Inference Rules (inference_rules.adoc).* MLCommons. ([29, MLCommons, 2026](29_references.md#source-29))
13. **MLCommons (2025).** *MLPerf Inference v5.1 results (inference_results_v5.1, summary_results.json).* MLCommons. ([786, MLCommons, 2025](29_references.md#source-786))
14. **MLCommons (2026).** *MLPerf Inference v6.1 results (inference_results_v6.1, summary.csv).* MLCommons. ([353, MLCommons, 2026](29_references.md#source-353))
15. **NVIDIA (2026).** *NVIDIA DGX B200.* NVIDIA Corporation. ([45, NVIDIA, n.d.](29_references.md#source-45))
16. **NVIDIA (2026).** *H100 GPU.* NVIDIA Corporation. ([43, NVIDIA, n.d.](29_references.md#source-43))
17. **NVIDIA (2026).** *H200 GPU.* NVIDIA Corporation. ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148))
18. **Patel, D. and Nishball, D. (SemiAnalysis) (2025).** *H100 vs GB200 NVL72 Training Benchmarks.* SemiAnalysis newsletter, 20 August 2025. ([1168, Patel et al., 2025](29_references.md#source-1168))
19. **Nebius (2026).** *AI Cloud pricing.* Nebius Group N.V. ([798, Nebius, 2026](29_references.md#source-798))
20. **Silicon Data (2026).** *H100 Rental Price Index (Neo-Cloud, SDH100RT).* Silicon Data. ([800, Silicon Data, 2026](29_references.md#source-800))
21. **CoreWeave, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026* (filed 12 November 2026). U.S. Securities and Exchange Commission. ([1164, CoreWeave & Inc, 2026](29_references.md#source-1164))
22. **SemiAnalysis (2026).** *InferenceX v2: NVIDIA Blackwell vs AMD vs Hopper.* SemiAnalysis. ([187, Patel et al., 2026](29_references.md#source-187))
23. **Together AI (2026).** *Together AI pricing.* Together AI. ([1177, Together AI, 2026](29_references.md#source-1177))
24. **DeepInfra (2026).** *openai/gpt-oss-120b.* DeepInfra. ([1178, DeepInfra, 2026](29_references.md#source-1178))
25. **OpenAI (2026).** *Reasoning models.* OpenAI API documentation. ([56, OpenAI, n.d.](29_references.md#source-56))
26. **Amazon Web Services (2026).** *AWS Price List Bulk API, Amazon EC2 offer file, regions us-east-1 and eu-north-1 (publicationDate 2026-12-03T19:01:39Z).* Amazon Web Services. ([1155, AWS, 2026](29_references.md#source-1155))
27. **Microsoft (2026).** *Azure Retail Prices REST API (prices.azure.com), queries on armSkuName Standard_ND96isr_H100_v5, Standard_ND96isr_H200_v5, Standard_ND96is_MI300X_v5 and Standard_ND128isr_NDR_GB200_v6, currency USD.* Microsoft Azure. ([1156, Microsoft, 2026](29_references.md#source-1156))
28. **Google Cloud (2026).** *Accelerator-optimized pricing (GPU-accelerated machines pricing).* Google Cloud. ([1157, Google Cloud, 2026](29_references.md#source-1157))
29. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML pricing.* Amazon Web Services. ([234, AWS, 2026](29_references.md#source-234))
30. **CoreWeave (2026).** *CoreWeave Cloud Pricing.* CoreWeave, Inc. ([1159, CoreWeave, 2026](29_references.md#source-1159))
31. **Lambda (2026).** *GPU cloud pricing: rent NVIDIA H100, H200, and B200.* Lambda, Inc. ([1160, Lambda, 2026](29_references.md#source-1160))
32. **OVHcloud (2026).** *OVHcloud public order catalogue for Public Cloud, subsidiary FR, currency EUR (api.ovh.com/1.0/order/catalog/public/cloud).* OVHcloud. ([1161, OVHcloud, 2026](29_references.md#source-1161))
33. **Scaleway (2026).** *Public product catalogue, product type instance (api.scaleway.com product-catalog v2alpha1).* Scaleway. ([1162, Scaleway, 2026](29_references.md#source-1162))
34. **Nishball, D. (2026).** *The Great GPU Shortage – Rental Capacity – Launching our H100 1 Year Rental Price Index.* SemiAnalysis. ([802, SemiAnalysis, 2026](29_references.md#source-802))
35. **Silicon Data (2026).** *H100 index, May 2026: two tiers, two regimes.* ([1290, Silicon Data, 2026](29_references.md#source-1290))
36. **Silicon Data (2026).** *GPU rental term structure, H100 and B200, Nov 2025 to Nov 2026 (note on rents against the forward curve).* Silicon Data Inc. ([1163, Silicon Data, 2026](29_references.md#source-1163))
37. **SemiAnalysis (2026).** *H100 Daily & Contract Pricing Index: GPU Spot-Contract Composite Index methodology.* SemiAnalysis. ([801, SemiAnalysis, 2026](29_references.md#source-801))
38. **Amazon Web Services (2025).** *Pricing and usage model updates for Amazon EC2 instances accelerated by NVIDIA GPUs* (posted 5 June 2025). Amazon Web Services, What's New. ([1154, AWS, 2025](29_references.md#source-1154))
39. **IFRS Foundation (2026).** *International Accounting Standard 16 Property, Plant and Equipment.* IFRS Foundation. ([1151, IFRS Foundation, 2026](29_references.md#source-1151))
40. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([141, Alphabet, 2026](29_references.md#source-141))
41. **Alphabet Inc. (2024).** *Form 10-K for the fiscal year ended December 31, 2023.* U.S. Securities and Exchange Commission. ([1144, Alphabet Inc, 2024](29_references.md#source-1144))
42. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026.* U.S. Securities and Exchange Commission. ([1145, Microsoft, 2026](29_references.md#source-1145))
43. **Microsoft Corporation (2023).** *Form 10-K for the fiscal year ended June 30, 2023.* U.S. Securities and Exchange Commission. ([1146, Microsoft, 2023](29_references.md#source-1146))
44. **Oracle Corporation (2026).** *Form 10-K for the fiscal year ended May 31, 2026.* U.S. Securities and Exchange Commission. ([1148, Oracle Corporation, 2026](29_references.md#source-1148))
45. **Oracle Corporation (2025).** *Form 10-K for the fiscal year ended May 31, 2025.* U.S. Securities and Exchange Commission. ([1149, Oracle Corporation, 2025](29_references.md#source-1149))
46. **Amazon.com, Inc. (2025).** *Form 10-K for the fiscal year ended December 31, 2024.* U.S. Securities and Exchange Commission. ([1147, Amazon, 2025](29_references.md#source-1147))
47. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([3380, Amazon, 2026](29_references.md#source-3380))
48. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([3381, Meta, 2026](29_references.md#source-3381))
49. **CoreWeave, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([1142, CoreWeave & Inc, 2026](29_references.md#source-1142))
50. **Nebius Group N.V. (2026).** *Form 20-F for the fiscal year ended December 31, 2025.* U.S. Securities and Exchange Commission. ([3382, Nebius, 2026](29_references.md#source-3382))
51. **OVHcloud (2025).** *Document d'enregistrement universel 2025 (exercice clos le 31 août 2025).* OVHcloud / Autorité des marchés financiers. ([1153, OVHcloud, 2025](29_references.md#source-1153))
52. **SemiAnalysis (2025).** *InferenceMAX open source inference benchmarking.* SemiAnalysis. ([36, Chen et al., 2025](29_references.md#source-36))
53. **Emberson, L., Snodin, B. and Owen, D. (2025).** *Leading AI chip designs are used for around four years in frontier training.* Epoch AI. ([1152, Ember, 2025](29_references.md#source-1152))
54. **U.S. Securities and Exchange Commission (2026).** *Petition for rulemaking 4-910 (AI compute asset disclosure), 7 July 2026.* ([1293, U.S. Securities and Exchange Commission, 2026](29_references.md#source-1293))
55. **Fortune (2025).** *The Big Short investor closing Scion, AI bubble and depreciation explained.* ([1292, Fortune, 2025](29_references.md#source-1292))
56. **CoreWeave, Inc. (2026).** *CoreWeave Inc - Q3 2026 Earnings Call (Proofread Transcript).* CoreWeave investor relations. ([1150, CoreWeave & Inc, 2026](29_references.md#source-1150))
57. **CoreWeave, Inc. (2026).** *CoreWeave Q2 2026 Earnings Call (corrected transcript, 11 August 2026).* ([1291, CoreWeave & Inc, 2026](29_references.md#source-1291))
58. **NVIDIA Corporation (2026).** *NVIDIA Corp. (NVDA) Q2 2027 Earnings Call, 26 August 2026* (corrected transcript, FactSet CallStreet). NVIDIA investor relations. ([1170, NVIDIA Corporation, 2026](29_references.md#source-1170))
59. **NVIDIA Corporation (2026).** *Form 10-Q for the quarterly period ended July 26, 2026* (filed 26 August 2026). U.S. Securities and Exchange Commission. ([1123, NVIDIA Corporation, 2026](29_references.md#source-1123))
60. **Meta Platforms, Inc. (2026).** *Form 10-Q for the quarterly period ended September 30, 2026.* U.S. Securities and Exchange Commission. ([143, Meta, 2026](29_references.md#source-143))
61. **Nscale plc (2026).** *Amendment No. 1 to Form S-1 Registration Statement* (filed 12 November 2026). U.S. Securities and Exchange Commission. ([1173, Nscale plc, 2026](29_references.md#source-1173))
62. **Google Cloud (2026).** *Cloud TPU pricing.* Google Cloud. ([1158, Google Cloud, 2026](29_references.md#source-1158))
63. **European Parliament and Council of the European Union (2014).** *Directive 2014/24/EU of 26 February 2014 on public procurement and repealing Directive 2004/18/EC* (consolidated version of 1 January 2026). Publications Office of the European Union. ([675, European Union, 2014](29_references.md#source-675))
64. **European Commission (2025).** *Commission Delegated Regulation (EU) 2025/2152 of 22 October 2025 amending Directive 2014/24/EU in respect of the thresholds for public supply, service and works contracts, and design contests for the years 2026-2027.* OJ L, 23.10.2025. ([1294, European Commission, 2025](29_references.md#source-1294))
65. **Sveriges riksdag (2016).** *Lag (2016:1145) om offentlig upphandling.* Svensk författningssamling. ([1174, Sveriges riksdag, 2016](29_references.md#source-1174))
66. **European Commission, Directorate-General for Digital Services (2025).** *Cloud Sovereignty Framework, Version 1.2.1 (October 2025).* European Commission. ([1175, European Commission, 2025](29_references.md#source-1175))
67. **European Commission (2026).** *Commission advances cloud sovereignty through strategic procurement.* European Commission, 17 April 2026. ([765, European Commission, 2026](29_references.md#source-765))
68. **Council of the European Union (2024).** *Council Regulation (EU) 2024/1732 of 17 June 2024 amending Regulation (EU) 2021/1173 as regards a EuroHPC initiative for start-ups in order to boost European leadership in trustworthy artificial intelligence.* Official Journal of the European Union, L, 19.6.2024. ([112, Council of the European Union, 2024](29_references.md#source-112))
69. **Council of the European Union (2026).** *Council Regulation (EU) 2026/150 of 16 January 2026 amending Regulation (EU) 2021/1173 on establishing the European High Performance Computing Joint Undertaking.* Official Journal of the European Union, L, 19.1.2026. ([113, Council of the European Union, 2026](29_references.md#source-113))
70. **European High Performance Computing Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy a New AI-Optimised Supercomputer in Sweden.* EuroHPC JU, 21 April 2026. ([205, EuroHPC JU, 2026](29_references.md#source-205))
71. **EuroHPC Joint Undertaking (2026).** *Sweden (AI Factories).* European High Performance Computing Joint Undertaking. ([766, EuroHPC JU, 2026](29_references.md#source-766))
72. **EuroHPC Joint Undertaking (2026).** *AI Factories Access Modes.* European High Performance Computing Joint Undertaking. ([733, EuroHPC JU, 2026](29_references.md#source-733))
73. **European Union (2016).** *Consolidated version of the Treaty on the Functioning of the European Union, Article 107.* Official Journal of the European Union, C 202, 7.6.2016, p. 91. ([1176, European Union, 2016](29_references.md#source-1176))
74. **European Central Bank (2026).** *Euro foreign exchange reference rates, USD and SEK, observations of 2026-12-04 (dataset EXR, daily).* ECB Data Portal. ([1289, ECB, 2026](29_references.md#source-1289))
