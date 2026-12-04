# Appendix A: cost-per-token model (Chapter 21)

*Working draft of the appendix for Chapter 21. Illustrative: every number depends on stated assumptions (A) and on ledger inputs at the as-of date 2026-12-04. The model is the book's own worked example, not a quotation or a forecast. FX of 1.15 USD per EUR is illustrative and is not an ECB reference rate.*

## A.1 Purpose and definitions

The model gives euro per million output tokens for a stated model, precision, context and latency limit, as a function of capital, facility, electricity, operations, utilisation and sourcing form (own-and-colocate, committed rent, pay-per-use rent). The throughput anchor is the MLPerf Inference Server-scenario result of one system at the benchmark's TTFT/TPOT limits (a saturated, latency-bounded figure). Utilisation u is defined as billable output tokens divided by the product of the anchor tokens per second and the paid seconds. It is not MFU and not driver-level GPU utilisation.

**Model.** For a system class h (8-GPU server or NVL72 rack):

- capital per hour = capex_h / FX x CRF(life, WACC) / 8,760, with CRF(n, r) = r / (1 - (1 + r)^-n)
- facility per hour = provisioned kW x [(facility capex x CRF(14, WACC) + non-energy opex) / FX] / 8,760
- energy per hour = kW at load x PUE x price per kWh (load power in every hour, conservative: idle draw is lower)
- own cost per hour F = (capital + facility + energy) x (1 + ops uplift), paid whether or not the system is used
- tokens per hour at anchor = Server tokens/s x 3,600
- **u** = billable output tokens / (anchor tokens per second x paid seconds). It folds idle hours, partial load, latency headroom and workload mismatch into one measured ratio. It is not MFU (a training measure of FLOP/s against peak, 21H-01, 21H-03) and not driver-level "GPU utilisation" (21H-07).
- own cost per million tokens = F / (u x M tokens per hour)
- committed rent per million tokens = (GPUs x rent per GPU-hour / FX) / (u x M tokens per hour); the customer pays for all hours
- on-demand rent per million tokens = (GPUs x rent per GPU-hour / FX) / (M tokens per hour); the customer pays only for hours with load, an upper bound of flexibility that assumes instances can be released at no cost and are available when needed
- break-even utilisation u* = F / (GPUs x on-demand rent per hour): own is cheaper per token above u*. Against committed rent no u* exists, because both sides scale with 1/u; the comparison is the ratio of own to rent per GPU-hour.


## A.2 Inputs

| Input | Value in the base case | Ledger ID or label | Note |
|---|---|---|---|
| MLPerf Server tokens/s, Llama 2 70B, 8x H200 fp8 (v5.1) | 34,029.4 | 21K-03 (src 2181) | E1, per system, TTFT/TPOT 2000/200 ms (21K-12) |
| same, 8x B200 fp4 (v5.1) | 99,123.0 | 21K-04 | E1; v6.1 CoreWeave 102,398 (21K-05) |
| Llama 3.1 405B Server, 8x H200 fp8 / 8x B200 fp4 | 295.36 / 1,240.42 | 21K-08 | 6000/175 ms; B200 is fp4, H200 fp8 |
| DeepSeek-R1 Server, 8x B200 fp4, v5.1 / v6.1 | 18,592.2 / 56,121.3 | 21K-09 | 2000/80 ms; counts reasoning tokens as output |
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
| Cost of capital | 8% (4% and 12% in the sensitivity) | ASSUMPTION | Epoch's CRFs imply 6.4% (5 y) and 9.2% (14 y), see Ledger issues |
| PUE | 1.3 (1.14 and 1.54 in the sensitivity) | ASSUMPTION within 21H-13 (1.14) and 21H-24 (1.54; 1.44 at 20 MW+; 1.3 or better for 15%) | |
| Electricity, Sweden, band IF, 2025-S2 | EUR 0.0728 excl. taxes; 0.0917 incl. | 21H-26 (E2) | band IF is 70 to 150 GWh a year, 8 to 17 MW continuous (21H-26) |
| Electricity, Germany, band IF, 2025-S2 | EUR 0.1283 excl.; 0.1869 incl. | 21H-26 (E2) | |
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

Output:

