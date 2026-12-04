# Appendix A: cost-per-token model (Chapter 21)

*Appendix to Chapter 21. Illustrative: every number depends on stated assumptions (A) and on inputs from the evidence record (research/claims_21.md) at the as-of date 2026-12-04. The model is the book's own worked example, not a quotation or a forecast. FX of 1.15 USD per EUR is illustrative and is not an ECB reference rate.*

## A.1 Purpose and definitions

The model gives euro per million output tokens for a stated model, precision, context and latency limit, as a function of capital, facility, electricity, operations, utilisation and sourcing form (own-and-colocate, committed rent, pay-per-use rent). The throughput anchor is the MLPerf Inference Server-scenario result of one system at the benchmark's TTFT/TPOT limits (a saturated, latency-bounded figure). Utilisation u is defined as billable output tokens divided by the product of the anchor tokens per second and the paid seconds. It is not MFU and not driver-level GPU utilisation.

**Model.** For a system class h (8-GPU server or NVL72 rack):

- capital per hour = capex_h / FX x CRF(life, WACC) / 8,760, with CRF(n, r) = r / (1 - (1 + r)^-n)
- facility per hour = provisioned kW x [(facility capex x CRF(14, WACC) + non-energy opex) / FX] / 8,760
- energy per hour = kW at load x PUE x price per kWh (load power in every hour, conservative: idle draw is lower)
- own cost per hour F = (capital + facility + energy) x (1 + ops uplift), paid whether or not the system is used
- tokens per hour at the anchor, M = Server tokens/s x 3,600
- **u** = billable output tokens / (anchor tokens per second x paid seconds). It is one measured ratio, on paid hours, and it is the same quantity for the owner and for a renter who pays for every hour. It folds together idle hours, partial load, latency headroom and workload mismatch. It is not MFU (a training measure of FLOP/s against peak, 21H-01, 21H-03) and not driver-level "GPU utilisation" (21H-07). The anchor is the saturation throughput at the benchmark's latency limits (21K-11, 21K-12); a service that keeps headroom runs below it even in busy hours.
- decomposition (for the break-even only): u = a x b, where a is occupancy (share of paid hours with load) and b is headroom (load in those hours as a share of the anchor, A: 0.7 to 0.8).
- own cost per million tokens = F / (u x M / 10^6)
- committed rent per million tokens = (GPUs x rent per GPU-hour / FX) / (u x M / 10^6): the customer pays for every hour, used or not, and divides by the same u as the owner. The ratio committed rent / own cost is therefore the ratio of two hourly prices and does not depend on u or on the anchor.
- pay-per-use rent per million tokens = (GPUs x rent per GPU-hour / FX) / (b x M / 10^6): the customer pays only for hours with load and releases the instance otherwise (an upper bound of flexibility: instances must be released at no cost and found again when needed). Owning is cheaper when occupancy a > a* = F / (GPUs x rent per hour). The break-even occupancy a* does not depend on b. In saturation terms u* = b x a*, so a* (equal to u* only at b = 1) is the upper bound of u*, and u* at b = 0.7 to 0.8 is 17% to 20% for the H200 and B200 against the Nebius list.
- u* and a* are ratios of a modelled hourly cost to a list price per hour. They do not depend on the throughput anchor, the model served or the precision, which is why they are the same for all anchors of one hardware class.

## A.2 Inputs

| Input | Value in the base case | Ledger ID or label | Note |
|---|---|---|---|
| MLPerf Server tokens/s, Llama 2 70B, 8x H200 fp8 (v5.1, Nebius) | 34,029.4 | 21K-03 (src 2181) | E1, per system, TTFT/TPOT 2000/200 ms (21K-12) = at most 5 tokens/s per user |
| same, 8x B200 fp4 (v5.1, NVIDIA row) | 99,123.0 | 21K-04 | E1; MIXED SUBMITTERS: throughput is NVIDIA's row, power is a Lenovo run at 99,203.9 tokens/s (21K-14); v6.1 CoreWeave 102,398 (21K-05) |
| Llama 3.1 405B Server, 8x H200 fp8 / 8x B200 fp4 | 295.36 / 1,240.42 | 21K-08 | 6000/175 ms; B200 is fp4, H200 fp8 |
| DeepSeek-R1 Server, 8x B200 fp4, v5.1 (NVIDIA) / v6.1 (CoreWeave) | 18,592.2 / 56,121.3 | 21K-09 | 2000/80 ms = 12.5 tokens/s per user; counts reasoning tokens as output; same hardware class, different submitters and stacks, so the 3.02x is not isolated to software |
| gpt-oss-120b Server, 8x B200 fp4 (v6.1) | 90,204.7 | 21K-10 | MoE; 3000/80 ms |
| DeepSeek-R1 Server, GB200 NVL72 (72 GPUs, v6.1) | 395,940 | 21K-09 | rack-scale anchor |
| Server power at load, 8x B200 | 10.437 kW (wall) | 21K-14 | derived mean of the Lenovo PTD log (E1 derived); 21K-15 gives 9.56 kW on the 405B run |
| Server power, 8x H200 | 7.0 kW | ASSUMPTION: 8 x 700 W TDP (21K-16) x 1.25 | no H100 or H200 power log in the ledger (21K Not verified) |
| Provisioned kW per loaded kW | 14.3 / 10.437 = 1.370 | 21K-17 / 21K-14 | DGX B200 maximum over measured mean; applied to H200 as ASSUMPTION |
| GB200 NVL72 rack power | 120 kW (load and provisioned) | 21K-18 | "approximately", nominal; OEM figures higher |
| Server capital, H100/H200-class 8-GPU server | USD 250,000 | 21H-18 (E5, H100, hyperscaler volume) | ASSUMPTION that H200 costs the same; no H200 price in any ledger |
| Server capital, B200 8-GPU server | USD 400,000 | ASSUMPTION: 1.6 x USD 250,000 | ratio from the all-in GB200 NVL72 to H100 per GPU, 1.6 to 1.7 stated, 1.73 by arithmetic (21H-18); no HGX B200 price in any ledger |
| Rack capital, GB200 NVL72 | USD 3.9 million all-in | 21H-18 (E5) | USD 54,167 per GPU |
| Facility capex | USD 11,433 per kW of IT | 21H-10 (E5) | cross-check Stockholm USD 12.3 per W (21H-28, E5) |
| Facility non-energy opex | USD 309 per kW-year | 21H-11 (E5): 143 + 120 + 40 + 6 | US taxes included; Europe not available |
| Facility life | 14 years | 21H-12 | |
| Colocation alternative | EUR 145 per kW per month | 21H-29 (E5), ASSUMPTION that it is monthly | CBRE does not state the period; ceiling for new 20 MW+ capacity; may exclude power |
| Server life | 5 years base; 3, 4, 6 in the sensitivity | ASSUMPTION; accounting lives 5 to 6 years (21F-01, 21F-11, 21F-17, 21F-25, 21F-45), Nebius 4 then 5 (21F-35, 21F-36); frontier-use median 2.7 to 3.9 years (21F-44) | accounting life is a policy, not an economic life (21F Notes) |
| Cost of capital | 8% base; 12% and 15% variants (4% to 15% in the tornado) | ASSUMPTION; ledger borrowing: CoreWeave recourse DDTL effective rates 9% to 15%, non-recourse 7% (21I-02) | Epoch's CRFs imply 6.4% (5 y) and 9.2% (14 y), see Ledger issues; 8% is a hyperscaler-type rate, a leveraged neocloud pays more |
| PUE | 1.3 (1.14 and 1.54 in the sensitivity) | ASSUMPTION within 21H-13 (1.14) and 21H-24 (1.54; 1.44 at 20 MW+; 1.3 or better for 15%) | |
| Electricity, Sweden, band IF, 2025-S2 | EUR 0.0728 excl. taxes; 0.0917 incl. | 21H-26 (E2) | band IF is 70 to 150 GWh a year, 8 to 17 MW continuous (21H-26) |
| Electricity, Germany, band IF, 2025-S2 | EUR 0.1283 excl.; 0.1869 incl. | 21H-26 (E2) | |
| Headroom b (break-even only) | 0.75 in the short model; 1.0, 0.8, 0.7 in table 12 | ASSUMPTION | serving at 70% to 80% of benchmark saturation to meet latency in busy hours |
| Operations uplift | 10% of capital + facility + energy | ASSUMPTION | staff, support, software; Epoch labour is only about USD 40 per kW-year (21H-11) |
| FX | 1.15 USD per EUR | ILLUSTRATIVE, not an ECB reference rate | the ledgers hold no ECB rate; EUR rows (OVHcloud, Scaleway, Eurostat) are not converted |
| Rent, H200, on-demand / market | USD 5.40 / 3.76 per GPU-hour | 21G-22 (Nebius list, E3) / 21G-25 (Silicon Data index, E5) | other offers in table 4 |
| Rent, B200, on-demand / market | USD 8.50 / 7.64 | 21G-22 / 21G-25 | |
| Rent, GB200 NVL72 | USD 13.77 on-demand (CoreWeave) / 11.90 3-year (Azure, 47.59 / 4) | 21G-18 / 21G-14 | |
| Hosted gpt-oss-120b output price | USD 0.60 (Together, Fireworks), 0.17 (DeepInfra) per million | 21K-25 (E3) | price, not cost |


## A.3 The short artefact (printed in the chapter)

```python
# Chapter 21: EUR per million output tokens, own-and-colocate against rent. ILLUSTRATIVE.
# [21x-nn] = ledger row; A = ASSUMPTION (illustrative, not a source); FX is not an ECB rate.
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

Output:

```
EUR per million output tokens. u = billable tokens / (anchor tokens/s x paid seconds); b = headroom of a pay-per-use renter (A)
pay-per-use = R/(b*M), paid only for hours with load; u* = b * own/h / R/h; committed = R/(u*M), paid every hour, same u as own
anchor                       own/h | own u=30/60/90 | pay-per-use b=1.0 (u*) | pay-per-use b=0.8 (u*) | committed u=30/60/90
Llama2-70B  H200 fp8 Nebius   9.34 | 0.254/0.127/0.0847 |            0.307 (25%) |            0.383 (20%) | 0.712/0.356/0.237
Llama2-70B  B200 fp4 NVIDIA  14.67 | 0.137/0.0685/0.0457 |            0.166 (25%) |            0.207 (20%) | 0.496/0.248/0.165
Llama3.1-405B B200 NVIDIA    14.67 | 11/5.48/3.65 |             13.2 (25%) |             16.6 (20%) | 39.7/19.8/13.2
gpt-oss-120b B200 CoreWeave  14.67 | 0.151/0.0753/0.0502 |            0.182 (25%) |            0.228 (20%) | 0.546/0.273/0.182
Index rent / own cost = 3.6 (B200), 2.8 (H200) at any u (E5 index, not a contract); u* does not depend on the anchor.
```

## A.4 The full model

```python
#!/usr/bin/env python3
"""Chapter 21, full cost-per-token model (Book 17, AI Hardware). Run: python3 -I full_model.py

Money is computed in EUR. Every input is a ledger value (ledger ID in a comment) or a labelled
ASSUMPTION ("A"). All figures are ILLUSTRATIVE: the model shows structure and sensitivity,
it is not a price quotation. USD figures in the ledgers are converted at FX, an illustrative
rate (USD per EUR) that is NOT an ECB reference rate (none is in the ledgers).

Definition of utilisation u (used throughout, not MFU):
    u = billable output tokens in a period / (anchor tokens per second x paid seconds in the period)
The anchor is the MLPerf Inference Server-scenario throughput of one system at the stated model,
precision and TTFT/TPOT limits (a saturated, latency-bounded benchmark figure, 21K-11, 21K-12).
u therefore folds together idle hours, partial load, headroom kept for latency and any mismatch
between the customer's workload and the benchmark. It is measured on hours that are paid for.
"""
import copy
import math

# ---------------------------------------------------------------- inputs
BASE = dict(
    fx=1.15,          # A: USD per EUR, illustrative, not an ECB rate
    wacc=0.08,        # A: cost of capital; Epoch's CRFs 0.24 (5 y) and 0.13 (14 y) imply 6.3% and 9.4% [21H-12]
    life=5,           # A: years over which server capex is recovered (accounting lives 5 to 6 y [21F]; economic life: see appendix)
    fac_life=14,      # facility life, Epoch [21H-12]
    pue=1.3,          # A: scenario between Epoch 1.14 [21H-13] and Uptime 1.54, 1.44 for 20 MW+ [21H-24]
    kwh=0.0728,       # EUR/kWh, Sweden band IF, excl. taxes and levies, 2025-S2 [21H-26]
    ops=0.10,         # A: uplift for staff, support and software on own hardware (not in the ledgers)
    fac_capex=11433,  # USD per kW of IT, Epoch 1 GW model [21H-10] (cross-check: Turner & Townsend Stockholm 12.3 USD/W [21H-28])
    fac_opex=309,     # USD per kW-year, Epoch opex without energy: taxes 143 + maintenance 120 + labour 40 + water 6 [21H-11]
    fac_override_eur=None,  # EUR per kW-year; if set replaces the two lines above (colocation case)
    capex_mult=1.0, kw_mult=1.0, tps_mult=1.0, fac_mult=1.0,
)
COLO_EUR_KW_YEAR = 145 * 12   # A: CBRE EUR 145/kW as a MONTHLY rent [21H-29]; period not stated by CBRE, a ceiling, power may be excluded

