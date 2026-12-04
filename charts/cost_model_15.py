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
