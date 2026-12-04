## Appendix A: Chapter 12, portability test manifest (full version)

The manifest below is the long version of the artefact in Chapter 12. Identifiers are illustrative (Nordvik Region); every threshold, budget and interval is a default to adapt to the workload, the contract and the organisation's risk appetite, and none comes from a source. Keep the file in version control next to the AI Decision Record that cites it, and rerun it at the retest interval.

```yaml
# portability-test.yaml, full version (Chapter 12). Illustrative values; defaults to adapt.
test_id: PT-NR-1201
version: 1
as_of: 2026-12-04
owner_role: platform architect
inputs:
  hardware_demand_profile: HWD-NR-1201
  token_ledger_target: TKL-NR-1201
  decision_record: AIDR-1700-range        # the record that cites this report
platforms:
  incumbent:   {name: platform-a, role: baseline,               scope: node}
  candidate:   {name: platform-b, role: portability candidate,  scope: node}
  exit_target: {name: platform-c, role: exit rehearsal,         scope: node}
pinned:                                  # recorded per platform at run time
  model: open-weight-model-m
  model_hash: to-be-recorded
  precision: fp8
  context_tokens: 8192
  latency_target: {p95_inter_token_ms: 50, p95_time_to_first_token_ms: 1500}
  software:
    engine: {name: to-be-recorded, version: to-be-recorded}
    framework: {name: to-be-recorded, version: to-be-recorded}
    kernel_library: {name: to-be-recorded, version: to-be-recorded}
    collectives: {name: to-be-recorded, version: to-be-recorded}
    driver: {version: to-be-recorded}
    os: {version: to-be-recorded}
workloads:
  - {id: w2-prefill, class: W2, input_tokens: 8192, output_tokens: 1,   concurrency: [1, 8, 32]}
  - {id: w3-decode,  class: W3, input_tokens: 1024, output_tokens: 512, concurrency: [1, 8, 32, 128]}
  - {id: w4-embed,   class: W4, input_tokens: 512,  output_tokens: 0,   concurrency: [32, 128]}
  - {id: w1-finetune-small, class: W1, steps: 200, optional: true}
measure:
  data: buyer-own                        # open benchmarks use random inputs and no prefix caching
  prefix_caching: as-in-production
  repetitions: 3
  warm_up_excluded: true
  multi_node_job: {largest_size_in_contract: true, collectives_test: true}
  ledger_terms:
    - {name: tokens_per_second_per_user}
    - {name: tokens_per_second_per_accelerator}
    - {name: tokens_per_second_per_rack, only_where_scope_allows: true}
    - {name: joules_per_token_at_wall, boundary: "node at the wall; state whether cooling is inside"}
    - {name: euro_per_million_tokens, source: "cost model of Chapter 21"}
porting:
  budget_engineer_days: 10
  record: [lines_changed, kernels_replaced, libraries_without_equivalent, upstream_patches, translation_tools_used]
  over_budget_outcome: not-portable-at-this-budget
correctness:
  evaluation_set: held-out
  quality_max_relative_drop: 0.01
  checked_before_speed: true
thresholds:
  throughput_vs_incumbent: {viable: 0.70, equivalent: 0.90}
  cost_ratio_max: 1.25
  latency_target_met: required
exit:
  rehearsal_max_hours: 48
  rehearsal_metric: hours_to_first_correct_token
  retest_interval_months: 6
  retest_also_when: [engine_major_release, new_hardware_generation, contract_renewal]
licence_checklist:                       # given to legal counsel; no legal reading is made here
  components: [driver, toolkit, kernel_library, collectives, serving_engine, container_images]
  questions:
    - clauses_on_translation_or_redistribution_of_generated_output
    - closed_binary_kernels_inside_open_engines
    - redistribution_and_audit_rights
    - termination_and_export_terms
evidence:
  run_by_buyer_under_stated_method: E1
  run_by_vendor: E4
  record_for_each_result: [grade, date, software_versions, boundary]
fail_if:
  - correctness_below_tolerance
  - porting_budget_exceeded
  - exit_rehearsal_not_completed
  - latency_target_not_met
report:
  contents: [ledger_terms_both_platforms, porting_record, correctness, exit_time, licence_list, pass_fail_per_threshold, grades, retest_date]
  signed_by: [platform architect, workload owner, independent measurer]
```
