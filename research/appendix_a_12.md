## Appendix A: Chapter 12, portability test manifest (full version)

The manifest below is the long version of the artefact in Chapter 12. Identifiers are illustrative (Nordvik Region), in the book's form HWD-NR-NNSS and TKL-NR-NNSS with NN the chapter number; they are used for this example only and are illustrative. Every threshold, budget and interval is a default to adapt to the workload, the contract and the organisation's risk appetite, and none comes from a source. Keep the file in version control next to the AI Decision Record that cites it, and rerun it at the retest interval. The `rented` variant measures what a cloud tenant can meter; the `owned` variant adds the terms under `owned_adds` (wall power, the rack term, the multi-node job and an owned cost basis). Platform `scope` uses the chapter's five scopes (board or module, node, rack-scale system, SU, cluster); a rented instance is read at node scope. The block in Chapter 12 is a strict subset of this file: every key and value there is the same here.

```yaml
# portability-test.yaml, full version (Chapter 12). Illustrative values; defaults to adapt.
version: 1
owner_role: platform architect
as_of: 2026-12-04
variant: rented                      # rented | owned; owned adds the terms under owned_adds
inputs: {hardware_demand_profile: HWD-NR-1201, token_ledger_target: TKL-NR-1201}  # illustrative identifiers
platforms:                           # rented instances, each read at node scope
  incumbent: {name: platform-a, role: baseline, scope: node}
  candidate: {name: platform-b, role: portability candidate, scope: node}
  exit_target: {name: platform-c, role: exit rehearsal, scope: node}
pinned:                              # software is recorded per platform at run time
  model: open-weight-model-m
  model_hash: to-be-recorded
  precision: fp8
  context_tokens: 8192               # input plus output tokens of every workload must fit
  software:                          # each entry is a name and a version
    platform-a: {engine: to-be-recorded, framework: to-be-recorded, kernel_library: to-be-recorded, collectives: to-be-recorded, driver: to-be-recorded, os: to-be-recorded}
    platform-b: {engine: to-be-recorded, framework: to-be-recorded, kernel_library: to-be-recorded, collectives: to-be-recorded, driver: to-be-recorded, os: to-be-recorded}
    platform-c: {engine: to-be-recorded, framework: to-be-recorded, kernel_library: to-be-recorded, collectives: to-be-recorded, driver: to-be-recorded, os: to-be-recorded}
workloads:
  - {id: w2-prefill, class: W2, input_tokens: 8000, output_tokens: 1, concurrency: [1, 8, 32], latency: {p95_time_to_first_token_ms: 1500}}
  - {id: w3-decode, class: W3, input_tokens: 1024, output_tokens: 512, concurrency: [1, 8, 32, 128], latency: {p95_inter_token_ms: 50}}
  - {id: w4-embed, class: W4, input_tokens: 512, output_tokens: 0, concurrency: [32, 128], latency: {p95_request_ms: 200}}
  - {id: w1-finetune-small, class: W1, steps: 200, optional: true}   # porting and correctness only; no throughput threshold
measure:
  data: buyer-own                    # open benchmarks use random inputs and no prefix caching
  prefix_caching: as-in-production
  repetitions: 3
  warm_up_excluded: true
  ledger_terms:                      # only what a tenant can meter
    tokens_per_second_per_user: {required: true}
    tokens_per_second_per_accelerator: {required: true}
    euro_per_million_tokens: {source: cost model of Chapter 21, basis: contract_price_over_measured_tokens, boundary: instance_only, same_basis_on_all_platforms: true}
porting: {budget_engineer_days: 10, record: [lines_changed, kernels_replaced, libraries_without_equivalent, upstream_patches, translation_tools_used], over_budget_outcome: not-completed-at-this-budget}
correctness: {evaluation_set: held-out, checked_before_speed: true}
thresholds:                          # candidate against incumbent
  quality: {metric: held_out_task_score, direction: higher-is-better, max_relative_drop: 0.01}
  throughput: {term: tokens_per_second_per_accelerator, direction: higher-is-better, ratio: candidate_over_incumbent, workloads: [W2, W3, W4], at: highest_concurrency_meeting_latency, viable_min: 0.70, comparable_min: 0.90, comparable_effect: label_in_report}
  cost: {term: euro_per_million_tokens, direction: lower-is-better, ratio: candidate_over_incumbent, max: 1.25}
  latency_target_met: required
exit:
  rehearsal_max_hours: 48
  rehearsal_metric: hours_to_first_output_within_quality_tolerance   # first output on the held-out set within quality.max_relative_drop
  retest_interval_months: 6
  next_test_date: 2027-06-04         # as_of plus retest_interval_months
  retest_also_when: [engine_major_release, new_hardware_generation, contract_renewal]
licence_checklist:                   # given to legal counsel; no legal reading is made here
  to: legal_counsel
  components: [driver, toolkit, kernel_library, collectives, serving_engine, container_images]
  questions:
    - clauses_on_translation_or_redistribution_of_generated_output
    - closed_binary_kernels_inside_open_engines
    - redistribution_and_audit_rights
    - termination_and_export_terms
evidence: {run_by_buyer_with_stated_method: E1, run_by_vendor: E4, measurer: {independent_of_vendors: true}}
fail_if: [quality_drop_above_max, throughput_below_viable, cost_ratio_above_max, latency_target_not_met, porting_budget_exceeded, exit_rehearsal_over_max_hours]
report:
  contents: [ledger_terms_both_platforms, porting_record, correctness, exit_time, licence_list, pass_fail_per_threshold, grades, next_test_date]
  signed_by: [platform architect, workload owner, independent measurer]
owned_adds:                          # applies only when variant is owned
  platforms_scope: [node, rack-scale system]
  multi_node_job: {largest_in_contract: true, collectives_test: true}
  ledger_terms:
    tokens_per_second_per_rack: {only_where_scope_allows: true}
    joules_per_token_at_wall: {report_only: true, boundary: node_at_wall, cooling_inside: false}
  euro_per_million_tokens_owned_basis: [acquisition, energy, facility_share, assumed_utilisation]   # same basis on all platforms
```
