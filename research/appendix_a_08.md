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
entries:                     # best_result_grade: best grade of a figure in Tables 8.1 and 8.2; specifications, roadmaps and reviews are not results
  - id: W-01
    approach: co-packaged optics
    layer: L3
    workload_classes: [W1, W3]
    readiness: limited_product   # vendor statements move an entry one class at most
    best_result_grade: E4
    sources: [837, 838, 839, 841, 842, 844]
    note: three vendor statements on different products and metrics (3.5x, 5x, up to 5x; 10x, 15x); not comparable
    promote_when: field data on power and failure rate from a second operator
    second_source_condition: a second supplier orderable in the platform bought
  - id: W-02
    approach: digital in-memory and in-DRAM inference
    layer: L2
    workload_classes: [W3]
    readiness: limited_product
    best_result_grade: E4
    sources: [816, 817, 818, 819, 826]
    note: one speedup at equal energy (Gimlet Labs, partly modelled), no joules per token
    promote_when: E1 energy per token at equal accuracy on a decoder model
  - id: W-03
    approach: photonic co-processor
    layer: L1
    workload_classes: [W3, W4]
    readiness: limited_product
    best_result_grade: E2        # laboratory results (830, 832); the vendor's product page is E4
    vendor_page_grade: E4
    sources: [830, 831, 832, 833, 834, 835, 836, 866]
    note: per-channel rate only; modified model in the hybrid demonstration; LRZ reports 50 to 84 percent lower power between generations without a workload or boundary; the page tags Gen 2 and Gen 2+ 'Available now' and 'Available as proof of concept'; the LRZ report has a Q.ANT co-author
    promote_when: E1 node-level result including conversion, memory and host
  - id: W-04
    approach: analogue in-memory
    layer: L2
    workload_classes: [W5]
    readiness: limited_product   # Mythic evaluation kit, EnCharge early access; IBM is a demonstrator
    best_result_grade: E2
    sources: [801, 814, 815]
    note: weight-stationary; attention digitised
    promote_when: transformer attention mapped without digital fallback
  - id: W-05
    approach: neuromorphic
    layer: L1
    workload_classes: [W5]
    readiness: demonstrator
    best_result_grade: E4        # NorthPole efficiency, Innatera, Akida; Hala Point specification is E3
    sources: [802, 805, 809, 811]
    note: edge parts vendor-reported only; large systems and edge parts tested on different tasks
    promote_when: matched transformer-class task at E1 for large systems; joules per inference at a stated sensor task at E1 or E2 against a conventional microcontroller for edge parts
  - id: W-06
    approach: superconducting and reversible logic
    layer: L1
    workload_classes: []
    readiness: research
    best_result_grade: E5
    sources: [845, 846]
    promote_when: published chip energy with cooling power inside the boundary
  - id: W-07
    approach: quantum for AI
    layer: none
    workload_classes: []
    readiness: research
    best_result_grade: E2
    sources: [847, 849, 851, 852, 857, 865]
    note: access through EuroHPC for evaluation only
    promote_when: end-to-end resource estimate for a named machine-learning task
review_log:
  - date: 2026-12-04
    change: register created
    reviewer_role: independent reviewer
```

### A.8.2 From TOPS/W to joules per token, with sensitivity (illustrative)

```python
# Inputs from source 801 (Ambrogio et al., 2023) unless marked A (assumption).
eff = 12.4e12                # operations per joule, best of five chips, 8-bit inputs
eff_sys = 6.7e12             # the paper's estimated system-sustained figure
dev_per_chip = 35e6
cases = [                    # (label, weights, devices per weight, operations per joule)
    ("70e9, 3.1 dev/weight (A1, A3)", 70e9, 3.1, eff),
    ("70e9, 2.0 dev/weight (best chip)", 70e9, 2.0, eff),
    ("70e9, system estimate", 70e9, 3.1, eff_sys),
    ("13e9, 3.1 dev/weight", 13e9, 3.1, eff),
    ("7e9, 3.1 dev/weight", 7e9, 3.1, eff),
]
for label, w, dpw, e in cases:
    chips = w * dpw / dev_per_chip
    mj = w * 2 / e * 1e3     # A2: two operations per weight (weight matrices only)
    print(f"{label}: {chips:,.0f} chips, {mj:.2f} mJ per token")
print(f"A5, 9e6 weights per chip (45e6 weights / 5 chips, derived from 801): {70e9 / 9e6:,.0f} chips")
layers, width = 80, 8192     # A4
for ctx in (8192, 131072):
    ops = 4 * layers * width * ctx   # score and value products, two operations each, unscaled
    print(f"attention at {ctx} tokens: {ops:.3e} operations, {ops / 1.4e11:.2f} of the weight operations")
```

Output: 6,200 chips and 11.29 mJ; 4,000 chips and 11.29 mJ; 6,200 chips and 20.90 mJ; 1,151 chips and 2.10 mJ; 620 chips and 1.13 mJ; 7,778 chips at A5; attention 2.147e+10 operations (0.15 of the weight operations) at 8,192 tokens and 3.436e+11 (2.45) at 131,072. Attention runs digitally, at an efficiency the sources do not give, so these counts are not converted to joules. The 11.29 mJ is a floor, at the best chip's efficiency, for the weight matrices at the chip boundary, not joules per token at the wall.
