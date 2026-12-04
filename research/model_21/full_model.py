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
