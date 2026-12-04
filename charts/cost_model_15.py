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
