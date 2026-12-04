## Appendix A.5: Chapter 5 artefacts (TPUs and custom ASICs)

Three artefacts: the full script behind Table 5.7 of Chapter 5 (what a chip-hour list price buys, with no price per token), a template for the five questions of the practical guide, and an illustrative AI Decision Record for Nordvik Region. All values are illustrative or taken from the ledger `research/claims_05.md` as of 2026-12-04; the grade of every derived number is E5.

### A.5.1 Chip-hour calculator: bandwidth and capacity per list dollar (Python)

```python
"""Chapter 5 worked example: what a chip-hour list price buys.

Reads the YAML block of the worked example (saved as ch05_chip_hour.yaml), prints Table 5.7 and checks each AWS per-chip price against instance price over chips and prints the Inf2 premium against the GPU baseline set (Proposition 7). Trainium3 capacity is 144 GiB = 154.6 GB (hbm_gb in the YAML), which gives 273 sequences.
Boundary: chip-hour at list price; memory only; no interconnect, utilisation, power or staff.
The result is a ratio of two vendor numbers and a memory-fit count. It is not a price per token:
that needs a measured throughput at a stated model and latency.
"""
import math
import sys
import yaml

def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)

def kv_gb_per_sequence(m):
    """K and V, all layers, 16-bit by default, for one sequence of context_tokens."""
    return 2 * m["layers"] * m["kv_heads"] * m["head_dim"] * m["kv_bytes"] * m["context_tokens"] / 1.0e9

def main(path):
    d = load(path)
    m = d["model"]
    per_seq = kv_gb_per_sequence(m)
    print(f"KV cache per sequence: {per_seq:.3f} GB at {m['context_tokens']} tokens")
    print(f"{'block':20s} {'part':16s} {'GB/s':>6s} {'USD/h':>8s} {'GB/s per USD-h':>15s} {'sequences':>10s}")
    for c in d["chips"]:
        ratio = math.floor(c["hbm_gb_s"] / c["usd"] + 0.5)   # round half up, as in Table 5.7
        fit = math.floor((c["hbm_gb"] - m["weight_gb"]) / per_seq)
        print(f"{c['block']:20s} {c['name']:16s} {c['hbm_gb_s']:6d} {c['usd']:8.4f} {ratio:15.0f} {fit:10d}")
        if "instance_usd" in c:   # the per-chip price must equal instance price over chips, as AWS prints it
            per_chip = c["instance_usd"] / c["chips"]
            flag = "ok" if abs(per_chip - c["usd"]) / c["usd"] < 0.002 else "CHECK"
            print(f"{'':20s} {c['instance']} {c['instance_usd']} / {c['chips']} chips = {per_chip:.4f} {flag}")
    # Regional premium: same product, a European region against US East (Ohio) or us-central1.
    pairs = (("inf2.48xlarge Stockholm", 14.2793900, 12.9812700), ("inf2.48xlarge Ireland", 16.2265800, 12.9812700),
             ("inf2.48xlarge Frankfurt", 19.4719000, 12.9812700), ("p5.48xlarge Stockholm", 58.8928, 55.04),
             ("p5.48xlarge Frankfurt", 68.80, 55.04), ("Ironwood europe-west2", 13.20, 12.00),
             ("Trillium europe-west4", 2.97, 2.70), ("v5e europe-west1", 1.32132, 1.20), ("v5e europe-west4", 1.56, 1.20))
    for name, eu, base in pairs:
        print(f"{name}: list premium {100 * (eu / base - 1):.0f}%")
    # Proposition 7: Inf2 premium against the GPU baseline set (p4d, g5 and, where priced, p5), in points.
    # Stockholm, Ireland, Frankfurt; None = not listed in the region. Premiums in per cent, from the same price list.
    inf2 = (10, 25, 50)
    baseline = {"p4d": (8, 8, 25), "g5": (6, 12, 25), "p5": (7, None, 25)}
    for i, region in enumerate(("Stockholm", "Ireland", "Frankfurt")):
        gaps = {k: inf2[i] - v[i] for k, v in baseline.items() if v[i] is not None}
        flag = "above threshold" if min(gaps.values()) > 10 else "within threshold"
        print(f"Inf2 {region}: excess over {gaps} points ({flag}; threshold 10 points)")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ch05_chip_hour.yaml")
```

### A.5.2 Custom-silicon figure intake record (YAML template)

```yaml
# Template: one record per candidate and per figure that enters a decision (Chapter 5, practical guide)
record: CSF-NR-0501            # illustrative identifier, Nordvik Region, Chapter 5, sequence 01
as_of: 2026-12-04
candidate: managed assistant service on vendor custom silicon   # illustrative
figure:
  quantity: peak throughput              # peak, ratio, price, result
  value: 2.52
  unit: PFLOPS
  precision: FP8
  dense_or_sparse: not stated            # if not stated, do not compare across vendors
  scope: chip                            # chip, package, node, rack
source:
  number: 525
  grade: E3                              # E1 to E5; vendor specification
  run_by: vendor
  date: 2025-12-02
baseline_of_ratio: null                  # part, generation, software, model, context, latency; null if none
price_basis:
  purchase_model: on-demand              # on-demand, committed, capacity-block
  region: eu-north-1
  date: 2026-12-03
  per: chip-hour
throughput_measured:
  model: null                            # required before a chip-hour price becomes a token price
  tokens_per_s: null
vendor_support_lifetime_years: null      # ask in writing; Inf1 virtual environments ended about six years after launch
decision: do-not-compare-until-basis-stated
```

### A.5.3 AI Decision Record, Nordvik Region (illustrative)

```yaml
aidr: AIDR-1700                # illustrative, reserved range 1700 to 1749
title: Custom silicon is bought as a property of a managed service, not as capacity
status: proposed
as_of: 2026-12-04
organisation: Nordvik Region   # illustrative
context:
  demand: [W2 Prefill, W3 Decode, W4 Retrieve and embed]
  constraints: [residency rules for health and social-care records, public procurement]
decision:
  - do not procure custom-silicon capacity directly
  - require each managed-service supplier to state silicon, region, price per million tokens at a stated model and latency, and software support lifetime
  - record any figure used in the decision with the intake record of A.5.2
exit_conditions:
  - supplier cannot state the silicon or the region
  - price per million tokens is not given at a stated model and latency
review: when the supplier's silicon changes or a new generation is announced
evidence: [525, 531, 532, 544]
```