```
EUR per million output tokens; u = billable tokens / (anchor tokens/s x paid seconds)
anchor                   own/h   u* | own u=30/60/90 | committed-rent | on-demand rent
Llama2-70B  H200 fp8      9.34  25% | 0.254/0.127/0.0847 | 0.712/0.356/0.237 | 0.307
Llama2-70B  B200 fp4     14.67  25% | 0.137/0.0685/0.0457 | 0.496/0.248/0.165 | 0.166
Llama3.1-405B B200 fp4   14.67  25% | 11/5.48/3.65 | 39.7/19.8/13.2 | 13.2
gpt-oss-120b B200 fp4    14.67  25% | 0.151/0.0753/0.0502 | 0.546/0.273/0.182 | 0.182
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
# anchors: (label, hw, MLPerf Server tokens/s per system, ledger, precision, TTFT/TPOT limit)
ANCH = [
    ("Llama 2 70B  H200 (v5.1)", "H200", 34029.4, "21K-03", "fp8", "2000/200 ms"),
    ("Llama 2 70B  B200 (v5.1)", "B200", 99123.0, "21K-04", "fp4", "2000/200 ms"),
    ("Llama 2 70B  B200 (v6.1)", "B200", 102398.0, "21K-05", "fp4", "2000/200 ms"),
    ("Llama 3.1 405B H200 (v5.1)", "H200", 295.36, "21K-08", "fp8", "6000/175 ms"),
    ("Llama 3.1 405B B200 (v5.1)", "B200", 1240.42, "21K-08", "fp4", "6000/175 ms"),
    ("DeepSeek-R1  B200 (v5.1)", "B200", 18592.2, "21K-09", "fp4", "2000/80 ms"),
    ("DeepSeek-R1  B200 (v6.1)", "B200", 56121.3, "21K-09", "fp4", "2000/80 ms"),
    ("gpt-oss-120b B200 (v6.1)", "B200", 90204.7, "21K-10", "fp4", "3000/80 ms"),
    ("DeepSeek-R1  GB200 NVL72 (v6.1)", "GB200", 395940.0, "21K-09", "fp4", "2000/80 ms"),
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
        rows.append([a[0], a[4], a[5], a[3], f"{a[2]:,.1f}", fmt(mt)] + [fmt(own(a, u, p)) for u in (.3, .6, .9)]
                    + [fmt(rent_committed(a, u, p)) for u in (.3, .6, .9)] + [fmt(rent_ondemand(a, p))])
    table(["Anchor", "Prec.", "TTFT/TPOT", "Ledger", "Tokens/s", "M tok/h", "Own 30%", "Own 60%", "Own 90%", "Committed 30%",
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
        ("Utilisation u (30% / 90%)", ("90%", dict(u=.9)), ("30%", dict(u=.3))),
        ("Life (years)", ("6", dict(life=6)), ("3", dict(life=3))),
        ("Cost of capital", ("4%", dict(wacc=.04)), ("12%", dict(wacc=.12))),
        ("Server capex (A: -25% / +25%)", ("-25%", dict(capex_mult=.75)), ("+25%", dict(capex_mult=1.25))),
        ("Tokens/s realised vs anchor (A: +20% / -20%)", ("+20%", dict(tps_mult=1.2)), ("-20%", dict(tps_mult=.8))),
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


if __name__ == "__main__":
    main()
```

## A.5 Outputs and sensitivity tables

The outputs below are the unabridged output of `python3 -I research/model_21/full_model.py`.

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

| Anchor | Prec. | TTFT/TPOT | Ledger | Tokens/s | M tok/h | Own 30% | Own 60% | Own 90% | Committed 30% | Committed 60% | Committed 90% | On-demand (any u) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Llama 2 70B  H200 (v5.1) | fp8 | 2000/200 ms | 21K-03 | 34,029.4 | 122.5 | 0.254 | 0.127 | 0.0847 | 0.712 | 0.356 | 0.237 | 0.307 |
| Llama 2 70B  B200 (v5.1) | fp4 | 2000/200 ms | 21K-04 | 99,123.0 | 356.8 | 0.137 | 0.0685 | 0.0457 | 0.496 | 0.248 | 0.165 | 0.166 |
| Llama 2 70B  B200 (v6.1) | fp4 | 2000/200 ms | 21K-05 | 102,398.0 | 368.6 | 0.133 | 0.0663 | 0.0442 | 0.481 | 0.24 | 0.16 | 0.16 |
| Llama 3.1 405B H200 (v5.1) | fp8 | 6000/175 ms | 21K-08 | 295.4 | 1.06 | 29.3 | 14.6 | 9.76 | 82.0 | 41.0 | 27.3 | 35.3 |
| Llama 3.1 405B B200 (v5.1) | fp4 | 6000/175 ms | 21K-08 | 1,240.4 | 4.47 | 11.0 | 5.48 | 3.65 | 39.7 | 19.8 | 13.2 | 13.2 |
| DeepSeek-R1  B200 (v5.1) | fp4 | 2000/80 ms | 21K-09 | 18,592.2 | 66.9 | 0.731 | 0.365 | 0.244 | 2.65 | 1.32 | 0.882 | 0.883 |
| DeepSeek-R1  B200 (v6.1) | fp4 | 2000/80 ms | 21K-09 | 56,121.3 | 202.0 | 0.242 | 0.121 | 0.0807 | 0.877 | 0.438 | 0.292 | 0.293 |
| gpt-oss-120b B200 (v6.1) | fp4 | 3000/80 ms | 21K-10 | 90,204.7 | 324.7 | 0.151 | 0.0753 | 0.0502 | 0.546 | 0.273 | 0.182 | 0.182 |
| DeepSeek-R1  GB200 NVL72 (v6.1) | fp4 | 2000/80 ms | 21K-09 | 395,940.0 | 1,425 | 0.331 | 0.165 | 0.11 | 1.74 | 0.871 | 0.581 | 0.605 |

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
| 1 | Utilisation u (30% / 90%) | 90%: 0.0457 | 30%: 0.137 | 0.0914 | 133% |
| 2 | Life (years) | 6: 0.0616 | 3: 0.0966 | 0.035 | 51% |
| 3 | Tokens/s realised vs anchor (A: +20% / -20%) | +20%: 0.0571 | -20%: 0.0857 | 0.0286 | 42% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.0558 | +25%: 0.0813 | 0.0255 | 37% |
| 5 | Cost of capital | 4%: 0.061 | 12%: 0.0765 | 0.0155 | 23% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.0623 | 20%: 0.0748 | 0.0125 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.0635 | 1.05: 0.0746 | 0.0111 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.0624 | colo: 0.0708 | 0.00841 | 12% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.0685 | DE incl.: 0.0765 | 0.00795 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.0679 | 1.54: 0.0695 | 0.00156 | 2% |