# hardware classes: usd capex per system, kW at load (wall), provisioning factor, GPUs, rent USD per GPU-hour (on-demand, committed/market)
HW = {
    # H200: A = H100 server all-in 250k [21H-18] (H200 price not in the ledgers); kW = 8 x 700 W TDP [21K-16] x 1.25 (A, no H200 power log, 21K Not verified)
    # rent: Nebius on-demand 5.40 [21G-22]; Silicon Data H200 index 3.76 [21G-25]
    "H200": dict(gpus=8, capex=250e3, kw=7.0, prov=14.3 / 10.437, rent=(5.40, 3.76)),
    # B200: A = 1.6 x H100 server (all-in per-GPU ratio GB200 NVL72 to H100 is 1.6 to 1.7 [21H-18]; no HGX B200 price in the ledgers)
    # kW = 10,437 W mean wall power, Lenovo 8x B200 Llama 2 70B Server [21K-14]; provisioning = DGX B200 max 14.3 kW [21K-17] / 10.437
    # rent: Nebius on-demand 8.50 [21G-22]; Silicon Data B200 index 7.64 [21G-25]
    "B200": dict(gpus=8, capex=400e3, kw=10.437, prov=14.3 / 10.437, rent=(8.50, 7.64)),
    # GB200 NVL72: rack all-in 3.9 M USD [21H-18]; rack power ~120 kW [21K-18] (nominal, taken as load and provisioning)
    # rent: CoreWeave on-demand 13.77 per GPU [21G-18]; Azure ND GB200 v6 3-year reservation 47.59 per hour / 4 GPUs = 11.90 [21G-14]
    "GB200": dict(gpus=72, capex=3.9e6, kw=120.0, prov=1.0, rent=(13.77, 11.90)),
}
# anchors: (label, hw, MLPerf Server tokens/s per system, ledger, precision, TTFT/TPOT limit, submitter, TPOT limit in ms)
ANCH = [
    ("Llama 2 70B  H200 (v5.1)", "H200", 34029.4, "21K-03", "fp8", "2000/200 ms", "Nebius", 200),
    ("Llama 2 70B  B200 (v5.1)", "B200", 99123.0, "21K-04", "fp4", "2000/200 ms", "NVIDIA (power: Lenovo run, 21K-14)", 200),
    ("Llama 2 70B  B200 (v6.1)", "B200", 102398.0, "21K-05", "fp4", "2000/200 ms", "CoreWeave", 200),
    ("Llama 3.1 405B H200 (v5.1)", "H200", 295.36, "21K-08", "fp8", "6000/175 ms", "Nebius", 175),
    ("Llama 3.1 405B B200 (v5.1)", "B200", 1240.42, "21K-08", "fp4", "6000/175 ms", "NVIDIA", 175),
    ("DeepSeek-R1  B200 (v5.1)", "B200", 18592.2, "21K-09", "fp4", "2000/80 ms", "NVIDIA", 80),
    ("DeepSeek-R1  B200 (v6.1)", "B200", 56121.3, "21K-09", "fp4", "2000/80 ms", "CoreWeave (different submitter from v5.1)", 80),
    ("gpt-oss-120b B200 (v6.1)", "B200", 90204.7, "21K-10", "fp4", "3000/80 ms", "CoreWeave", 80),
    ("DeepSeek-R1  GB200 NVL72 (v6.1)", "GB200", 395940.0, "21K-09", "fp4", "2000/80 ms", "NVIDIA", 80),
]
HOSTED_USD_PER_M_OUT = {"Together AI": 0.60, "Fireworks AI": 0.60, "DeepInfra": 0.17}  # gpt-oss-120b output [21K-25]
EPOCH_CRF = {"5y server 0.24": (5, 0.24), "14y facility 0.13": (14, 0.13)}              # [21H-12]


def crf(n, r):
    return r / (1 - (1 + r) ** -n)


def implied_rate(n, c):
    lo, hi = 1e-4, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if crf(n, mid) < c else (lo, mid)
    return mid


def fac_eur_kw_year(p):
    if p["fac_override_eur"] is not None:
        return p["fac_override_eur"] * p["fac_mult"]
    return (p["fac_capex"] * crf(p["fac_life"], p["wacc"]) + p["fac_opex"]) / p["fx"] * p["fac_mult"]


def server_hour(hw, p):
    """EUR per system-hour, paid whether the system is used or not, split by component."""
    h = HW[hw]
    kw = h["kw"] * p["kw_mult"]
    cap = h["capex"] * p["capex_mult"] / p["fx"] * crf(p["life"], p["wacc"]) / 8760
    fac = kw * h["prov"] * fac_eur_kw_year(p) / 8760
    ene = kw * p["pue"] * p["kwh"]               # at load power in every hour (conservative: idle power is lower)
    ops = (cap + fac + ene) * p["ops"]
    return dict(capital=cap, facility=fac, energy=ene, ops=ops, total=cap + fac + ene + ops)


def mtok_hour(tps, p):
    return tps * p["tps_mult"] * 3600 / 1e6      # million output tokens per hour at u = 1


def own(a, u, p):
    return server_hour(a[1], p)["total"] / (u * mtok_hour(a[2], p))


def rent_hour(hw, which, p, price_usd=None, eur=False):
    h = HW[hw]
    price = h["rent"][which] if price_usd is None else price_usd
    return h["gpus"] * price / (1.0 if eur else p["fx"])


def rent_committed(a, u, p):                      # pays all hours, used or not
    return rent_hour(a[1], 1, p) / (u * mtok_hour(a[2], p))


def rent_ondemand(a, p):                          # pays only hours used (instances released when idle), u-independent
    return rent_hour(a[1], 0, p) / mtok_hour(a[2], p)


def breakeven_u(hw, p, which=0):                  # own cheaper than pay-per-use rent when u > u*
    return server_hour(hw, p)["total"] / rent_hour(hw, which, p)


def fmt(x):
    return f"{x:.3g}" if x < 10 else f"{x:,.1f}" if x < 1000 else f"{x:,.0f}"


def table(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "|".join("---" for _ in head) + "|")
    for r in rows:
        print("| " + " | ".join(str(c) for c in r) + " |")
    print()


