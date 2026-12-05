# Appendix A material, Chapter 24 (Choosing hardware)

Long versions of the two artefacts of Chapter 24. Illustrative; every value is an assumption unless a pointer says otherwise.

## A.24.1 AI Decision Record for a hardware choice, full form

```yaml
# Illustrative AI Decision Record for a hardware choice (generic: no organisation). Values are assumptions.
record: AIDR-NNNN                 # assigned from the organisation's reserved range
status: proposed                  # proposed | accepted | superseded | withdrawn
as_of: 2026-12-04
title: Serving platform for a live assistant
tier: B                           # A reversible in a quarter, B a term or a purchase, C a site or grid request
deciders: [platform architect, workload owner, procurement lead, finance, counsel]
independent_reviewer: null        # required at tier C
inputs:
  demand_profile: HWD-XX-NNSS
  ledger_target: TKL-XX-NNSS
  usage_modes: [Mode 4]
  workloads: [{class: W2, tier: Live}, {class: W3, tier: Live}]
options:
  - {id: O1, class: merchant GPU, sourcing: rented on demand}
  - {id: O2, class: custom ASIC service, sourcing: rented committed}
  - {id: O3, class: merchant GPU, sourcing: colocation}
screens:                          # pass | fail | open, each with its evidence row and grade
  O1: {S1: pass, S2: pass, S3: pass, S4: "E1 measured on own prompts", S5: pass, S6: provider}
  O2: {S1: pass, S2: pass, S3: pass, S4: "E4, test required", S5: "fail at budget", S6: provider}
  O3: {S1: pass, S2: pass, S3: pass, S4: "E1 measured", S5: pass, S6: "rack class B"}
scoring:
  criteria: [ledger_cost, latency_fit, portability, delivery, obligations]
  weights: {ledger_cost: 0.30, latency_fit: 0.25, portability: 0.20, delivery: 0.15, obligations: 0.10}
  weights_fixed_before_scoring: true
  scores: {O1: [3, 4, 4, 5, 4], O2: [4, 3, 2, 4, 4], O3: [5, 4, 3, 2, 3]}
  rank_first_share: {O1: 0.81, O3: 0.17, O2: 0.02}
decision: {option: O1, rationale: "passes all screens; rank not robust against O3, see dissent"}
dissent:
  - {by: finance, view: "O3 first if utilisation is above plan; trigger 2"}
assumptions:
  - {id: A1, text: "billable utilisation 0.45", grade: E5, owner: workload owner}
  - {id: A2, text: "accounting life 5 years", grade: E5, owner: finance}
  - {id: A3, text: "price of optionality entered as an assumption, no source measures it", grade: E5, owner: finance}
cost: {euro_per_million_tokens: to_be_measured, basis: contract_price_over_measured_tokens, currency_date: 2026-12-04}
site_power: {route: provider region, envelope_class: not_applicable, chip_binding_date: provider}
exit:
  portability_test: {ref: PTS-NN, viable_min: 0.70, equivalent_min: 0.90, cost_ratio_max: 1.25}
  rehearsal_max_hours: 48
  retest_interval_months: 6
  contract: [switching_notice_days, data_return, substitution_right, allocation_change_notice]
  support: {end_of_support: not_applicable, sbom: not_applicable}
obligations_register: {ref: register-NN, instruments: [Directive 2014/24/EU Arts 42 67 68, DORA Art 28(8) if in scope]}
dependency_register: {ref: SDR-NN}
review:
  date: 2027-06-04
  triggers: [new_generation_audited, u_drift_20pct, price_move_20pct, model_change, dated_rule, test_expired]
```

## A.24.2 Scoring model with robustness check (full script)

```python
"""Weighted-sum scoring with a robustness check (illustrative; scores are judgements, not evidence)."""
import random

CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]            # assumption: base weights, sum 1.0
OPTIONS = {                                           # assumption: ordinal 1 (poor) to 5 (good)
    "A rent merchant GPU":  [3, 4, 4, 5, 4],
    "B rent custom ASIC":   [4, 3, 2, 4, 4],
    "C colocate own GPUs":  [5, 4, 3, 2, 3],
}

def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))

def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))

def shifted(w, i, new):
    """Set weight i to `new` and rescale the others so that the sum stays 1."""
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]

def dirichlet(rng, n):
    g = [rng.gammavariate(1.0, 1.0) for _ in range(n)]
    return [x / sum(g) for x in g]

if __name__ == "__main__":
    print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
    for i, name in enumerate(CRITERIA):                # one-at-a-time: weight to 0.40
        r = ranking(shifted(WEIGHTS, i, 0.40))
        print(f"{name:12s} weight 0.40 -> first: {r[0]}")
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(dirichlet(rng, len(CRITERIA)))[0]] += 1
    print("share first over", n, "random weights:", {k: round(v / n, 2) for k, v in wins.items()})
```
