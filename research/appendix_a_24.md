# Appendix A material, Chapter 24 (Choosing hardware)

Long versions of the two artefacts of Chapter 24. Illustrative; every value is an assumption unless a pointer says otherwise.

## A.24.1 AI Decision Record for a hardware choice (as in Chapter 24, with the scores added)

```yaml
# Illustrative AI Decision Record for a hardware choice. Values are assumptions.
record: AIDR-NNNN                 # assigned from the organisation's reserved range
status: proposed                  # proposed | accepted | superseded | withdrawn
as_of: 2026-12-04
title: Serving platform for a live assistant
depth: 3                          # 1 reversible in a quarter, 2 a term or a purchase, 3 a site, grid request or multi-year commitment; set by O2
deciders: [platform architect, workload owner, procurement lead, finance, counsel, independent reviewer]
inputs: {demand_profile: HWD-XX-NNSS, ledger_target: TKL-XX-NNSS, usage_modes: [Mode 1]}
options:
  - {id: O1, class: merchant GPU, sourcing: rented pay-per-use}
  - {id: O2, class: custom ASIC service, sourcing: rented committed}
  - {id: O3, class: merchant GPU, sourcing: colocation}
screens:                          # S1 to S3 pass | fail; S4, S5 open until step 5; S6 a condition
  O1: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O2: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "provider region"}
  O3: {S1: pass, S2: pass, S3: pass, S4: open, S5: open, S6: "liquid-to-air class"}
scoring:
  weights: {ledger_cost: 0.30, latency_fit: 0.25, portability: 0.20, delivery: 0.15, obligations: 0.10}
  weights_fixed_before_scoring: true
  residual_basis: {latency_fit: above S2 threshold, portability: above S5 thresholds, delivery: above S3, obligations: above S6 conditions}
  scores: {O1: [3, 4, 4, 5, 4], O2: [2, 3, 2, 4, 4], O3: [5, 4, 3, 2, 3]}
  rank_first_share: {O1: 0.82, O3: 0.18, O2: 0.00}   # uniform prior; 0.69, 0.31, 0.00 near base; A=O1, B=O2, C=O3
decision: {option: O1, status: provisional, rationale: "first on base weights; S4 and S5 open; rank not robust against O3"}
dissent: [{by: finance, view: "O3 is already cheaper on the 25 per cent list; O1 holds on delivery and portability; trigger 2"}]
assumptions:
  - {id: A1, text: "billable utilisation 0.225, occupancy 0.30, headroom 0.75", grade: E5, owner: workload owner}
  - {id: A2, text: "accounting life 5 years", grade: E5, owner: finance}
  - {id: A3, text: "price of optionality entered as an assumption", grade: E5, owner: finance}
open_items: [time_to_capacity, staff_and_skills, financing_and_residual_value, power_contract, water_heat_retirement]
cost: {euro_per_million_tokens: to_be_measured, basis: contract_price_over_measured_tokens, currency_date: 2026-12-04}
site_power: {route: provider region, envelope_class: "not applicable to O1, liquid-to-air for O3", chip_binding_date: provider}
exit:
  portability_test: {ref: PTS-NN, viable_min: 0.70, equivalent_min: 0.90, cost_ratio_max: 1.25}
  rehearsal_max_hours: 48
  contract: [switching_notice_days, data_return, substitution_right, allocation_change_notice]
obligations_register: ref
review: {date: 2027-06-04, triggers: [new_generation_audited, u_drift_20pct, price_move_20pct, model_change, dated_rule, test_expired]}
```

## A.24.2 Scoring model with robustness check (full script)

```python
import random
CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]      # assumption: base weights, sum 1.0
OPTIONS = {                                   # assumption: ordinal 1 (poor) to 5 (good)
    "A rent merchant GPU": [3, 4, 4, 5, 4],
    "B rent custom ASIC":  [2, 3, 2, 4, 4],
    "C colocate own GPUs": [5, 4, 3, 2, 3],
}
def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))
def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))
def shifted(w, i, new):                       # set weight i, rescale the rest to sum 1
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]
def uniform_prior(rng):                       # prior 1: uniform over all weightings
    g = [rng.gammavariate(1.0, 1.0) for _ in WEIGHTS]
    return [x / sum(g) for x in g]
def near_base_prior(rng):                     # prior 2: each base weight times 0.5 to 2, rescaled
    g = [x * rng.uniform(0.5, 2.0) for x in WEIGHTS]
    return [x / sum(g) for x in g]
print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
for i, x in ((0, 0.34), (0, 0.35), (3, 0.15), (3, 0.10)):   # one weight moved, rest rescaled
    print(CRITERIA[i], x, "->", ranking(shifted(WEIGHTS, i, x))[0])
for name, prior in (("uniform", uniform_prior), ("near base", near_base_prior)):
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(prior(rng))[0]] += 1
    print(name, {k: round(v / n, 2) for k, v in wins.items()})
```