def main():
    p = BASE
    fx = p["fx"]
    print("## 1. Base inputs and derived hourly costs (EUR per system-hour)\n")
    print("Facility cost: %.0f EUR per kW-year (Epoch-derived, WACC %.0f%%, 14 y); colocation case: %d EUR per kW-year (CBRE as monthly, A)\n"
          % (fac_eur_kw_year(p), p["wacc"] * 100, COLO_EUR_KW_YEAR))
    rows = []
    for hw in HW:
        s = server_hour(hw, p)
        g = HW[hw]["gpus"]
        rows.append([hw, g, f"{HW[hw]['capex']:,.0f}", HW[hw]["kw"], fmt(s["capital"]), fmt(s["facility"]), fmt(s["energy"]),
                     fmt(s["ops"]), fmt(s["total"]), fmt(s["total"] / g), f"{s['capital'] / s['total']:.0%}", f"{s['facility'] / s['total']:.0%}",
                     f"{s['energy'] / s['total']:.1%}"])
    table(["System", "GPUs", "Capex USD (A/21H-18)", "kW load", "Capital", "Facility", "Energy", "Ops uplift", "Total EUR/h", "EUR per GPU-h",
           "Capital share", "Facility share", "Energy share"], rows)
    print("Check of the capital recovery factors against Epoch (21H-12):\n")
    table(["Case", "CRF at WACC 8%", "Epoch CRF", "WACC implied by Epoch CRF"],
          [[k, f"{crf(n, p['wacc']):.4f}", c, f"{implied_rate(n, c):.3f}"] for k, (n, c) in EPOCH_CRF.items()])

    print("## 2. Own and rent per anchor at u = 30, 60, 90% (EUR per million output tokens)\n")
    rows = []
    for a in ANCH:
        mt = mtok_hour(a[2], p)
        rows.append([a[0], a[4], a[5], f"{1000 / a[7]:.1f}", a[6], a[3], f"{a[2]:,.1f}", fmt(mt)] + [fmt(own(a, u, p)) for u in (.3, .6, .9)]
                    + [fmt(rent_committed(a, u, p)) for u in (.3, .6, .9)] + [fmt(rent_ondemand(a, p))])
    table(["Anchor", "Prec.", "TTFT/TPOT", "Min tokens/s per user at the limit", "Submitter", "Ledger", "Tokens/s", "M tok/h", "Own 30%", "Own 60%", "Own 90%", "Committed 30%",
           "Committed 60%", "Committed 90%", "On-demand (any u)"], rows)

    print("## 3. Break-even utilisation u* (own equals pay-per-use rent; own is cheaper above u*)\n")
    rows = []
    for hw in HW:
        s = server_hour(hw, p)["total"]
        rows.append([hw, fmt(s / HW[hw]["gpus"]), fmt(rent_hour(hw, 0, p) / HW[hw]["gpus"]), f"{s / rent_hour(hw, 0, p):.1%}",
                     fmt(rent_hour(hw, 1, p) / HW[hw]["gpus"]), f"{s / rent_hour(hw, 1, p):.2f}"])
    table(["System", "Own EUR per GPU-h", "On-demand EUR per GPU-h", "u* vs on-demand", "Committed EUR per GPU-h", "Own / committed (cost ratio, any u)"], rows)
    print("Against committed rent the ratio does not depend on u: both pay for every hour, so the ratio is own per GPU-hour / rent per GPU-hour.\n")

    print("Capex multiple of the base server price at which own cost equals rent (base capex is an estimate, 21H-18, hyperscaler volume pricing):\n")
    rows = []
    for hw in HW:
        s0 = server_hour(hw, p)
        cp = s0["capital"] * (1 + p["ops"])
        oth = s0["total"] - cp
        rows.append([hw] + [f"{(u * rent_hour(hw, 0, p) - oth) / cp:.2f}" for u in (.3, .6, .9)] + [f"{(rent_hour(hw, 1, p) - oth) / cp:.2f}"])
    table(["System", "Own = on-demand at u 30%", "at u 60%", "at u 90%", "Own = committed rent (any u)"], rows)

    print("## 4. Break-even against ledger rental prices (own cost per GPU-hour / rent per GPU-hour)\n")
    # (label, hw, price per GPU-h, currency, type, ledger)
    RENTS = [
        ("Nebius on-demand H200", "H200", 5.40, "USD", "pay per use", "21G-22"),
        ("Silicon Data H200 index", "H200", 3.76, "USD", "market (contract-adjusted)", "21G-25"),
        ("OVHcloud h200-1920 (EUR 42.00 / 8)", "H200", 5.25, "EUR", "pay per use", "21G-23"),
        ("AWS p5en us-east-1 on-demand", "H200", 7.912, "USD", "pay per use", "21G-03"),
        ("AWS p5en EU (Stockholm) on-demand", "H200", 8.4658, "USD", "pay per use", "21G-05"),
        ("AWS Capacity Block p5e (8 x H200)", "H200", 6.866, "USD", "fixed period, paid in full", "21G-08"),
        ("Azure ND H200 v5 Sweden Central on-demand", "H200", 13.784, "USD", "pay per use", "21G-13"),
        ("Azure ND H200 v5 Sweden Central 1-year reserved", "H200", 60.50 / 8, "USD", "committed", "21G-13"),
        ("Azure ND H200 v5 Sweden Central 3-year reserved", "H200", 54.90 / 8, "USD", "committed", "21G-13"),
        ("Google a3-ultragpu-8g 3-year CUD (region presumed)", "H200", 37.208420822 / 8, "USD", "committed", "21G-16"),
        ("Nebius on-demand B200", "B200", 8.50, "USD", "pay per use", "21G-22"),
        ("Silicon Data B200 index", "B200", 7.64, "USD", "market (contract-adjusted)", "21G-25"),
        ("Lambda HGX B200 8-GPU on-demand", "B200", 7.69, "USD", "pay per use", "21G-20"),
        ("CoreWeave HGX B200 on-demand", "B200", 14.38, "USD", "pay per use", "21G-18"),
        ("AWS p6-b200 us-east-1 on-demand", "B200", 14.2416, "USD", "pay per use", "21G-04"),
        ("AWS p6-b200 EU (Stockholm) on-demand", "B200", 17.9053, "USD", "pay per use", "21G-05"),
        ("AWS Capacity Block p6-b200 (Stockholm)", "B200", 14.208, "USD", "fixed period, paid in full", "21G-08"),
        ("Google a4-highgpu-8g 3-year CUD (region presumed)", "B200", 7.09, "USD", "committed", "21G-16"),
        ("CoreWeave GB200 NVL72 on-demand (per GPU)", "GB200", 13.77, "USD", "pay per use", "21G-18"),
        ("Azure ND GB200 v6 3-year reserved (per GPU)", "GB200", 11.90, "USD", "committed", "21G-14"),
    ]
    rows = []
    for lab, hw, pr, cur, typ, led in RENTS:
        r_eur = pr if cur == "EUR" else pr / fx
        own_g = server_hour(hw, p)["total"] / HW[hw]["gpus"]
        rows.append([lab, hw, f"{pr:.2f} {cur}", f"{r_eur:.2f}", typ, led, fmt(own_g), f"{own_g / r_eur:.2f}"])
    table(["Rental offer", "Own class", "Price per GPU-h", "EUR per GPU-h", "Form", "Ledger", "Own EUR per GPU-h", "Own / rent = u* (pay per use) or cost ratio (committed)"], rows)

    print("## 5. Sensitivity to utilisation, 10% to 90% (EUR per million output tokens, own / committed rent)\n")
    us = [.1, .2, .3, .4, .5, .6, .7, .8, .9]
    rows = []
    for a in ANCH:
        rows.append([a[0] + " own"] + [fmt(own(a, u, p)) for u in us])
        rows.append([a[0] + " committed"] + [fmt(rent_committed(a, u, p)) for u in us])
    table(["Anchor"] + [f"{int(u * 100)}%" for u in us], rows)

    print("## 6. Sensitivity to life (3 to 6 years) and cost of capital, own, u = 60% (EUR per million output tokens)\n")
    sel = [ANCH[0], ANCH[1], ANCH[4], ANCH[7]]
    rows = []
    for L in (3, 4, 5, 6):
        for w in (0.04, 0.08, 0.12):
            q = dict(p, life=L, wacc=w)
            rows.append([L, f"{w:.0%}"] + [fmt(own(a, .6, q)) for a in sel] + [f"{server_hour('B200', q)['capital'] / server_hour('B200', q)['total']:.0%}"])
    table(["Life (y)", "WACC"] + [a[0] for a in sel] + ["B200 capital share of total"], rows)
    print("Life against utilisation, Llama 2 70B B200 (v5.1), own, EUR per million output tokens:\n")
    rows = []
    for L in (3, 4, 5, 6):
        rows.append([L] + [fmt(own(ANCH[1], u, dict(p, life=L))) for u in (.1, .3, .6, .9)])
    table(["Life (y)", "u 10%", "u 30%", "u 60%", "u 90%"], rows)

    print("## 7. Electricity: Sweden against Germany, band IF, 2025-S2 (21H-26); u = 60%; own, EUR per million output tokens\n")
    PR = {"SE excl. taxes 0.0728": 0.0728, "SE incl. taxes 0.0917": 0.0917, "DE excl. taxes 0.1283": 0.1283, "DE incl. taxes 0.1869": 0.1869}
    rows = []
    for k, v in PR.items():
        for pue in (1.14, 1.3, 1.54):
            q = dict(p, kwh=v, pue=pue)
            s = server_hour("B200", q)
            rows.append([k, pue, fmt(s["energy"]), f"{s['energy'] / s['total']:.1%}", fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[4], .6, q)),
                         fmt(own(ANCH[0], .6, q))])
    table(["Price EUR/kWh", "PUE", "B200 energy EUR/h", "Energy share of own cost", "Llama 2 70B B200", "405B B200", "Llama 2 70B H200"], rows)
    print("Energy per million output tokens at the wall (kWh, before PUE), u = 100%, measured power over tokens per hour (21K-14, 21K-15 arithmetic):\n")
    rows = []
    for lab, kw, tps in (("Llama 2 70B B200 (21K-14)", 10.437, 99203.92), ("Llama 3.1 405B B200 (21K-15)", 9.560, 1249.04)):
        jt = kw * 1000 / tps
        kwh = jt * 1e6 / 3.6e6
        rows.append([lab, f"{jt:.3f}", f"{kwh:.4g} kWh ({kwh * 1000:.4g} Wh)"])
    table(["Run", "J per output token", "Per million output tokens (server, at wall)"], rows)

    print("## 8. Facility cost basis (own, u = 60%, EUR per million output tokens)\n")
    rows = []
    for lab, q in (("Epoch-derived (base)", p), ("Epoch-derived x 0.5", dict(p, fac_mult=0.5)),
                   ("Colocation: CBRE 145 EUR per kW as monthly (A)", dict(p, fac_override_eur=COLO_EUR_KW_YEAR))):
        rows.append([lab, fmt(fac_eur_kw_year(q)), fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[0], .6, q)),
                     f"{server_hour('B200', q)['facility'] / server_hour('B200', q)['total']:.1%}"])
    table(["Facility basis", "EUR per kW-year", "Llama 2 70B B200", "Llama 2 70B H200", "B200 facility share"], rows)

    print("## 9. Tornado: swing in EUR per million output tokens (own, u = 60% unless the row varies u)\n")
    VAR = [  # name, (low label, low dict), (high label, high dict)
        ("Utilisation u (1% / 90%, ASSUMED span: no observation of billable u exists in the ledger)", ("90%", dict(u=.9)), ("1%", dict(u=.01))),
        ("Life (years)", ("6", dict(life=6)), ("3", dict(life=3))),
        ("Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02)", ("4%", dict(wacc=.04)), ("15%", dict(wacc=.15))),
        ("Server capex (A: -25% / +25%)", ("-25%", dict(capex_mult=.75)), ("+25%", dict(capex_mult=1.25))),
        ("Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22)", ("1.0x", dict(tps_mult=1.0)), ("0.15x", dict(tps_mult=.15))),
        ("Facility cost (x0.5 / colocation CBRE A)", ("x0.5", dict(fac_mult=.5)), ("colo", dict(fac_override_eur=COLO_EUR_KW_YEAR))),
        ("Ops uplift (0% / 20%)", ("0%", dict(ops=0)), ("20%", dict(ops=.2))),
        ("Electricity price (SE excl. / DE incl.)", ("SE excl.", dict(kwh=.0728)), ("DE incl.", dict(kwh=.1869))),
        ("PUE (1.14 / 1.54)", ("1.14", dict(pue=1.14)), ("1.54", dict(pue=1.54))),
        ("FX USD per EUR (1.05 / 1.25)", ("1.25", dict(fx=1.25)), ("1.05", dict(fx=1.05))),
    ]
    for a in (ANCH[1], ANCH[0]):
        base = own(a, .6, p)
        rows = []
        for name, (ll, ld), (hl, hd) in VAR:
            def ev(d):
                d = dict(d)
                u = d.pop("u", .6)
                return own(a, u, dict(p, **d))
            lo, hi = ev(ld), ev(hd)
            rows.append((hi - lo, [name, f"{ll}: {fmt(lo)}", f"{hl}: {fmt(hi)}", fmt(hi - lo), f"{(hi - lo) / base:.0%}"]))
        rows.sort(key=lambda r: -r[0])
        print(f"{a[0]}, base {fmt(base)} EUR per million tokens (u = 60%)\n")
        table(["Rank", "Input", "Low case", "High case", "Swing EUR/Mtok", "Swing / base"], [[i + 1] + r[1] for i, r in enumerate(rows)])
        print("Without the two ranges that are proportional to 1/u by construction, the order is: " + ", ".join(r[1][0] for r in rows if not r[1][0].startswith(("Utilisation", "Tokens/s"))) + ".\n")
    print("Elasticity of own cost per token with respect to each input (percentage change of cost for +1% of the input, central difference), Llama 2 70B B200, u = 60%:\n")
    a = ANCH[1]
    rows = []
    for key in ("capex_mult", "tps_mult", "wacc", "kwh", "pue", "fac_mult", "ops", "fx"):
        up, dn = own(a, .6, dict(p, **{key: p[key] * 1.01})), own(a, .6, dict(p, **{key: p[key] * 0.99}))
        rows.append(((up - dn) / own(a, .6, p) / 0.02, key))
    uu = (own(a, .606, p) - own(a, .594, p)) / own(a, .6, p) / 0.02
    lf = (own(a, .6, dict(p, life=5.05)) - own(a, .6, dict(p, life=4.95))) / own(a, .6, p) / (0.1 / 5)
    rows += [(uu, "u"), (lf, "life")]
    rows.sort(key=lambda r: -abs(r[0]))
    table(["Input", "Elasticity"], [[k, f"{e:+.2f}"] for e, k in rows])

    print("## 10. Price is not cost: gpt-oss-120b (MoE) on B200, own cost against hosted list price (USD per million OUTPUT tokens)\n")
    a = ANCH[7]
    rows = []
    for u in (.3, .6, .9):
        rows.append([f"{u:.0%}", fmt(own(a, u, p) * fx), fmt(rent_committed(a, u, p) * fx), fmt(rent_ondemand(a, p) * fx)])
    table(["u", "Own USD/Mtok", "Committed rent USD/Mtok", "On-demand rent USD/Mtok"], rows)
    print("Hosted list output prices (21K-25): " + "; ".join(f"{k} USD {v:.2f}" for k, v in HOSTED_USD_PER_M_OUT.items()) + ". "
          "Input tokens are priced separately (USD 0.037 to 0.15 per million); the modelled cost is per output token and includes the prefill work of the benchmark mix.\n")
    print("Utilisation at which own cost per output token equals each hosted output price (B200, gpt-oss-120b):\n")
    rows = []
    for k, v in HOSTED_USD_PER_M_OUT.items():
        ustar = server_hour("B200", p)["total"] / (mtok_hour(a[2], p) * v / fx)
        rows.append([k, f"{v:.2f}", f"{ustar:.1%}"])
    table(["Hosted price list", "USD per M output", "u at which own = price"], rows)
    print("Reasoning tokens are billed as output tokens (21K-26, 21K-27). If a request emits r reasoning tokens per visible answer token, the cost of one visible token is (1 + r) times the cost per output token (ILLUSTRATIVE r):\n")
    a = ANCH[6]
    rows = [[r, f"{1 + r}x", fmt(own(a, .6, p) * (1 + r)), fmt(own(a, .6, p) * (1 + r) * fx)] for r in (0, 2, 5, 10)]
    table(["r (A)", "Multiplier", "DeepSeek-R1 B200 v6.1 own u=60% EUR per M visible tokens", "USD"], rows)

    print("## 11. Software maturity and hardware anchors (own, u = 60%, EUR per million output tokens)\n")
    rows = []
    for a in ANCH:
        rows.append([a[0], a[4], f"{a[2]:,.1f}", f"{a[2] / HW[a[1]]['gpus']:,.1f}", fmt(own(a, .6, p)), fmt(own(a, 1.0, p))])
    table(["Anchor", "Prec.", "Tokens/s per system", "Tokens/s per GPU (derived)", "Own u=60%", "Own u=100%"], rows)
    print("DeepSeek-R1 B200, v5.1 to v6.1: throughput x%.2f, cost per token x%.2f (same hardware, 21K-09).\n"
          % (56121.3 / 18592.2, own(ANCH[6], .6, p) / own(ANCH[5], .6, p)))
    print("Cross-check against an external modelled point (not an input): InferenceX v2 gives about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s/user (21K-22, E1/E5). "
          "Model, own, DeepSeek-R1 B200 v6.1 at u = 100%%: EUR %s = USD %s per million output tokens; MLPerf Server TPOT limit is 80 ms (12.5 tokens/s/user), so the interactivity differs and the figures are not like for like.\n"
          % (fmt(own(ANCH[6], 1.0, p)), fmt(own(ANCH[6], 1.0, p) * fx)))
    print("Cross-check of own cost per GPU-hour against SemiAnalysis USD 1.42 per GPU-hour excluding rental margin (21H-19; GPU, life and inputs not stated, so not an input): "
          "model B200 EUR %s = USD %s, H200 EUR %s = USD %s per GPU-hour.\n"
          % (fmt(server_hour("B200", p)["total"] / 8), fmt(server_hour("B200", p)["total"] / 8 * fx),
             fmt(server_hour("H200", p)["total"] / 8), fmt(server_hour("H200", p)["total"] / 8 * fx)))


def gpuh(hw, p):
    return server_hour(hw, p)["total"] / HW[hw]["gpus"]


