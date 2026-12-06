## Appendix A.5: Chapter 5 artefacts (TPUs and custom ASICs)

Three artefacts: the full script behind Table 5.7 of Chapter 5, a template for the five questions of the practical guide, and an illustrative AI Decision Record for Nordvik Region. All values are illustrative or taken from the ledger `research/claims_05.md` as of 2026-12-04; the grade of every derived number is E5.

### A.5.1 Decode ceiling and chip-hour calculator (Python)

```python
"""Chapter 5 worked example: bandwidth-bound decode ceiling per chip-hour.

Reads the YAML block of the worked example (saved as ch05_ceiling.yaml) and prints Table 5.7.
Boundary: chip-hour at list price; excludes KV cache, interconnect, utilisation, power and staff.
Result is a ceiling (a lower bound on chip cost per million tokens), not a measured cost per token.
"""
import sys
import yaml

def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)

def ceiling_tokens_per_s(hbm_gb_s, weight_gb, batch=1):
    """Each decoded token reads all weights once; batch tokens share one read while bandwidth-bound."""
    return batch * hbm_gb_s / weight_gb

def usd_per_million_tokens(usd_per_hour, tokens_per_s):
    return usd_per_hour / (tokens_per_s * 3600.0) * 1.0e6

def compute_ceiling_tokens_per_s(peak_tflops, params_billion, flop_per_param=2):
    """Compute-bound ceiling per chip at the stated peak (precision and dense/sparse as in the source)."""
    return peak_tflops * 1.0e12 / (flop_per_param * params_billion * 1.0e9)

def main(path):
    d = load(path)
    w = d["model"]["weight_gb"]
    print(f"{'part':16s} {'GB/s':>6s} {'USD/h':>8s} {'tok/s b1':>9s} {'USD/M b1':>9s} {'USD/M b64':>10s}")
    for c in d["chips"]:
        t1 = ceiling_tokens_per_s(c["hbm_gb_s"], w)
        print(f"{c['name']:16s} {c['hbm_gb_s']:6d} {c['usd']:8.4f} {t1:9.1f} "
              f"{usd_per_million_tokens(c['usd'], t1):9.2f} "
              f"{usd_per_million_tokens(c['usd'], 64 * t1):10.3f}")
    # Ridge for Ironwood at FP8 (4,614 TFLOPS peak, dense or sparse not stated by the vendor)
    t_c = compute_ceiling_tokens_per_s(4614, d["model"]["parameters_billion"],
                                       d["model"]["flop_per_parameter_per_token"])
    t_b = ceiling_tokens_per_s(7380, w)
    print(f"Ironwood compute ceiling {t_c:,.0f} tok/s; bandwidth ceiling reaches it at batch {t_c / t_b:.0f}")
    # European premium on Google list prices (same product, different region)
    for name, eu, us in (("Ironwood", 13.20, 12.00), ("Trillium", 2.97, 2.70), ("v5e", 1.56, 1.20)):
        print(f"{name}: European list premium {100 * (eu / us - 1):.0f}%")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ch05_ceiling.yaml")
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
vendor_support_lifetime_years: null      # ask; Inf1 support ended less than seven years after launch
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
