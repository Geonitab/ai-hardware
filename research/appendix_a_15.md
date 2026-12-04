## Chapter 15: cost model for euro per million tokens (long version)

The artefacts of the worked example in Chapter 15 are kept in version control in `charts/cost_model_15.yaml` and `charts/cost_model_15.py`, which the chapter prints in full. `charts/build_chart_data.py` regenerates the derived datasets of Figures 15.2 to 15.5 from the researchers' datasets. This section adds the printed output of the model. Derived estimates (E5): no figure here is a price or a cost reported by a source. Round 1 replaced the earlier owner's-case sweep over an unsourced capex step (EUR 10,000 to 40,000 per accelerator) with the break-even capex below, because the ledger holds no purchase price and the earlier step did not share the boundary of the wall power.

### Assumptions file

```yaml
# Cost per million output tokens: assumptions (Chapter 15). Derived estimate, not a price.
# Each value is cited [source number] or marked ASSUMPTION.
workload: MLPerf Inference Llama 2 70B 99.9%, Server scenario (TTFT 2000 ms, TPOT 200 ms), closed, Available; output tokens only, inputs and outputs up to 1,024 tokens
fx_usd_per_eur: 1.0801            # ECB reference rate, 2026-12-04, confirmed on the ECB Data Portal [1554]
utilisation_base: 0.5             # ASSUMPTION: share of MLPerf Server capacity actually served, equal for both chips
utilisation_sweep: [1.0, 0.75, 0.5, 0.3, 0.1]
pue: 1.3                          # ASSUMPTION; Google reports 1.09 for its own fleet [1550]
electricity_eur_per_kwh:          # Eurostat nrg_pc_205, band IG, 2026-S1, excl. VAT [1559]
  SE: 0.0881
  DE: 0.1267
depreciation_years: 6             # Alphabet Form 10-K 2025 [1560]; Amazon 5 to 6, Meta 5.5
capex_eur_per_accelerator: null   # no purchase price in the ledger; the whole 8-GPU system / 8, the boundary of wall power; supply a quote
sweep_bases: [aws_stockholm_on_demand, nebius_on_demand]
accelerators:
  h100_sxm:
    label: H100 SXM 80GB, 8x, FP8 weights
    tokens_per_s: 3888.3          # v5.0 best 8x Server, 31,106.3 / 8 [1533]
    price_usd_per_hour:           # per accelerator-hour, list prices, USD
      aws_stockholm_on_demand: 7.3616   # p5.48xlarge 58.8928 / 8, eu-north-1 [1552]
      nebius_on_demand: 4.50            # [1553]
      aws_capacity_block: 5.9696        # p5.48xlarge 47.757 / 8 [1555]
      aws_reserved_3y_no_upfront: 3.1802  # p5.48xlarge 25.44169 / 8, 3-year standard [1552]
  b200_sxm:
    label: B200 SXM 180GB, 8x, FP4 weights
    tokens_per_s: 12400.5         # v5.1 Lenovo Server run, 99,203.9 / 8 [1534]
    wall_w_per_accelerator: 1304.3  # same run, 10,434.7 W / 8, AC at the wall [1534]
    price_usd_per_hour:
      aws_stockholm_on_demand: 17.9053  # p6-b200.48xlarge 143.24201 / 8 [1552]
      nebius_on_demand: 8.50            # [1553]
      aws_capacity_block: 14.2083       # p6-b200.48xlarge 113.666 / 8 [1555]
```

### Model

```python
"""Cost per million output tokens from the assumptions file (Chapter 15). Derived estimate."""
import sys
import yaml

a = yaml.safe_load(open(sys.argv[1] if len(sys.argv) > 1 else "cost_model_15.yaml"))
fx, pue, life, u0 = a["fx_usd_per_eur"], a["pue"], a["depreciation_years"], a["utilisation_base"]
HOURS_PER_YEAR = 8760
H100, B200 = a["accelerators"]["h100_sxm"], a["accelerators"]["b200_sxm"]


def tokens_per_hour(acc, u):
    """Tokens served per accelerator-hour at utilisation u (share of the MLPerf Server rate)."""
    return acc["tokens_per_s"] * 3600 * u


def rented_eur_per_mtok(acc, basis, u):
    """List price per accelerator-hour (USD) / tokens per hour, in EUR per million tokens."""
    return acc["price_usd_per_hour"][basis] / fx / tokens_per_hour(acc, u) * 1e6


def power_eur_per_hour(acc, country, pue_=None):
    """Electricity at the wall of the system under test per accelerator-hour, constant draw."""
    return acc["wall_w_per_accelerator"] / 1000 * (pue_ or pue) * a["electricity_eur_per_kwh"][country]


def breakeven_capex(acc, country):
    """System capex per accelerator at which straight-line capital per hour equals electricity per hour."""
    return power_eur_per_hour(acc, country) * life * HOURS_PER_YEAR


def energy_eur_per_mtok(j_per_token, country):
    """Electricity only, at the audited load: J per token at the wall x PUE x price."""
    return j_per_token * 1e6 / 3.6e6 * pue * a["electricity_eur_per_kwh"][country]


def owned_eur_per_mtok(acc, country, u):
    """Straight-line capex plus electricity; needs a quote in capex_eur_per_accelerator."""
    capex_h = a["capex_eur_per_accelerator"] / (life * HOURS_PER_YEAR)
    return (capex_h + power_eur_per_hour(acc, country)) / tokens_per_hour(acc, u) * 1e6


if __name__ == "__main__":
    for u in a["utilisation_sweep"]:
        row = [f"{u:4.0%}"]
        for name, acc in a["accelerators"].items():
            row += [f"{name}/{b}: {rented_eur_per_mtok(acc, b, u):.3f}" for b in a["sweep_bases"]]
        print("  ".join(row))
    print("B200 cost against H100 cost, equal utilisation (rows: H100 basis, columns: B200 basis)")
    for hb in H100["price_usd_per_hour"]:
        print(f"{hb:28s}", *[f"{bb}: {rented_eur_per_mtok(B200, bb, u0) / rented_eur_per_mtok(H100, hb, u0):.2f}" for bb in B200["price_usd_per_hour"]])
    for c in a["electricity_eur_per_kwh"]:
        print(f"{c}: electricity per accelerator-hour {power_eur_per_hour(B200, c):.4f} EUR; at PUE 1.0 and 1.6: "
              f"{power_eur_per_hour(B200, c, 1.0):.4f}, {power_eur_per_hour(B200, c, 1.6):.4f}; break-even capex {breakeven_capex(B200, c):,.0f} EUR; "
              f"electricity at 0.1052 J per token {energy_eur_per_mtok(0.1052, c):.5f} EUR per Mtok")
    if a["capex_eur_per_accelerator"]:
        print("owned B200 SE:", round(owned_eur_per_mtok(B200, "SE", u0), 4))
```