def main2():
    """Sections 12 to 19, added after round 1 of the review."""
    p = BASE
    fx = p["fx"]
    print("## 12. Break-even with and without a headroom factor b\n")
    print("Definitions. Occupancy a = share of paid hours in which the system serves load. Headroom b = load level in those hours as a share of the benchmark "
          "saturation throughput (b below 1 keeps latency within the TTFT/TPOT limits). u = a x b for the owner, who pays for every hour. "
          "A pay-per-use renter pays R per hour for the hours with load only, and needs the same headroom b. Own cost per token F / (a b M); rent per token R / (b M). "
          "Own is cheaper when a > F / R: the break-even OCCUPANCY a* = F / R does not depend on b. In saturation terms u* = b F / R, which falls as b falls. "
          "The 25% of round 1 is a*, and it equals u* only at b = 1 (the upper bound of u*). "
          "If the renter instead holds instances in hours it does not use (occupancy a_r), rent per token is R / (a_r b M) and the owner's break-even occupancy falls to a_r F / R. "
          "With a_r = 1 (instances held and always used) the comparison is own per hour against rent per hour, no break-even exists, and the ratio F / R applies at every u.\n")
    rows = []
    for hw in HW:
        F, R = server_hour(hw, p)["total"], rent_hour(hw, 0, p)
        rows.append([hw, f"{F / R:.1%}"] + [f"{b * F / R:.1%}" for b in (1.0, 0.8, 0.7)] + [f"{a_r * F / R:.1%}" for a_r in (0.8, 0.6)])
    table(["System (vs on-demand list, table 3)", "a* = F/R (any common b)", "u* at b = 1.0", "u* at b = 0.8", "u* at b = 0.7",
           "a* if renter holds at a_r = 0.8", "a* if renter holds at a_r = 0.6"], rows)
    print("u* is a ratio of a modelled hourly cost to a list price per hour. It does not depend on the throughput anchor, the model served, the precision or the token, "
          "which is why it is the same for all anchors of one hardware class. The anchor enters only the cost per token.\n")

    print("## 13. Is the H200 and B200 agreement an artefact of the 1.6x B200 capex assumption?\n")
    print("Nebius on-demand B200 / H200 = %.3f; assumed B200 / H200 capex = 1.6. Variants of B200 capex (multiple of the USD 250,000 H100 server, A):\n" % (8.50 / 5.40))
    rows = []
    c0 = HW["B200"]["capex"]
    for m in (1.3, 1.6, 2.0):
        HW["B200"]["capex"] = 250e3 * m
        F, R = server_hour("B200", p)["total"], rent_hour("B200", 0, p)
        rows.append([f"{m:.1f}x = USD {250e3 * m:,.0f}", fmt(F / 8), f"{F / R:.1%}", f"{F / rent_hour('B200', 1, p):.2f}", f"{rent_hour('B200', 1, p) / F:.2f}",
                     fmt(own(ANCH[1], .6, p)), fmt(own(ANCH[1], .3, p))])
    HW["B200"]["capex"] = c0
    table(["B200 server capex", "Own EUR per GPU-h", "u* vs Nebius on-demand 8.50", "Own / committed (Silicon 7.64)", "Committed / own", "Llama 2 70B own u=60%", "own u=30%"], rows)
    print("H200 capex variants (multiple of the H100 server, A; the H200 may cost more than the H100):\n")
    rows = []
    c0 = HW["H200"]["capex"]
    for m in (1.0, 1.2, 1.4):
        HW["H200"]["capex"] = c0 * m
        F, R = server_hour("H200", p)["total"], rent_hour("H200", 0, p)
        rows.append([f"{m:.1f}x = USD {c0 * m:,.0f}", fmt(F / 8), f"{F / R:.1%}", f"{rent_hour('H200', 1, p) / F:.2f}", fmt(own(ANCH[0], .6, p))])
    HW["H200"]["capex"] = c0
    table(["H200 server capex", "Own EUR per GPU-h", "u* vs Nebius on-demand 5.40", "Committed (3.76) / own", "Llama 2 70B own u=60%"], rows)
    print("The u* values 24.9% (H200) and 24.8% (B200) agree because the assumed capex ratio (1.6 x) is close to the rent ratio 8.50 / 5.40 = 1.57 and the H200 price is assumed equal to the H100 price; "
          "they are not two confirmations. The spread of u* over the lists of table 4 (10% to 30%) is the honest range.\n")

    print("## 14. Cost of capital and the committed-rent to own-cost ratio\n")
    print("Ledger: CoreWeave's recourse DDTL facilities carry effective rates of 9% to 15%, the non-recourse DDTL 4.0 about 7% (21I-02). A hyperscaler borrows for less; a leveraged neocloud for more.\n")
    rows = []
    for w in (0.08, 0.12, 0.15):
        q = dict(p, wacc=w)
        rows.append([f"{w:.0%}", fmt(gpuh("H200", q)), fmt(gpuh("B200", q)), f"{server_hour('H200', q)['total'] / rent_hour('H200', 0, q):.1%}",
                     f"{server_hour('B200', q)['total'] / rent_hour('B200', 0, q):.1%}", f"{rent_hour('H200', 1, q) / server_hour('H200', q)['total']:.2f}",
                     f"{rent_hour('B200', 1, q) / server_hour('B200', q)['total']:.2f}", fmt(own(ANCH[1], .6, q)), fmt(own(ANCH[0], .6, q))])
    table(["WACC", "H200 own EUR/GPU-h", "B200 own EUR/GPU-h", "H200 u*", "B200 u*", "H200 committed / own", "B200 committed / own",
           "Llama 2 70B B200 own u=60%", "H200 own u=60%"], rows)
    print("Committed rent is 2.8 (H200) to 3.6 (B200) times the modelled own cost. What would have to be true: the model omits or understates lead time, software licences, "
          "staff beyond a 10% uplift, network and storage beyond the server price, failures and spares, and financing at observed rates; or the rent contains a scarcity premium in 2026 "
          "(21F-30, 21G-27); or the owner's server price is above the estimate (single-factor reading below). A cumulative stress of the B200 own cost:\n")
    steps = [("Base", {}), ("+ cost of capital 15%", dict(wacc=.15)), ("+ life 3 years", dict(life=3)), ("+ capex x1.5", dict(capex_mult=1.5)),
             ("+ operations uplift 30%", dict(ops=.3)), ("+ German price incl. taxes and PUE 1.54", dict(kwh=.1869, pue=1.54)),
             ("+ colocation facility (CBRE as monthly, A)", dict(fac_override_eur=COLO_EUR_KW_YEAR))]
    q, rows = dict(p), []
    for lab, d in steps:
        q = dict(q, **d)
        F = server_hour("B200", q)["total"]
        rows.append([lab, fmt(F / 8), f"{rent_hour('B200', 1, q) / F:.2f}", f"{F / rent_hour('B200', 0, q):.1%}"])
    table(["Step (cumulative)", "B200 own EUR per GPU-h", "Committed (7.64) / own", "u* vs Nebius on-demand"], rows)

    def capmult(hw):
        s0 = server_hour(hw, p)
        cp = s0["capital"] * (1 + p["ops"])
        return (rent_hour(hw, 1, p) - (s0["total"] - cp)) / cp
    print("Single-factor reading: own capex would have to be %.2f times the base (B200) or %.2f times (H200) for own to equal committed rent.\n" % (capmult("B200"), capmult("H200")))

    print("## 15. Electricity share of own cost: Sweden excl. taxes against Germany incl. taxes\n")
    rows = []
    for lab, kwh_ in (("Sweden band IF excl. taxes, EUR 0.0728", .0728), ("Germany band IF incl. taxes, EUR 0.1869", .1869)):
        for pue in (1.14, 1.3, 1.54):
            q = dict(p, kwh=kwh_, pue=pue)
            rows.append([lab, pue] + [f"{server_hour(h, q)['energy'] / server_hour(h, q)['total']:.1%}" for h in ("H200", "B200", "GB200")])
    table(["Price", "PUE", "H200 energy share", "B200 energy share", "GB200 NVL72 energy share"], rows)

    print("## 16. Worked organisations, German power price for Hansa (illustrative, A)\n")
    a = ANCH[6]  # DeepSeek-R1 B200 v6.1 (CoreWeave)
    mt = mtok_hour(a[2], p)
    claims, tok_claim, n_srv = 4e6, 200e3, 2
    demand_mtok = claims * tok_claim / 1e6
    cap_mtok = n_srv * mt * 8760
    u_h = demand_mtok / cap_mtok
    print(f"Hansa: {n_srv} x 8x B200, DeepSeek-R1 anchor {a[2]:,.1f} tokens/s ({a[6]}), {mt:.1f} M tokens per hour per server; capacity {cap_mtok / 1e3:,.1f} bn tokens a year; "
          f"demand {demand_mtok / 1e3:,.0f} bn; u = {u_h:.1%}. On-demand rent (Nebius 8.50 USD per GPU-hour): EUR {rent_ondemand(a, p):.3f} per M tokens, "
          f"EUR {rent_ondemand(a, p) * tok_claim / 1e6:.4f} per claim; committed rent at the same u: EUR {rent_committed(a, u_h, p):.3f} per M tokens.\n")
    rows = []
    for lab, q in (("Sweden, excl. taxes 0.0728, Epoch-derived facility (round 1)", p),
                   ("Germany, excl. taxes 0.1283, Epoch-derived facility", dict(p, kwh=.1283)),
                   ("Germany, incl. taxes 0.1869, Epoch-derived facility", dict(p, kwh=.1869)),
                   ("Germany, excl. taxes 0.1283, colocation EUR 145 per kW-month (A)", dict(p, kwh=.1283, fac_override_eur=COLO_EUR_KW_YEAR)),
                   ("Germany, incl. taxes 0.1869, colocation EUR 145 per kW-month (A)", dict(p, kwh=.1869, fac_override_eur=COLO_EUR_KW_YEAR))):
        yr = n_srv * server_hour("B200", q)["total"] * 8760
        per_m = yr / demand_mtok
        per_claim = yr / claims
        rent_claim = rent_ondemand(a, q) * tok_claim / 1e6
        rows.append([lab, f"{yr:,.0f}", f"{per_m:.3f}", f"{per_claim:.4f}", f"{rent_claim:.4f}", f"{(per_claim - rent_claim) * claims:,.0f}",
                     f"{server_hour('B200', q)['total'] / rent_hour('B200', 0, q):.1%}"])
    table(["Case", "Own cost EUR per year", "EUR per M tokens", "EUR per claim", "On-demand rent EUR per claim", "Modelled gap vs pay-per-use rent EUR per year", "u* vs Nebius on-demand"], rows)
    print("The gap is a modelled cost difference against pay-per-use rent. On-demand rent does not buy residency, exit control or committed capacity, so the gap is not a price of control. "
          "A two-server estate would not buy power at the band IF price (8 to 17 MW); the German price is the closest published indication, not a tariff for this estate.\n")
    a = ANCH[7]
    mt = mtok_hour(a[2], p)
    cap_m = mt * 730
    print(f"Nordvik: one 8x B200 at the gpt-oss-120b anchor ({a[2]:,.1f} tokens/s, {a[6]}): {mt:.1f} M tokens per hour, {cap_m / 1e3:,.1f} bn a month; "
          f"demand 2 bn a month gives u = {2000 / cap_m:.2%}; own cost EUR {server_hour('B200', p)['total'] * 730:,.0f} a month = EUR {server_hour('B200', p)['total'] * 730 / 2000:.2f} per M tokens; "
          f"hosted list USD 0.60 = EUR {0.60 / fx:.3f} per M, about EUR {0.60 / fx * 2000:,.0f} a month before input tokens; own = hosted at u = "
          f"{server_hour('B200', p)['total'] / (mt * 0.60 / fx):.1%}.\n")

    print("## 17. Small buyer (a few servers in a colocation hall): break-even with colocation rent and German power incl. taxes\n")
    rows = []
    for lab, q in (("Base (Epoch-derived, SE excl.)", p), ("Colocation, SE excl.", dict(p, fac_override_eur=COLO_EUR_KW_YEAR)),
                   ("Colocation, DE incl., PUE 1.54", dict(p, fac_override_eur=COLO_EUR_KW_YEAR, kwh=.1869, pue=1.54))):
        for hw in ("H200", "B200"):
            rows.append([lab, hw, fmt(gpuh(hw, q)), f"{server_hour(hw, q)['total'] / rent_hour(hw, 0, q):.1%}", f"{rent_hour(hw, 1, q) / server_hour(hw, q)['total']:.2f}"])
    table(["Case", "System", "Own EUR per GPU-h", "u* vs Nebius on-demand", "Committed / own"], rows)
    print("The break-even is a per-server ratio: the facility basis moves it by a few points and no scale threshold appears in the model. "
          "What a small buyer lacks (volume prices on the server, load to reach u, lead time) enters through the capex multiple and u, not through u*.\n")

    print("## 18. Explicit external cross-checks\n")
    rows = []
    for lab, q in (("Base (8%, 5 y)", p), ("12%, 5 y", dict(p, wacc=.12)), ("8%, 6 y", dict(p, life=6)), ("12%, 3 y", dict(p, wacc=.12, life=3))):
        rows.append([lab, f"{gpuh('H200', q) * fx:.2f}", f"{gpuh('B200', q) * fx:.2f}"])
    table(["Case", "H200 own USD per GPU-h", "B200 own USD per GPU-h"], rows)
    print("SemiAnalysis: USD 1.42 per GPU-hour excluding any rental margin (21H-19); the GPU, life, cost of capital and power price are not stated, so it is a cross-check of the order of magnitude, not an input. "
          "The model's own cost brackets it (H200 USD 1.34, B200 USD 2.11 at the base), but market committed rent (USD 3.76 and 7.64) is 2.6 to 5.4 times that figure.\n")
    a = ANCH[6]
    c100 = own(a, 1.0, p) * fx
    print(f"InferenceX v2 (21K-22): about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s per user, modelled by SemiAnalysis on an owned-hyperscaler basis. "
          f"Model at u = 100% on the MLPerf Server anchor (12.5 tokens/s per user at the 80 ms limit): USD {c100:.4f}. Ratio {0.56 / c100:.1f}. "
          f"A realised-throughput factor of {c100 / 0.56:.2f} on the anchor reproduces the InferenceX point: interactive products at 50 tokens/s per user run far below the MLPerf Server figure, "
          f"so the anchor is a floor on cost, and the throughput sensitivity should span 0.15 to 1.0.\n")

    print("## 19. Exact ratios quoted in the chapter\n")
    rows = [["Committed rent / own cost per GPU-hour, B200 (Silicon 7.64)", f"{rent_hour('B200', 1, p) / server_hour('B200', p)['total']:.3f}"],
            ["Committed rent / own cost per GPU-hour, H200 (Silicon 3.76)", f"{rent_hour('H200', 1, p) / server_hour('H200', p)['total']:.3f}"],
            ["Own / committed, B200", f"{server_hour('B200', p)['total'] / rent_hour('B200', 1, p):.3f}"],
            ["Own / committed, H200", f"{server_hour('H200', p)['total'] / rent_hour('H200', 1, p):.3f}"],
            ["Committed renter / owner cost per token, Llama 2 70B B200 (any u)", f"{rent_committed(ANCH[1], .3, p) / own(ANCH[1], .3, p):.3f}"],
            ["Committed renter / owner cost per token, Llama 2 70B H200 (any u)", f"{rent_committed(ANCH[0], .3, p) / own(ANCH[0], .3, p):.3f}"],
            ["Azure ND H100 v5 Sweden Central 15.977 / Nebius H100 4.50 (21G-11, 21G-22)", f"{127.816 / 8 / 4.50:.3f}"],
            ["Azure list 15.977 / Silicon Data index 3.19", f"{127.816 / 8 / 3.19:.3f}"],
            ["Nebius B200 / H200 on-demand", f"{8.50 / 5.40:.3f}"],
            ["Capex multiple for own = committed rent, H200 / B200", f"{capmult('H200'):.2f} / {capmult('B200'):.2f}"]]
    table(["Ratio", "Value"], rows)


