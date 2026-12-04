## Chapter 15: cost model for euro per million tokens (long version)

The artefacts of the worked example in Chapter 15 are kept in version control in `charts/cost_model_15.yaml` and `charts/cost_model_15.py`, which the chapter prints in full (each under 60 lines). `charts/build_chart_data.py` regenerates the derived datasets of Figures 15.2 to 15.5 from the researchers' datasets. This section adds the printed output of the model and the sweep over the capex step. Derived estimates (E5): no figure here is a price or a cost reported by a source.

### Assumptions file

```yaml
# Cost per million output tokens: assumptions (Chapter 15). Derived estimate, not a price.
# Each value is cited [source number] or marked ASSUMPTION.
workload: MLPerf Inference Llama 2 70B 99.9%, Server scenario (TTFT 2000 ms, TPOT 200 ms), closed, Available
fx_usd_per_eur: 1.0801            # ECB reference rate, 2026-12-04 [1554]; digits to be confirmed
utilisation_base: 0.5             # ASSUMPTION: share of MLPerf Server capacity actually served
utilisation_sweep: [1.0, 0.75, 0.5, 0.3, 0.1]
pue: 1.3                          # ASSUMPTION; Google reports 1.09 for its own fleet [1550]
electricity_eur_per_kwh:          # Eurostat nrg_pc_205, band IG, 2026-S1, excl. VAT, provisional [1559]
  SE: 0.0881
  DE: 0.1267
depreciation_years: 6             # Alphabet Form 10-K 2025 [1560]; Amazon 5 to 6, Meta 5.5
capex_eur_per_accelerator: 10000  # ASSUMPTION: a unit step, not a price; replace with your quote
accelerators:
  h100_sxm:
    label: H100 SXM 80GB, 8x, FP8 weights
    tokens_per_s: 3888.3          # v5.0 best 8x Server, 31,106.3 / 8 [1533]
    price_usd_per_hour:           # per accelerator-hour, list prices, USD
      aws_stockholm_on_demand: 7.3616   # p5.48xlarge 58.8928 / 8, eu-north-1 [1552]
      nebius_on_demand: 4.50            # [1553]
  b200_sxm:
    label: B200 SXM 180GB, 8x, FP4 weights
    tokens_per_s: 12400.5         # v5.1 Lenovo Server run, 99,203.9 / 8 [1534]
    wall_w_per_accelerator: 1304.3  # same run, 10,434.7 W / 8, AC at the wall [1534]
    price_usd_per_hour:
      aws_stockholm_on_demand: 17.9053  # p6-b200.48xlarge 143.24201 / 8 [1552]
      nebius_on_demand: 8.50            # [1553]
```

### Model

```python
"""Cost per million output tokens from the assumptions file (Chapter 15). Derived estimate."""
import sys
import yaml

a = yaml.safe_load(open(sys.argv[1] if len(sys.argv) > 1 else "cost_model_15.yaml"))
fx, pue, life = a["fx_usd_per_eur"], a["pue"], a["depreciation_years"]
HOURS_PER_YEAR = 8760


def tokens_per_hour(acc, u):
    """Tokens served per accelerator-hour at utilisation u (share of the MLPerf Server rate)."""
    return acc["tokens_per_s"] * 3600 * u


def rented_eur_per_mtok(acc, basis, u):
    """List price per accelerator-hour (USD) / tokens per hour, in EUR per million tokens."""
    return acc["price_usd_per_hour"][basis] / fx / tokens_per_hour(acc, u) * 1e6


def owned_eur_per_mtok(acc, country, u):
    """Straight-line capex plus electricity at the wall (constant draw); excludes everything else."""
    capex_h = a["capex_eur_per_accelerator"] / (life * HOURS_PER_YEAR)
    power_h = acc["wall_w_per_accelerator"] / 1000 * pue * a["electricity_eur_per_kwh"][country]
    return (capex_h + power_h) / tokens_per_hour(acc, u) * 1e6


def energy_eur_per_mtok(j_per_token, country):
    """Electricity only, at the audited load: J per token at the wall x PUE x price."""
    return j_per_token * 1e6 / 3.6e6 * pue * a["electricity_eur_per_kwh"][country]


if __name__ == "__main__":
    for u in a["utilisation_sweep"]:
        row = [f"{u:4.0%}"]
        for name, acc in a["accelerators"].items():
            for basis in acc["price_usd_per_hour"]:
                row.append(f"{name}/{basis}: {rented_eur_per_mtok(acc, basis, u):.3f}")
        print("  ".join(row))
    b200 = a["accelerators"]["b200_sxm"]
    print("owned B200 SE, u=0.5:", round(owned_eur_per_mtok(b200, "SE", 0.5), 4))
    print("electricity SE, 0.1052 J/token:", round(energy_eur_per_mtok(0.1052, "SE"), 5))
```