### Printed output

Rows 1 to 5: rented cost in EUR per million output tokens by utilisation (Table 15.7). Then the ratio of the B200 cost to the H100 cost at equal utilisation (50 per cent) for each pairing of list-price channels (Table 15.8; a ratio of 0.76 is a fall of 24 per cent). Last, electricity per accelerator-hour for the B200 system at the wall (Sweden and Germany) at the assumed PUE of 1.3 and at 1.0 and 1.6, and the break-even capex per accelerator (Table 15.9): the system price per accelerator at which straight-line capital over six years equals electricity per hour. The break-even uses the whole 8-GPU system at the wall, host included, so a purchase price compared with it must be the system price per accelerator, without network fabric, building or financing (Chapter 21).

```text
100%  h100_sxm/aws_stockholm_on_demand: 0.487  h100_sxm/nebius_on_demand: 0.298  b200_sxm/aws_stockholm_on_demand: 0.371  b200_sxm/nebius_on_demand: 0.176
 75%  h100_sxm/aws_stockholm_on_demand: 0.649  h100_sxm/nebius_on_demand: 0.397  b200_sxm/aws_stockholm_on_demand: 0.495  b200_sxm/nebius_on_demand: 0.235
 50%  h100_sxm/aws_stockholm_on_demand: 0.974  h100_sxm/nebius_on_demand: 0.595  b200_sxm/aws_stockholm_on_demand: 0.743  b200_sxm/nebius_on_demand: 0.353
 30%  h100_sxm/aws_stockholm_on_demand: 1.623  h100_sxm/nebius_on_demand: 0.992  b200_sxm/aws_stockholm_on_demand: 1.238  b200_sxm/nebius_on_demand: 0.588
 10%  h100_sxm/aws_stockholm_on_demand: 4.869  h100_sxm/nebius_on_demand: 2.976  b200_sxm/aws_stockholm_on_demand: 3.713  b200_sxm/nebius_on_demand: 1.763
B200 cost against H100 cost, equal utilisation (rows: H100 basis, columns: B200 basis)
aws_stockholm_on_demand      aws_stockholm_on_demand: 0.76 nebius_on_demand: 0.36 aws_capacity_block: 0.61
nebius_on_demand             aws_stockholm_on_demand: 1.25 nebius_on_demand: 0.59 aws_capacity_block: 0.99
aws_capacity_block           aws_stockholm_on_demand: 0.94 nebius_on_demand: 0.45 aws_capacity_block: 0.75
aws_reserved_3y_no_upfront   aws_stockholm_on_demand: 1.77 nebius_on_demand: 0.84 aws_capacity_block: 1.40
SE: electricity per accelerator-hour 0.1494 EUR; at PUE 1.0 and 1.6: 0.1149, 0.1839; break-even capex 7,851 EUR; electricity at 0.1052 J per token 0.00335 EUR per Mtok
DE: electricity per accelerator-hour 0.2148 EUR; at PUE 1.0 and 1.6: 0.1653, 0.2644; break-even capex 11,292 EUR; electricity at 0.1052 J per token 0.00481 EUR per Mtok
```

Relative utilisation: the B200 cost equals the H100 cost when the B200 is filled to 0.76 (AWS on-demand pair) or 0.59 (Nebius pair) of the H100's utilisation, the cost ratios at equal utilisation. FX: every euro figure scales inversely with the rate. The disconfirmer test of T2 in the chapter uses peak ratios from Table 15.2 (4,500 / 1,979 = 2.27 for dense FP8; 9,000 / 1,979 = 4.55 for FP4 against FP8) and the hourly price ratios 2.432 (AWS) and 1.889 (Nebius): 2.432 / 2.274 = 1.07 and 2.432 / 4.548 = 0.53; 1.889 / 2.274 = 0.83 and 1.889 / 4.548 = 0.42, against the derived ratios 0.76 and 0.59.
