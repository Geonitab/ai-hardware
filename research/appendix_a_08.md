## Appendix A, Chapter 8: long versions of the artefacts

### A.8.1 Post-silicon watch list (illustrative, Nordvik Region)

```yaml
register: HWD-NR-0801
kind: post-silicon-watch-list
illustrative: true
as_of: 2026-12-04
review_interval_months: 6
next_review: 2027-06-04
owner_role: hardware architect
sponsor_role: architecture board
reviewer_role: independent reviewer
reviewer_rule: re-open at least two cited sources per review
scale: [research, demonstrator, limited_product, product]
rules:
  vendor_statement_moves_up: one class at most, never to product
  promotion_evidence: E1 or E2 at node or wall boundary, equal accuracy, model class in use
  removal: no new evidence for 24 months, or source corrected or withdrawn
  regrade_after_correction_days: 30
  max_entries: 8
entries:
  - id: W-01
    approach: co-packaged optics
    layer: L3
    workload_classes: [W1, W3]
    readiness: product
    best_result_grade: E4
    sources: [837, 838, 839, 841, 842, 844]
    note: vendor-reported gains moved between statements (3.5x, 5x; 10x, 15x)
    promote_when: field data on power and failure rate from a second operator
    second_source_condition: a second supplier offered in the platform bought
  - id: W-02
    approach: digital in-memory inference
    layer: L2
    workload_classes: [W3]
    readiness: product
    best_result_grade: E4
    sources: [816, 817]
    note: one latency result, no energy figure
    promote_when: E1 energy per token at equal accuracy on a decoder model
  - id: W-03
    approach: photonic co-processor
    layer: L1
    workload_classes: [W3, W4]
    readiness: limited_product
    best_result_grade: E5
    sources: [831, 833, 834, 835, 836]
    note: per-channel rate only; modified model in the hybrid demonstration
    promote_when: E1 node-level result including conversion, memory and host
  - id: W-04
    approach: analogue in-memory
    layer: L2
    workload_classes: [W5]
    readiness: demonstrator
    best_result_grade: E2
    sources: [801, 814, 815]
    note: weight-stationary; attention digitised
    promote_when: transformer attention mapped without digital fallback
  - id: W-05
    approach: neuromorphic
    layer: L1
    workload_classes: [W5]
    readiness: demonstrator
    best_result_grade: E2
    sources: [802, 805, 809, 811]
    note: edge parts vendor-reported only
    promote_when: matched transformer-class task at E1
  - id: W-06
    approach: quantum for AI
    layer: none
    workload_classes: []
    readiness: research
    best_result_grade: E2
    sources: [847, 849, 851, 852, 857]
    note: access through EuroHPC for evaluation only
    promote_when: end-to-end resource estimate for a named machine-learning task
  - id: W-07
    approach: superconducting and reversible logic
    layer: L1
    workload_classes: []
    readiness: research
    best_result_grade: E5
    sources: [845, 846]
    promote_when: published chip energy with cooling power inside the boundary
review_log:
  - date: 2026-12-04
    change: register created
    reviewer_role: independent reviewer
```

### A.8.2 From TOPS/W to joules per token, with sensitivity (illustrative)

```python
# Inputs from source 801 (Ambrogio et al., 2023) unless marked A (assumption).
eff = 12.4e12                      # operations per joule, chip-sustained, 8-bit inputs
dev_per_chip = 35e6
dev_per_weight = 140e6 / 45e6      # about 3.1, speech-model mapping
for weights in (7e9, 70e9, 400e9):  # A: model sizes in weights
    for ops_per_weight in (2,):     # A: multiply and accumulate counted as two
        chips = weights * dev_per_weight / dev_per_chip
        chips_obs = weights / 9e6   # 45 million weights over five chips
        joule = weights * ops_per_weight / eff
        print(f"{weights:.0e} weights: {chips:,.0f} to {chips_obs:,.0f} chips, "
              f"{joule*1e3:.2f} mJ per token (weight matrices, chip boundary only)")
```

Output: 7e+09 weights: 622 to 778 chips, 1.13 mJ per token; 7e+10: 6,222 to 7,778 chips, 11.29 mJ; 4e+11: 35,556 to 44,444 chips, 64.52 mJ. The chapter text rounds the 70-billion case to 6,200 chips (using 3.1 devices per weight) and about 7,800.