def main3():
    """Sections 20 to 22, added after round 2 of the review."""
    p = BASE
    a = ANCH[6]  # DeepSeek-R1 B200 v6.1 (CoreWeave)
    mt = mtok_hour(a[2], p)
    claims, tok_claim, n_srv = 4e6, 200e3, 2
    demand = claims * tok_claim / 1e6                       # million tokens a year
    u_h = demand / (n_srv * mt * 8760)
    print("## 20. Hansa on the colocation basis: sign and size of the annual gap on each basis\n")
    print(f"Estate: {n_srv} x 8x B200, u = {u_h:.1%} (800 bn tokens a year against {n_srv * mt * 8760 / 1e3:,.0f} bn capacity), colocation rent EUR 145 per kW-month on provisioned kW "
          "(A: monthly; power added separately; CBRE does not say whether power is inside it, 21H-29). Own cost does not depend on b. A pay-per-use renter serving the same tokens "
          "pays R x demand / (b M): hours with load only, with headroom b. Gap = own minus rent: positive means rent is cheaper, negative means the owner wins.\n")
    rows = []
    for plab, kwh_ in (("DE excl. taxes 0.1283", .1283), ("DE incl. taxes 0.1869", .1869)):
        for flab, fo in (("colocation", COLO_EUR_KW_YEAR), ("owned-facility (Epoch-derived)", None)):
            q = dict(p, kwh=kwh_, fac_override_eur=fo)
            own_y = n_srv * server_hour("B200", q)["total"] * 8760
            for b in (1.0, 0.8, 0.75):
                rent_y = rent_hour("B200", 0, q) * demand / (b * mt)
                rows.append([plab, flab, f"{b:.2f}", f"{own_y:,.0f}", f"{rent_y:,.0f}", f"{own_y - rent_y:+,.0f}", "rent cheaper" if own_y > rent_y else "owner cheaper"])
    table(["Power price", "Facility basis", "Headroom b of the renter", "Own EUR per year", "Pay-per-use rent EUR per year", "Gap own minus rent", "Result"], rows)
    q = dict(p, kwh=.1869, fac_override_eur=COLO_EUR_KW_YEAR)
    own_y = n_srv * server_hour("B200", q)["total"] * 8760
    com_same = n_srv * rent_hour("B200", 1, q) * 8760
    com_one = rent_hour("B200", 1, q) * 8760
    print(f"Committed rent (Silicon Data B200 index USD 7.64, E5), paid for every hour: the same {n_srv} servers EUR {com_same:,.0f} a year; "
          f"one server (enough capacity at b = 0.75: {mt * 0.75 * 8760:,.0f} M tokens against demand {demand:,.0f}) EUR {com_one:,.0f}. "
          f"Own, colocation, DE incl. taxes: EUR {own_y:,.0f}; gap own minus committed rent EUR {own_y - com_same:+,.0f} (same servers) and {own_y - com_one:+,.0f} (one server).\n")
    print("Which is right: both, on different inputs. The round 1 and 2 chapter figure (rent cheaper by EUR 37,000 to 53,000 with the Epoch facility, 45,805 to 61,128 with colocation) "
          "gives the renter b = 1, no headroom. The critic's figure (owner cheaper by about EUR 25,000 to 41,000) gives the renter b = 0.75 on the Epoch facility. "
          "With b = 1 the break-even is occupancy a* = 26% to 29% and Hansa's u of 22.6% is below it, so rent wins; with b = 0.75 the break-even in u-terms is 20% to 21% "
          "and Hansa is above it, so the owner wins. At b = 0.8 the colocation result lies between EUR 12,700 in the owner's favour (DE excl. taxes) and EUR 2,600 in the renter's favour (DE incl. taxes). The sign therefore depends on b, which the ledger does not measure.\n")

    print("## 21. Which price series each rent ratio uses (rent per GPU-hour / modelled own cost per GPU-hour)\n")
    S = [  # label, hw, USD per GPU-h (or EUR), cur, kind, grade, ledger
        ("Nebius on-demand list", "H200", 5.40, "USD", "list price, pay per use", "E3", "21G-22"),
        ("OVHcloud h200-1920 catalogue", "H200", 5.25, "EUR", "list price, pay per use", "E3", "21G-23"),
        ("AWS p5en on-demand us-east-1", "H200", 7.912, "USD", "list price, pay per use", "E3", "21G-03"),
        ("AWS Capacity Block p5e", "H200", 6.866, "USD", "list price for a fixed reserved period", "E3", "21G-08"),
        ("Azure H200 Sweden Central 3-year reservation", "H200", 54.90 / 8, "USD", "price-list contract offer (term total / hours, derived)", "E3", "21G-13"),
        ("Google a3-ultragpu 3-year commitment", "H200", 37.208420822 / 8, "USD", "price-list contract offer", "E3", "21G-16"),
        ("Silicon Data H200 index", "H200", 3.76, "USD", "index, standardised for term (vendor index, not a contract)", "E5", "21G-25"),
        ("Nebius on-demand list", "B200", 8.50, "USD", "list price, pay per use", "E3", "21G-22"),
        ("Lambda 8-GPU on-demand", "B200", 7.69, "USD", "list price, pay per use", "E3", "21G-20"),
        ("AWS p6-b200 on-demand us-east-1", "B200", 14.2416, "USD", "list price, pay per use", "E3", "21G-04"),
        ("AWS Capacity Block p6-b200", "B200", 14.208, "USD", "list price for a fixed reserved period", "E3", "21G-08"),
        ("Google a4-highgpu 3-year commitment", "B200", 7.09, "USD", "price-list contract offer (column assignment inferred)", "E3", "21G-16"),
        ("Silicon Data B200 index", "B200", 7.64, "USD", "index, standardised for term (vendor index, not a contract)", "E5", "21G-25"),
    ]
    rows = []
    for lab, hw, pr, cur, kind, gr, led in S:
        r_eur = pr if cur == "EUR" else pr / p["fx"]
        rows.append([lab, hw, f"{pr:.2f} {cur}", kind, gr, led, f"{r_eur / gpuh(hw, p):.2f}"])
    table(["Series", "Class", "Price per GPU-h", "What the series is", "Grade", "Ledger", "Rent / own"], rows)
    print("The headline 2.8 (H200) and 3.6 (B200) use the Silicon Data index (E5). Price-list contract offers (E3) give 3.46 (Google three-year, H200), 3.36 (Google three-year, B200) and 5.11 (Azure three-year, H200); "
          "pay-per-use lists give 4.0 to 5.9 (H200) and 3.7 to 6.8 (B200); on-demand ratios are not committed ratios.\n")
    print("Exact values: Germany excl. taxes raises the Llama 2 70B B200 cost per token at u = 60%% by %.2f%% (0.07240 / 0.06853) and Germany incl. taxes by %.2f%% (0.07649 / 0.06853); "
          "B200 own cost EUR %.4f per hour x 730 = EUR %.1f a month (EUR %.3f per million tokens at 2 bn a month). "
          "Alphabet 2023 (21F-05): 3.9 / (11.946 + 3.9) = %.2f%%; with the rounded 11.9 it would read 24.7%%.\n"
          % ((own(ANCH[1], .6, dict(p, kwh=.1283)) / own(ANCH[1], .6, p) - 1) * 100, (own(ANCH[1], .6, dict(p, kwh=.1869)) / own(ANCH[1], .6, p) - 1) * 100,
             server_hour("B200", p)["total"], server_hour("B200", p)["total"] * 730, server_hour("B200", p)["total"] * 730 / 2000, 3.9 / (11.946 + 3.9) * 100))


if __name__ == "__main__":
    main()
    main2()
    main3()