### Printed output (rented cost, EUR per million output tokens, by utilisation)

```text
100%  h100_sxm/aws_stockholm_on_demand: 0.487  h100_sxm/nebius_on_demand: 0.298  b200_sxm/aws_stockholm_on_demand: 0.371  b200_sxm/nebius_on_demand: 0.176
 75%  h100_sxm/aws_stockholm_on_demand: 0.649  h100_sxm/nebius_on_demand: 0.397  b200_sxm/aws_stockholm_on_demand: 0.495  b200_sxm/nebius_on_demand: 0.235
 50%  h100_sxm/aws_stockholm_on_demand: 0.974  h100_sxm/nebius_on_demand: 0.595  b200_sxm/aws_stockholm_on_demand: 0.743  b200_sxm/nebius_on_demand: 0.353
 30%  h100_sxm/aws_stockholm_on_demand: 1.623  h100_sxm/nebius_on_demand: 0.992  b200_sxm/aws_stockholm_on_demand: 1.238  b200_sxm/nebius_on_demand: 0.588
 10%  h100_sxm/aws_stockholm_on_demand: 4.869  h100_sxm/nebius_on_demand: 2.976  b200_sxm/aws_stockholm_on_demand: 3.713  b200_sxm/nebius_on_demand: 1.763
owned B200 SE, u=0.5: 0.0152
electricity SE, 0.1052 J/token: 0.00335
```

### Sweep over the capex step (owner's case, Sweden, B200)

The capex values are parameters of the sweep, not prices; the ledger holds no purchase price. Straight-line over six years (the Alphabet filing), electricity at the wall at a PUE of 1.3 (assumption), constant draw whatever the utilisation. Staff, network, building, financing, maintenance and margin are not modelled (Chapter 21).

```python
"""Capex sweep and component split for the owner's case (Chapter 15, Appendix A material). Run: python3 sweep.py charts/cost_model_15.py charts/cost_model_15.yaml"""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1]); cm = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], sys.argv[2]]; spec.loader.exec_module(cm)
b200 = cm.a["accelerators"]["b200_sxm"]
power_h = b200["wall_w_per_accelerator"] / 1000 * cm.pue * cm.a["electricity_eur_per_kwh"]["SE"]
print(f"electricity per accelerator-hour, SE: {power_h:.4f} EUR")
for capex in (10000, 20000, 40000):
    capex_h = capex / (cm.life * cm.HOURS_PER_YEAR)
    for u in (0.5, 0.3):
        c = (capex_h + power_h) / cm.tokens_per_hour(b200, u) * 1e6
        print(f"capex {capex:>6} EUR  u={u:.1f}  capex/h {capex_h:.3f}  EUR per Mtok {c:.4f}  electricity share {power_h/(capex_h+power_h):.0%}")
```

```text
electricity per accelerator-hour, SE: 0.1494 EUR
capex  10000 EUR  u=0.5  capex/h 0.190  EUR per Mtok 0.0152  electricity share 44%
capex  10000 EUR  u=0.3  capex/h 0.190  EUR per Mtok 0.0254  electricity share 44%
capex  20000 EUR  u=0.5  capex/h 0.381  EUR per Mtok 0.0237  electricity share 28%
capex  20000 EUR  u=0.3  capex/h 0.381  EUR per Mtok 0.0396  electricity share 28%
capex  40000 EUR  u=0.5  capex/h 0.761  EUR per Mtok 0.0408  electricity share 16%
capex  40000 EUR  u=0.3  capex/h 0.761  EUR per Mtok 0.0680  electricity share 16%
```