Llama 2 70B  H200 (v5.1), base 0.127 EUR per million tokens (u = 60%)

| Rank | Input | Low case | High case | Swing EUR/Mtok | Swing / base |
|---|---|---|---|---|---|
| 1 | Utilisation u (30% / 90%) | 90%: 0.0847 | 30%: 0.254 | 0.169 | 133% |
| 2 | Life (years) | 6: 0.114 | 3: 0.178 | 0.0638 | 50% |
| 3 | Tokens/s realised vs anchor (A: +20% / -20%) | +20%: 0.106 | -20%: 0.159 | 0.053 | 42% |
| 4 | Server capex (A: -25% / +25%) | -25%: 0.104 | +25%: 0.15 | 0.0465 | 37% |
| 5 | Cost of capital | 4%: 0.113 | 12%: 0.142 | 0.0288 | 23% |
| 6 | Ops uplift (0% / 20%) | 0%: 0.116 | 20%: 0.139 | 0.0231 | 18% |
| 7 | FX USD per EUR (1.05 / 1.25) | 1.25: 0.118 | 1.05: 0.138 | 0.0205 | 16% |
| 8 | Facility cost (x0.5 / colocation CBRE A) | x0.5: 0.115 | colo: 0.131 | 0.0164 | 13% |
| 9 | Electricity price (SE excl. / DE incl.) | SE excl.: 0.127 | DE incl.: 0.143 | 0.0155 | 12% |
| 10 | PUE (1.14 / 1.54) | 1.14: 0.126 | 1.54: 0.129 | 0.00305 | 2% |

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



## A.6 Limits of the model

- Costs not modelled: software licences (NVIDIA AI Enterprise or equivalents), data transfer, storage beyond the bundled capital, support contracts, procurement lead time, financing structure, residual value after the stated life (zero assumed), insurance, regulatory compliance cost, staff beyond the 10% uplift, and failed-hardware replacement (21H-02: 419 unexpected interruptions in 54 days at 16K GPUs).
- Idle power: energy uses load power for every hour, which overstates energy at low u (the measured minimum in the 405B run was 3,759 W, 21K-15). The effect is below the 6 to 8% energy share.
- Input tokens: the anchor counts output tokens only (21K-13). Long-input workloads (the InferenceX 8k/1k setting, 21K-22) load the prefill (W2) harder per output token and will have lower throughput than the MLPerf Llama 2 70B figure; the model has no separate input-token term. Use the tokens/s realisation row of the tornado.
- Interactivity: the Server limit of 200 ms TPOT for Llama 2 70B is 5 tokens/s per user; the 80 ms limit for DeepSeek-R1 and gpt-oss is 12.5 tokens/s per user. Interactive products with 50 tokens/s per user run at a lower throughput per system (the Interactive scenario rows in 21K-03 to 21K-06 are 34 to 69% of Server throughput).
- Hosted prices (21K-25) are list prices of providers whose utilisation, hardware, caching and margin are unknown; a hosted price below the modelled own cost does not show a subsidy, but it shows that the provider's u, throughput or cost differ from the model's.