```

## A.5 Outputs and sensitivity tables

The outputs below are the unabridged output of `python3 -I research/model_21/full_model.py`. Sections 12 to 19 were added after round 1 and sections 20 and 21 after round 2 (Hansa on the colocation basis with headroom b of 1.0, 0.8 and 0.75; the price series behind each rent ratio, with grades).

### 1. Base inputs and derived hourly costs (EUR per system-hour)

Facility cost: 1475 EUR per kW-year (Epoch-derived, WACC 8%, 14 y); colocation case: 1740 EUR per kW-year (CBRE as monthly, A)

| System | GPUs | Capex USD (A/21H-18) | kW load | Capital | Facility | Energy | Ops uplift | Total EUR/h | EUR per GPU-h | Capital share | Facility share | Energy share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H200 | 8 | 250,000 | 7.0 | 6.22 | 1.61 | 0.662 | 0.849 | 9.34 | 1.17 | 67% | 17% | 7.1% |
| B200 | 8 | 400,000 | 10.437 | 9.94 | 2.41 | 0.988 | 1.33 | 14.7 | 1.83 | 68% | 16% | 6.7% |
| GB200 | 72 | 3,900,000 | 120.0 | 97.0 | 20.2 | 11.4 | 12.9 | 141.4 | 1.96 | 69% | 14% | 8.0% |

Check of the capital recovery factors against Epoch (21H-12):

| Case | CRF at WACC 8% | Epoch CRF | WACC implied by Epoch CRF |
|---|---|---|---|
| 5y server 0.24 | 0.2505 | 0.24 | 0.064 |
| 14y facility 0.13 | 0.1213 | 0.13 | 0.092 |

### 2. Own and rent per anchor at u = 30, 60, 90% (EUR per million output tokens)

| Anchor | Prec. | TTFT/TPOT | Min tokens/s per user at the limit | Submitter | Ledger | Tokens/s | M tok/h | Own 30% | Own 60% | Own 90% | Committed 30% | Committed 60% | Committed 90% | On-demand (any u) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) | fp8 | 2000/200 ms | 5.0 | Nebius | 21K-03 | 34,029.4 | 122.5 | 0.254 | 0.127 | 0.0847 | 0.712 | 0.356 | 0.237 | 0.307 |
| Llama 2 70B  B200 (v5.1) | fp4 | 2000/200 ms | 5.0 | NVIDIA (power: Lenovo run, 21K-14) | 21K-04 | 99,123.0 | 356.8 | 0.137 | 0.0685 | 0.0457 | 0.496 | 0.248 | 0.165 | 0.166 |
| Llama 2 70B  B200 (v6.1) | fp4 | 2000/200 ms | 5.0 | CoreWeave | 21K-05 | 102,398.0 | 368.6 | 0.133 | 0.0663 | 0.0442 | 0.481 | 0.24 | 0.16 | 0.16 |
| Llama 3.1 405B H200 (v5.1) | fp8 | 6000/175 ms | 5.7 | Nebius | 21K-08 | 295.4 | 1.06 | 29.3 | 14.6 | 9.76 | 82.0 | 41.0 | 27.3 | 35.3 |
| Llama 3.1 405B B200 (v5.1) | fp4 | 6000/175 ms | 5.7 | NVIDIA | 21K-08 | 1,240.4 | 4.47 | 11.0 | 5.48 | 3.65 | 39.7 | 19.8 | 13.2 | 13.2 |
| DeepSeek-R1  B200 (v5.1) | fp4 | 2000/80 ms | 12.5 | NVIDIA | 21K-09 | 18,592.2 | 66.9 | 0.731 | 0.365 | 0.244 | 2.65 | 1.32 | 0.882 | 0.883 |
| DeepSeek-R1  B200 (v6.1) | fp4 | 2000/80 ms | 12.5 | CoreWeave (different submitter from v5.1) | 21K-09 | 56,121.3 | 202.0 | 0.242 | 0.121 | 0.0807 | 0.877 | 0.438 | 0.292 | 0.293 |
| gpt-oss-120b B200 (v6.1) | fp4 | 3000/80 ms | 12.5 | CoreWeave | 21K-10 | 90,204.7 | 324.7 | 0.151 | 0.0753 | 0.0502 | 0.546 | 0.273 | 0.182 | 0.182 |
| DeepSeek-R1  GB200 NVL72 (v6.1) | fp4 | 2000/80 ms | 12.5 | NVIDIA | 21K-09 | 395,940.0 | 1,425 | 0.331 | 0.165 | 0.11 | 1.74 | 0.871 | 0.581 | 0.605 |

### 3. Break-even utilisation u* (own equals pay-per-use rent; own is cheaper above u*)

| System | Own EUR per GPU-h | On-demand EUR per GPU-h | u* vs on-demand | Committed EUR per GPU-h | Own / committed (cost ratio, any u) |
|---|---|---|---|---|---|
| H200 | 1.17 | 4.7 | 24.9% | 3.27 | 0.36 |
| B200 | 1.83 | 7.39 | 24.8% | 6.64 | 0.28 |
| GB200 | 1.96 | 12.0 | 16.4% | 10.3 | 0.19 |

Against committed rent the ratio does not depend on u: both pay for every hour, so the ratio is own per GPU-hour / rent per GPU-hour.

Capex multiple of the base server price at which own cost equals rent (base capex is an estimate, 21H-18, hyperscaler volume pricing):

| System | Own = on-demand at u 30% | at u 60% | at u 90% | Own = committed rent (any u) |
|---|---|---|---|---|
| H200 | 1.28 | 2.93 | 4.58 | 3.46 |
| B200 | 1.28 | 2.90 | 4.52 | 4.52 |
| GB200 | 2.10 | 4.52 | 6.95 | 6.66 |

### 4. Break-even against ledger rental prices (own cost per GPU-hour / rent per GPU-hour)

| Rental offer | Own class | Price per GPU-h | EUR per GPU-h | Form | Ledger | Own EUR per GPU-h | Own / rent = u* (pay per use) or cost ratio (committed) |
|---|---|---|---|---|---|---|---|
| Nebius on-demand H200 | H200 | 5.40 USD | 4.70 | pay per use | 21G-22 | 1.17 | 0.25 |
| Silicon Data H200 index | H200 | 3.76 USD | 3.27 | market (contract-adjusted) | 21G-25 | 1.17 | 0.36 |
| OVHcloud h200-1920 (EUR 42.00 / 8) | H200 | 5.25 EUR | 5.25 | pay per use | 21G-23 | 1.17 | 0.22 |
| AWS p5en us-east-1 on-demand | H200 | 7.91 USD | 6.88 | pay per use | 21G-03 | 1.17 | 0.17 |
| AWS p5en EU (Stockholm) on-demand | H200 | 8.47 USD | 7.36 | pay per use | 21G-05 | 1.17 | 0.16 |
| AWS Capacity Block p5e (8 x H200) | H200 | 6.87 USD | 5.97 | fixed period, paid in full | 21G-08 | 1.17 | 0.20 |
| Azure ND H200 v5 Sweden Central on-demand | H200 | 13.78 USD | 11.99 | pay per use | 21G-13 | 1.17 | 0.10 |
| Azure ND H200 v5 Sweden Central 1-year reserved | H200 | 7.56 USD | 6.58 | committed | 21G-13 | 1.17 | 0.18 |
| Azure ND H200 v5 Sweden Central 3-year reserved | H200 | 6.86 USD | 5.97 | committed | 21G-13 | 1.17 | 0.20 |
| Google a3-ultragpu-8g 3-year CUD (region presumed) | H200 | 4.65 USD | 4.04 | committed | 21G-16 | 1.17 | 0.29 |
| Nebius on-demand B200 | B200 | 8.50 USD | 7.39 | pay per use | 21G-22 | 1.83 | 0.25 |
| Silicon Data B200 index | B200 | 7.64 USD | 6.64 | market (contract-adjusted) | 21G-25 | 1.83 | 0.28 |
| Lambda HGX B200 8-GPU on-demand | B200 | 7.69 USD | 6.69 | pay per use | 21G-20 | 1.83 | 0.27 |
| CoreWeave HGX B200 on-demand | B200 | 14.38 USD | 12.50 | pay per use | 21G-18 | 1.83 | 0.15 |
| AWS p6-b200 us-east-1 on-demand | B200 | 14.24 USD | 12.38 | pay per use | 21G-04 | 1.83 | 0.15 |
| AWS p6-b200 EU (Stockholm) on-demand | B200 | 17.91 USD | 15.57 | pay per use | 21G-05 | 1.83 | 0.12 |
| AWS Capacity Block p6-b200 (Stockholm) | B200 | 14.21 USD | 12.35 | fixed period, paid in full | 21G-08 | 1.83 | 0.15 |
| Google a4-highgpu-8g 3-year CUD (region presumed) | B200 | 7.09 USD | 6.17 | committed | 21G-16 | 1.83 | 0.30 |
| CoreWeave GB200 NVL72 on-demand (per GPU) | GB200 | 13.77 USD | 11.97 | pay per use | 21G-18 | 1.96 | 0.16 |
| Azure ND GB200 v6 3-year reserved (per GPU) | GB200 | 11.90 USD | 10.35 | committed | 21G-14 | 1.96 | 0.19 |

### 5. Sensitivity to utilisation, 10% to 90% (EUR per million output tokens, own / committed rent)

| Anchor | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% |
|---|---|---|---|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) own | 0.763 | 0.381 | 0.254 | 0.191 | 0.153 | 0.127 | 0.109 | 0.0953 | 0.0847 |
| Llama 2 70B  H200 (v5.1) committed | 2.14 | 1.07 | 0.712 | 0.534 | 0.427 | 0.356 | 0.305 | 0.267 | 0.237 |
| Llama 2 70B  B200 (v5.1) own | 0.411 | 0.206 | 0.137 | 0.103 | 0.0822 | 0.0685 | 0.0587 | 0.0514 | 0.0457 |
| Llama 2 70B  B200 (v5.1) committed | 1.49 | 0.745 | 0.496 | 0.372 | 0.298 | 0.248 | 0.213 | 0.186 | 0.165 |
| Llama 2 70B  B200 (v6.1) own | 0.398 | 0.199 | 0.133 | 0.0995 | 0.0796 | 0.0663 | 0.0569 | 0.0498 | 0.0442 |
| Llama 2 70B  B200 (v6.1) committed | 1.44 | 0.721 | 0.481 | 0.36 | 0.288 | 0.24 | 0.206 | 0.18 | 0.16 |
| Llama 3.1 405B H200 (v5.1) own | 87.9 | 43.9 | 29.3 | 22.0 | 17.6 | 14.6 | 12.6 | 11.0 | 9.76 |
| Llama 3.1 405B H200 (v5.1) committed | 246.0 | 123.0 | 82.0 | 61.5 | 49.2 | 41.0 | 35.1 | 30.7 | 27.3 |
| Llama 3.1 405B B200 (v5.1) own | 32.9 | 16.4 | 11.0 | 8.21 | 6.57 | 5.48 | 4.69 | 4.11 | 3.65 |
| Llama 3.1 405B B200 (v5.1) committed | 119.0 | 59.5 | 39.7 | 29.8 | 23.8 | 19.8 | 17.0 | 14.9 | 13.2 |
| DeepSeek-R1  B200 (v5.1) own | 2.19 | 1.1 | 0.731 | 0.548 | 0.438 | 0.365 | 0.313 | 0.274 | 0.244 |
| DeepSeek-R1  B200 (v5.1) committed | 7.94 | 3.97 | 2.65 | 1.99 | 1.59 | 1.32 | 1.13 | 0.993 | 0.882 |
| DeepSeek-R1  B200 (v6.1) own | 0.726 | 0.363 | 0.242 | 0.182 | 0.145 | 0.121 | 0.104 | 0.0908 | 0.0807 |
| DeepSeek-R1  B200 (v6.1) committed | 2.63 | 1.32 | 0.877 | 0.658 | 0.526 | 0.438 | 0.376 | 0.329 | 0.292 |
| gpt-oss-120b B200 (v6.1) own | 0.452 | 0.226 | 0.151 | 0.113 | 0.0904 | 0.0753 | 0.0646 | 0.0565 | 0.0502 |
| gpt-oss-120b B200 (v6.1) committed | 1.64 | 0.818 | 0.546 | 0.409 | 0.327 | 0.273 | 0.234 | 0.205 | 0.182 |
| DeepSeek-R1  GB200 NVL72 (v6.1) own | 0.992 | 0.496 | 0.331 | 0.248 | 0.198 | 0.165 | 0.142 | 0.124 | 0.11 |
| DeepSeek-R1  GB200 NVL72 (v6.1) committed | 5.23 | 2.61 | 1.74 | 1.31 | 1.05 | 0.871 | 0.747 | 0.653 | 0.581 |

### 6. Sensitivity to life (3 to 6 years) and cost of capital, own, u = 60% (EUR per million output tokens)

| Life (y) | WACC | Llama 2 70B  H200 (v5.1) | Llama 2 70B  B200 (v5.1) | Llama 3.1 405B B200 (v5.1) | gpt-oss-120b B200 (v6.1) | B200 capital share of total |
|---|---|---|---|---|---|---|
| 3 | 4% | 0.164 | 0.0887 | 7.09 | 0.0975 | 75% |
| 3 | 8% | 0.178 | 0.0966 | 7.72 | 0.106 | 74% |
| 3 | 12% | 0.194 | 0.105 | 8.38 | 0.115 | 74% |
| 4 | 4% | 0.132 | 0.0714 | 5.71 | 0.0785 | 72% |
| 4 | 8% | 0.146 | 0.079 | 6.32 | 0.0868 | 71% |
| 4 | 12% | 0.161 | 0.0871 | 6.96 | 0.0957 | 70% |
| 5 | 4% | 0.113 | 0.061 | 4.88 | 0.0671 | 68% |
| 5 | 8% | 0.127 | 0.0685 | 5.48 | 0.0753 | 68% |
| 5 | 12% | 0.142 | 0.0765 | 6.11 | 0.0841 | 67% |
| 6 | 4% | 0.101 | 0.0541 | 4.33 | 0.0595 | 65% |
| 6 | 8% | 0.114 | 0.0616 | 4.92 | 0.0677 | 65% |
| 6 | 12% | 0.129 | 0.0695 | 5.56 | 0.0764 | 65% |

Life against utilisation, Llama 2 70B B200 (v5.1), own, EUR per million output tokens:

| Life (y) | u 10% | u 30% | u 60% | u 90% |
|---|---|---|---|---|
| 3 | 0.58 | 0.193 | 0.0966 | 0.0644 |
| 4 | 0.474 | 0.158 | 0.079 | 0.0527 |
| 5 | 0.411 | 0.137 | 0.0685 | 0.0457 |
| 6 | 0.369 | 0.123 | 0.0616 | 0.041 |

### 7. Electricity: Sweden against Germany, band IF, 2025-S2 (21H-26); u = 60%; own, EUR per million output tokens

| Price EUR/kWh | PUE | B200 energy EUR/h | Energy share of own cost | Llama 2 70B B200 | 405B B200 | Llama 2 70B H200 |
|---|---|---|---|---|---|---|
| SE excl. taxes 0.0728 | 1.14 | 0.866 | 6.0% | 0.0679 | 5.43 | 0.126 |
| SE excl. taxes 0.0728 | 1.3 | 0.988 | 6.7% | 0.0685 | 5.48 | 0.127 |
| SE excl. taxes 0.0728 | 1.54 | 1.17 | 7.9% | 0.0695 | 5.55 | 0.129 |
| SE incl. taxes 0.0917 | 1.14 | 1.09 | 7.4% | 0.0691 | 5.52 | 0.128 |
| SE incl. taxes 0.0917 | 1.3 | 1.24 | 8.3% | 0.0699 | 5.58 | 0.13 |
| SE incl. taxes 0.0917 | 1.54 | 1.47 | 9.7% | 0.071 | 5.68 | 0.132 |
| DE excl. taxes 0.1283 | 1.14 | 1.53 | 10.0% | 0.0713 | 5.7 | 0.132 |
| DE excl. taxes 0.1283 | 1.3 | 1.74 | 11.2% | 0.0724 | 5.79 | 0.135 |
| DE excl. taxes 0.1283 | 1.54 | 2.06 | 13.0% | 0.0741 | 5.92 | 0.138 |
| DE incl. taxes 0.1869 | 1.14 | 2.22 | 13.9% | 0.0749 | 5.98 | 0.139 |
| DE incl. taxes 0.1869 | 1.3 | 2.54 | 15.5% | 0.0765 | 6.11 | 0.143 |
| DE incl. taxes 0.1869 | 1.54 | 3 | 17.8% | 0.0789 | 6.3 | 0.147 |

Energy per million output tokens at the wall (kWh, before PUE), u = 100%, measured power over tokens per hour (21K-14, 21K-15 arithmetic):

| Run | J per output token | Per million output tokens (server, at wall) |
|---|---|---|
| Llama 2 70B B200 (21K-14) | 0.105 | 0.02922 kWh (29.22 Wh) |
| Llama 3.1 405B B200 (21K-15) | 7.654 | 2.126 kWh (2126 Wh) |

### 8. Facility cost basis (own, u = 60%, EUR per million output tokens)

| Facility basis | EUR per kW-year | Llama 2 70B B200 | Llama 2 70B H200 | B200 facility share |
|---|---|---|---|---|
| Epoch-derived (base) | 1,475 | 0.0685 | 0.127 | 16.4% |
| Epoch-derived x 0.5 | 737.3 | 0.0624 | 0.115 | 9.0% |
| Colocation: CBRE 145 EUR per kW as monthly (A) | 1,740 | 0.0708 | 0.131 | 18.7% |

### 9. Tornado: swing in EUR per million output tokens (own, u = 60% unless the row varies u)

Llama 2 70B  B200 (v5.1), base 0.0685 EUR per million tokens (u = 60%)

| Rank | Input | Low case | High case | Swing EUR/Mtok | Swing / base |
|---|---|---|---|---|---|
| 1 | Utilisation u (1% / 90%, ASSUMED span: no observation of billable u exists in the ledger) | 90%: 0.0457 | 1%: 4.11 | 4.07 | 5933% |
| 2 | Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22) | 1.0x: 0.0685 | 0.15x: 0.457 | 0.388 | 567% |
| 3 | Life (years) | 6: 0.0616 | 3: 0.0966 | 0.035 | 51% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.0558 | +25%: 0.0813 | 0.0255 | 37% |
| 5 | Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02) | 4%: 0.061 | 15%: 0.0827 | 0.0217 | 32% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.0623 | 20%: 0.0748 | 0.0125 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.0635 | 1.05: 0.0746 | 0.0111 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.0624 | colo: 0.0708 | 0.00841 | 12% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.0685 | DE incl.: 0.0765 | 0.00795 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.0679 | 1.54: 0.0695 | 0.00156 | 2% |

Without the two ranges that are proportional to 1/u by construction, the order is: Life (years), Server capex (A: -25% / +25%), Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02), Ops uplift (0% / 20%), FX USD per EUR (1.05 / 1.25), Facility cost (x0.5 / colocation CBRE A), Electricity price (SE excl. / DE incl.), PUE (1.14 / 1.54).

Llama 2 70B  H200 (v5.1), base 0.127 EUR per million tokens (u = 60%)

| Rank | Input | Low case | High case | Swing EUR/Mtok | Swing / base |
|---|---|---|---|---|---|
| 1 | Utilisation u (1% / 90%, ASSUMED span: no observation of billable u exists in the ledger) | 90%: 0.0847 | 1%: 7.63 | 7.54 | 5933% |
| 2 | Tokens/s realised vs anchor (A: 1.0x / 0.15x, 0.15 reproduces 21K-22) | 1.0x: 0.127 | 0.15x: 0.847 | 0.72 | 567% |
| 3 | Life (years) | 6: 0.114 | 3: 0.178 | 0.0638 | 50% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.104 | +25%: 0.15 | 0.0465 | 37% |
| 5 | Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02) | 4%: 0.113 | 15%: 0.154 | 0.0404 | 32% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.116 | 20%: 0.139 | 0.0231 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.118 | 1.05: 0.138 | 0.0205 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.115 | colo: 0.131 | 0.0164 | 13% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.127 | DE incl.: 0.143 | 0.0155 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.126 | 1.54: 0.129 | 0.00305 | 2% |

Without the two ranges that are proportional to 1/u by construction, the order is: Life (years), Server capex (A: -25% / +25%), Cost of capital (4% / 15%, ledger borrowing 9 to 15%, 21I-02), Ops uplift (0% / 20%), FX USD per EUR (1.05 / 1.25), Facility cost (x0.5 / colocation CBRE A), Electricity price (SE excl. / DE incl.), PUE (1.14 / 1.54).

Elasticity of own cost per token with respect to each input (percentage change of cost for +1% of the input, central difference), Llama 2 70B B200, u = 60%:

| Input | Elasticity |
|---|---|
| u | -1.00 |
| tps_mult | -1.00 |
| fx | -0.93 |
| capex_mult | +0.75 |
| life | -0.61 |
| wacc | +0.23 |
| fac_mult | +0.18 |
| ops | +0.09 |
| kwh | +0.07 |
| pue | +0.07 |

### 10. Price is not cost: gpt-oss-120b (MoE) on B200, own cost against hosted list price (USD per million OUTPUT tokens)

| u | Own USD/Mtok | Committed rent USD/Mtok | On-demand rent USD/Mtok |
|---|---|---|---|
| 30% | 0.173 | 0.627 | 0.209 |
| 60% | 0.0866 | 0.314 | 0.209 |
| 90% | 0.0577 | 0.209 | 0.209 |

Hosted list output prices (21K-25): Together AI USD 0.60; Fireworks AI USD 0.60; DeepInfra USD 0.17. Input tokens are priced separately (USD 0.037 to 0.15 per million); the modelled cost is per output token and includes the prefill work of the benchmark mix.

Utilisation at which own cost per output token equals each hosted output price (B200, gpt-oss-120b):

| Hosted price list | USD per M output | u at which own = price |
|---|---|---|
| Together AI | 0.60 | 8.7% |
| Fireworks AI | 0.60 | 8.7% |
| DeepInfra | 0.17 | 30.6% |

Reasoning tokens are billed as output tokens (21K-26, 21K-27). If a request emits r reasoning tokens per visible answer token, the cost of one visible token is (1 + r) times the cost per output token (ILLUSTRATIVE r):

| r (A) | Multiplier | DeepSeek-R1 B200 v6.1 own u=60% EUR per M visible tokens | USD |
|---|---|---|---|
| 0 | 1x | 0.121 | 0.139 |
| 2 | 3x | 0.363 | 0.418 |
| 5 | 6x | 0.726 | 0.835 |
| 10 | 11x | 1.33 | 1.53 |

### 11. Software maturity and hardware anchors (own, u = 60%, EUR per million output tokens)

| Anchor | Prec. | Tokens/s per system | Tokens/s per GPU (derived) | Own u=60% | Own u=100% |
|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) | fp8 | 34,029.4 | 4,253.7 | 0.127 | 0.0763 |
| Llama 2 70B  B200 (v5.1) | fp4 | 99,123.0 | 12,390.4 | 0.0685 | 0.0411 |
| Llama 2 70B  B200 (v6.1) | fp4 | 102,398.0 | 12,799.8 | 0.0663 | 0.0398 |
| Llama 3.1 405B H200 (v5.1) | fp8 | 295.4 | 36.9 | 14.6 | 8.79 |
| Llama 3.1 405B B200 (v5.1) | fp4 | 1,240.4 | 155.1 | 5.48 | 3.29 |
| DeepSeek-R1  B200 (v5.1) | fp4 | 18,592.2 | 2,324.0 | 0.365 | 0.219 |
| DeepSeek-R1  B200 (v6.1) | fp4 | 56,121.3 | 7,015.2 | 0.121 | 0.0726 |
| gpt-oss-120b B200 (v6.1) | fp4 | 90,204.7 | 11,275.6 | 0.0753 | 0.0452 |
| DeepSeek-R1  GB200 NVL72 (v6.1) | fp4 | 395,940.0 | 5,499.2 | 0.165 | 0.0992 |

DeepSeek-R1 B200, v5.1 to v6.1: throughput x3.02, cost per token x0.33 (same hardware, 21K-09).

Cross-check against an external modelled point (not an input): InferenceX v2 gives about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s/user (21K-22, E1/E5). Model, own, DeepSeek-R1 B200 v6.1 at u = 100%: EUR 0.0726 = USD 0.0835 per million output tokens; MLPerf Server TPOT limit is 80 ms (12.5 tokens/s/user), so the interactivity differs and the figures are not like for like.

Cross-check of own cost per GPU-hour against SemiAnalysis USD 1.42 per GPU-hour excluding rental margin (21H-19; GPU, life and inputs not stated, so not an input): model B200 EUR 1.83 = USD 2.11, H200 EUR 1.17 = USD 1.34 per GPU-hour.

### 12. Break-even with and without a headroom factor b

Definitions. Occupancy a = share of paid hours in which the system serves load. Headroom b = load level in those hours as a share of the benchmark saturation throughput (b below 1 keeps latency within the TTFT/TPOT limits). u = a x b for the owner, who pays for every hour. A pay-per-use renter pays R per hour for the hours with load only, and needs the same headroom b. Own cost per token F / (a b M); rent per token R / (b M). Own is cheaper when a > F / R: the break-even OCCUPANCY a* = F / R does not depend on b. In saturation terms u* = b F / R, which falls as b falls. The 25% of round 1 is a*, and it equals u* only at b = 1 (the upper bound of u*). If the renter instead holds instances in hours it does not use (occupancy a_r), rent per token is R / (a_r b M) and the owner's break-even occupancy falls to a_r F / R. With a_r = 1 (instances held and always used) the comparison is own per hour against rent per hour, no break-even exists, and the ratio F / R applies at every u.

| System (vs on-demand list, table 3) | a* = F/R (any common b) | u* at b = 1.0 | u* at b = 0.8 | u* at b = 0.7 | a* if renter holds at a_r = 0.8 | a* if renter holds at a_r = 0.6 |
|---|---|---|---|---|---|---|
| H200 | 24.9% | 24.9% | 19.9% | 17.4% | 19.9% | 14.9% |
| B200 | 24.8% | 24.8% | 19.9% | 17.4% | 19.9% | 14.9% |
| GB200 | 16.4% | 16.4% | 13.1% | 11.5% | 13.1% | 9.8% |

u* is a ratio of a modelled hourly cost to a list price per hour. It does not depend on the throughput anchor, the model served, the precision or the token, which is why it is the same for all anchors of one hardware class. The anchor enters only the cost per token.

### 13. Is the H200 and B200 agreement an artefact of the 1.6x B200 capex assumption?

Nebius on-demand B200 / H200 = 1.574; assumed B200 / H200 capex = 1.6. Variants of B200 capex (multiple of the USD 250,000 H100 server, A):

| B200 server capex | Own EUR per GPU-h | u* vs Nebius on-demand 8.50 | Own / committed (Silicon 7.64) | Committed / own | Llama 2 70B own u=60% | own u=30% |
|---|---|---|---|---|---|---|
| 1.3x = USD 325,000 | 1.58 | 21.3% | 0.24 | 4.21 | 0.059 | 0.118 |
| 1.6x = USD 400,000 | 1.83 | 24.8% | 0.28 | 3.62 | 0.0685 | 0.137 |
| 2.0x = USD 500,000 | 2.18 | 29.4% | 0.33 | 3.05 | 0.0813 | 0.163 |

H200 capex variants (multiple of the H100 server, A; the H200 may cost more than the H100):

| H200 server capex | Own EUR per GPU-h | u* vs Nebius on-demand 5.40 | Committed (3.76) / own | Llama 2 70B own u=60% |
|---|---|---|---|---|
| 1.0x = USD 250,000 | 1.17 | 24.9% | 2.80 | 0.127 |
| 1.2x = USD 300,000 | 1.34 | 28.5% | 2.44 | 0.146 |
| 1.4x = USD 350,000 | 1.51 | 32.1% | 2.17 | 0.164 |

The u* values 24.9% (H200) and 24.8% (B200) agree because the assumed capex ratio (1.6 x) is close to the rent ratio 8.50 / 5.40 = 1.57 and the H200 price is assumed equal to the H100 price; they are not two confirmations. The spread of u* over the lists of table 4 (10% to 30%) is the honest range.

### 14. Cost of capital and the committed-rent to own-cost ratio

Ledger: CoreWeave's recourse DDTL facilities carry effective rates of 9% to 15%, the non-recourse DDTL 4.0 about 7% (21I-02). A hyperscaler borrows for less; a leveraged neocloud for more.

| WACC | H200 own EUR/GPU-h | B200 own EUR/GPU-h | H200 u* | B200 u* | H200 committed / own | B200 committed / own | Llama 2 70B B200 own u=60% | H200 own u=60% |
|---|---|---|---|---|---|---|---|---|
| 8% | 1.17 | 1.83 | 24.9% | 24.8% | 2.80 | 3.62 | 0.0685 | 0.127 |
| 12% | 1.3 | 2.05 | 27.8% | 27.7% | 2.51 | 3.24 | 0.0765 | 0.142 |
| 15% | 1.41 | 2.21 | 30.0% | 30.0% | 2.32 | 3.00 | 0.0827 | 0.154 |

Committed rent is 2.8 (H200) to 3.6 (B200) times the modelled own cost. What would have to be true: the model omits or understates lead time, software licences, staff beyond a 10% uplift, network and storage beyond the server price, failures and spares, and financing at observed rates; or the rent contains a scarcity premium in 2026 (21F-30, 21G-27); or the owner's server price is above the estimate (single-factor reading below). A cumulative stress of the B200 own cost:

| Step (cumulative) | B200 own EUR per GPU-h | Committed (7.64) / own | u* vs Nebius on-demand |
|---|---|---|---|
| Base | 1.83 | 3.62 | 24.8% |
| + cost of capital 15% | 2.21 | 3.00 | 30.0% |
| + life 3 years | 2.98 | 2.23 | 40.3% |
| + capex x1.5 | 4.17 | 1.59 | 56.5% |
| + operations uplift 30% | 4.93 | 1.35 | 66.7% |
| + German price incl. taxes and PUE 1.54 | 5.26 | 1.26 | 71.2% |
| + colocation facility (CBRE as monthly, A) | 5.19 | 1.28 | 70.2% |

Single-factor reading: own capex would have to be 4.52 times the base (B200) or 3.46 times (H200) for own to equal committed rent.

### 15. Electricity share of own cost: Sweden excl. taxes against Germany incl. taxes

| Price | PUE | H200 energy share | B200 energy share | GB200 NVL72 energy share |
|---|---|---|---|---|
| Sweden band IF excl. taxes, EUR 0.0728 | 1.14 | 6.3% | 6.0% | 7.1% |
| Sweden band IF excl. taxes, EUR 0.0728 | 1.3 | 7.1% | 6.7% | 8.0% |
| Sweden band IF excl. taxes, EUR 0.0728 | 1.54 | 8.3% | 7.9% | 9.4% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.14 | 14.5% | 13.9% | 16.3% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.3 | 16.2% | 15.5% | 18.1% |
| Germany band IF incl. taxes, EUR 0.1869 | 1.54 | 18.6% | 17.8% | 20.7% |

### 16. Worked organisations, German power price for Hansa (illustrative, A)

Hansa: 2 x 8x B200, DeepSeek-R1 anchor 56,121.3 tokens/s (CoreWeave (different submitter from v5.1)), 202.0 M tokens per hour per server; capacity 3,539.7 bn tokens a year; demand 800 bn; u = 22.6%. On-demand rent (Nebius 8.50 USD per GPU-hour): EUR 0.293 per M tokens, EUR 0.0585 per claim; committed rent at the same u: EUR 1.164 per M tokens.

| Case | Own cost EUR per year | EUR per M tokens | EUR per claim | On-demand rent EUR per claim | Modelled gap vs pay-per-use rent EUR per year | u* vs Nebius on-demand |
|---|---|---|---|---|---|---|
| Sweden, excl. taxes 0.0728, Epoch-derived facility (round 1) | 257,081 | 0.321 | 0.0643 | 0.0585 | 22,943 | 24.8% |
| Germany, excl. taxes 0.1283, Epoch-derived facility | 271,593 | 0.339 | 0.0679 | 0.0585 | 37,455 | 26.2% |
| Germany, incl. taxes 0.1869, Epoch-derived facility | 286,916 | 0.359 | 0.0717 | 0.0585 | 52,778 | 27.7% |
| Germany, excl. taxes 0.1283, colocation EUR 145 per kW-month (A) | 279,942 | 0.350 | 0.0700 | 0.0585 | 45,805 | 27.0% |
| Germany, incl. taxes 0.1869, colocation EUR 145 per kW-month (A) | 295,265 | 0.369 | 0.0738 | 0.0585 | 61,128 | 28.5% |

The gap is a modelled cost difference against pay-per-use rent. On-demand rent does not buy residency, exit control or committed capacity, so the gap is not a price of control. A two-server estate would not buy power at the band IF price (8 to 17 MW); the German price is the closest published indication, not a tariff for this estate.

Nordvik: one 8x B200 at the gpt-oss-120b anchor (90,204.7 tokens/s, CoreWeave): 324.7 M tokens per hour, 237.1 bn a month; demand 2 bn a month gives u = 0.84%; own cost EUR 10,712 a month = EUR 5.36 per M tokens; hosted list USD 0.60 = EUR 0.522 per M, about EUR 1,043 a month before input tokens; own = hosted at u = 8.7%.

### 17. Small buyer (a few servers in a colocation hall): break-even with colocation rent and German power incl. taxes

| Case | System | Own EUR per GPU-h | u* vs Nebius on-demand | Committed / own |
|---|---|---|---|---|
| Base (Epoch-derived, SE excl.) | H200 | 1.17 | 24.9% | 2.80 |
| Base (Epoch-derived, SE excl.) | B200 | 1.83 | 24.8% | 3.62 |
| Colocation, SE excl. | H200 | 1.21 | 25.7% | 2.71 |
| Colocation, SE excl. | B200 | 1.89 | 25.6% | 3.51 |
| Colocation, DE incl., PUE 1.54 | H200 | 1.39 | 29.7% | 2.35 |
| Colocation, DE incl., PUE 1.54 | B200 | 2.17 | 29.4% | 3.06 |

The break-even is a per-server ratio: the facility basis moves it by a few points and no scale threshold appears in the model. What a small buyer lacks (volume prices on the server, load to reach u, lead time) enters through the capex multiple and u, not through u*.

### 18. Explicit external cross-checks

| Case | H200 own USD per GPU-h | B200 own USD per GPU-h |
|---|---|---|
| Base (8%, 5 y) | 1.34 | 2.11 |
| 12%, 5 y | 1.50 | 2.35 |
| 8%, 6 y | 1.21 | 1.89 |
| 12%, 3 y | 2.04 | 3.23 |

SemiAnalysis: USD 1.42 per GPU-hour excluding any rental margin (21H-19); the GPU, life, cost of capital and power price are not stated, so it is a cross-check of the order of magnitude, not an input. The model's own cost brackets it (H200 USD 1.34, B200 USD 2.11 at the base), but market committed rent (USD 3.76 and 7.64) is 2.6 to 5.4 times that figure.

InferenceX v2 (21K-22): about USD 0.56 per million output tokens for DeepSeek R1 FP4 on B200 at 50 tokens/s per user, modelled by SemiAnalysis on an owned-hyperscaler basis. Model at u = 100% on the MLPerf Server anchor (12.5 tokens/s per user at the 80 ms limit): USD 0.0835. Ratio 6.7. A realised-throughput factor of 0.15 on the anchor reproduces the InferenceX point: interactive products at 50 tokens/s per user run far below the MLPerf Server figure, so the anchor is a floor on cost, and the throughput sensitivity should span 0.15 to 1.0.

### 19. Exact ratios quoted in the chapter

| Ratio | Value |
|---|---|
| Committed rent / own cost per GPU-hour, B200 (Silicon 7.64) | 3.622 |
| Committed rent / own cost per GPU-hour, H200 (Silicon 3.76) | 2.800 |
| Own / committed, B200 | 0.276 |
| Own / committed, H200 | 0.357 |
| Committed renter / owner cost per token, Llama 2 70B B200 (any u) | 3.622 |
| Committed renter / owner cost per token, Llama 2 70B H200 (any u) | 2.800 |
| Azure ND H100 v5 Sweden Central 15.977 / Nebius H100 4.50 (21G-11, 21G-22) | 3.550 |
| Azure list 15.977 / Silicon Data index 3.19 | 5.008 |
| Nebius B200 / H200 on-demand | 1.574 |
| Capex multiple for own = committed rent, H200 / B200 | 3.46 / 4.52 |

### 20. Hansa on the colocation basis: sign and size of the annual gap on each basis

Estate: 2 x 8x B200, u = 22.6% (800 bn tokens a year against 3,540 bn capacity), colocation rent EUR 145 per kW-month on provisioned kW (A: monthly; power added separately; CBRE does not say whether power is inside it, 21H-29). Own cost does not depend on b. A pay-per-use renter serving the same tokens pays R x demand / (b M): hours with load only, with headroom b. Gap = own minus rent: positive means rent is cheaper, negative means the owner wins.

| Power price | Facility basis | Headroom b of the renter | Own EUR per year | Pay-per-use rent EUR per year | Gap own minus rent | Result |
|---|---|---|---|---|---|---|
| DE excl. taxes 0.1283 | colocation | 1.00 | 279,942 | 234,137 | +45,805 | rent cheaper |
| DE excl. taxes 0.1283 | colocation | 0.80 | 279,942 | 292,672 | -12,729 | owner cheaper |
| DE excl. taxes 0.1283 | colocation | 0.75 | 279,942 | 312,183 | -32,241 | owner cheaper |
| DE excl. taxes 0.1283 | owned-facility (Epoch-derived) | 1.00 | 271,593 | 234,137 | +37,455 | rent cheaper |
| DE excl. taxes 0.1283 | owned-facility (Epoch-derived) | 0.80 | 271,593 | 292,672 | -21,079 | owner cheaper |
| DE excl. taxes 0.1283 | owned-facility (Epoch-derived) | 0.75 | 271,593 | 312,183 | -40,590 | owner cheaper |
| DE incl. taxes 0.1869 | colocation | 1.00 | 295,265 | 234,137 | +61,128 | rent cheaper |
| DE incl. taxes 0.1869 | colocation | 0.80 | 295,265 | 292,672 | +2,594 | rent cheaper |
| DE incl. taxes 0.1869 | colocation | 0.75 | 295,265 | 312,183 | -16,918 | owner cheaper |
| DE incl. taxes 0.1869 | owned-facility (Epoch-derived) | 1.00 | 286,916 | 234,137 | +52,778 | rent cheaper |
| DE incl. taxes 0.1869 | owned-facility (Epoch-derived) | 0.80 | 286,916 | 292,672 | -5,756 | owner cheaper |
| DE incl. taxes 0.1869 | owned-facility (Epoch-derived) | 0.75 | 286,916 | 312,183 | -25,267 | owner cheaper |

Committed rent (Silicon Data B200 index USD 7.64, E5), paid for every hour: the same 2 servers EUR 931,150 a year; one server (enough capacity at b = 0.75: 1,327,381 M tokens against demand 800,000) EUR 465,575. Own, colocation, DE incl. taxes: EUR 295,265; gap own minus committed rent EUR -635,884 (same servers) and -170,309 (one server).

Which is right: both, on different inputs. The round 1 and 2 chapter figure (rent cheaper by EUR 37,000 to 53,000 with the Epoch facility, 45,805 to 61,128 with colocation) gives the renter b = 1, no headroom. The critic's figure (owner cheaper by about EUR 25,000 to 41,000) gives the renter b = 0.75 on the Epoch facility. With b = 1 the break-even is occupancy a* = 26% to 29% and Hansa's u of 22.6% is below it, so rent wins; with b = 0.75 the break-even in u-terms is 20% to 21% and Hansa is above it, so the owner wins. At b = 0.8 the colocation result lies between EUR 12,700 in the owner's favour (DE excl. taxes) and EUR 2,600 in the renter's favour (DE incl. taxes). The sign therefore depends on b, which the ledger does not measure.

### 21. Which price series each rent ratio uses (rent per GPU-hour / modelled own cost per GPU-hour)

| Series | Class | Price per GPU-h | What the series is | Grade | Ledger | Rent / own |
|---|---|---|---|---|---|---|
| Nebius on-demand list | H200 | 5.40 USD | list price, pay per use | E3 | 21G-22 | 4.02 |
| OVHcloud h200-1920 catalogue | H200 | 5.25 EUR | list price, pay per use | E3 | 21G-23 | 4.50 |
| AWS p5en on-demand us-east-1 | H200 | 7.91 USD | list price, pay per use | E3 | 21G-03 | 5.89 |
| AWS Capacity Block p5e | H200 | 6.87 USD | list price for a fixed reserved period | E3 | 21G-08 | 5.11 |
| Azure H200 Sweden Central 3-year reservation | H200 | 6.86 USD | price-list contract offer (term total / hours, derived) | E3 | 21G-13 | 5.11 |
| Google a3-ultragpu 3-year commitment | H200 | 4.65 USD | price-list contract offer | E3 | 21G-16 | 3.46 |
| Silicon Data H200 index | H200 | 3.76 USD | index, standardised for term (vendor index, not a contract) | E5 | 21G-25 | 2.80 |
| Nebius on-demand list | B200 | 8.50 USD | list price, pay per use | E3 | 21G-22 | 4.03 |
| Lambda 8-GPU on-demand | B200 | 7.69 USD | list price, pay per use | E3 | 21G-20 | 3.65 |
| AWS p6-b200 on-demand us-east-1 | B200 | 14.24 USD | list price, pay per use | E3 | 21G-04 | 6.75 |
| AWS Capacity Block p6-b200 | B200 | 14.21 USD | list price for a fixed reserved period | E3 | 21G-08 | 6.74 |
| Google a4-highgpu 3-year commitment | B200 | 7.09 USD | price-list contract offer (column assignment inferred) | E3 | 21G-16 | 3.36 |
| Silicon Data B200 index | B200 | 7.64 USD | index, standardised for term (vendor index, not a contract) | E5 | 21G-25 | 3.62 |

The headline 2.8 (H200) and 3.6 (B200) use the Silicon Data index (E5). Price-list contract offers (E3) give 3.46 (Google three-year, H200), 3.36 (Google three-year, B200) and 5.11 (Azure three-year, H200); pay-per-use lists give 4.0 to 5.9 (H200) and 3.7 to 6.8 (B200); on-demand ratios are not committed ratios.

Exact values: Germany excl. taxes raises the Llama 2 70B B200 cost per token at u = 60% by 5.65% (0.07240 / 0.06853) and Germany incl. taxes by 11.61% (0.07649 / 0.06853); B200 own cost EUR 14.6735 per hour x 730 = EUR 10711.7 a month (EUR 5.356 per million tokens at 2 bn a month). Alphabet 2023 (21F-05): 3.9 / (11.946 + 3.9) = 24.61%; with the rounded 11.9 it would read 24.7%.


## A.6 Limits of the model

- Costs not modelled: software licences (NVIDIA AI Enterprise or equivalents), data transfer, storage beyond the bundled capital, support contracts, procurement lead time, financing structure, residual value after the stated life (zero assumed), insurance, regulatory compliance cost, staff beyond the 10% uplift, and failed-hardware replacement (21H-02: 419 unexpected interruptions in 54 days at 16K GPUs).
- Idle power: energy uses load power for every hour, which overstates energy at low u (the measured minimum in the 405B run was 3,759 W, 21K-15). The effect is below the 6 to 8% energy share.
- Input tokens: the anchor counts output tokens only (21K-13). Long-input workloads (the InferenceX 8k/1k setting, 21K-22) load the prefill (W2) harder per output token and will have lower throughput than the MLPerf Llama 2 70B figure; the model has no separate input-token term. Use the tokens/s realisation row of the tornado.
- Interactivity: the Server limit of 200 ms TPOT for Llama 2 70B is 5 tokens/s per user; the 80 ms limit for DeepSeek-R1 and gpt-oss is 12.5 tokens/s per user. Interactive products with 50 tokens/s per user run at a lower throughput per system (the Interactive scenario rows in 21K-03 to 21K-06 are 34 to 69% of Server throughput).
- Hosted prices (21K-25) are list prices of providers whose utilisation, hardware, caching and margin are unknown; a hosted price below the modelled own cost does not show a subsidy, but it shows that the provider's u, throughput or cost differ from the model's.

