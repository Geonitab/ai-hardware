# Appendix A (Chapter 23): long versions of the artefacts

Illustrative formats of the book. Identifiers marked "illustrative" are this chapter's own and are not defined by any source. Every block parses as YAML.

## A.1 Metrics definition for the token ledger in operation (Chapter 23)

The chapter prints an excerpt of this block with the same keys. Boundary names `it_at_ups`, `wall`, and `meter` are those of Chapter 22; `gpu` and `system` are device-level names of this chapter that sit inside `it_at_ups` and map to no Chapter 22 value. The optional keys `unit` and `note` appear only here.

```yaml
metrics_definition:
  version: "2026-12-04"
  owner: "platform operations lead"
  review: "quarterly, and at any driver, DCGM or OpenTelemetry version change"
  stated_with: [model, precision, context_tokens, latency_target_ms]
  boundaries: [gpu, system, it_at_ups, wall, meter]
  evidence_grade: "grade of the weakest input to the figure (E1 to E5)"
  rules: ["one boundary per energy figure", "one goodput definition per figure", "metric name checked against the tool version"]
  terms:
    - term: tokens_counted_output
      metric: "gen_ai.client.inference.usage.output_tokens"
      unit: "{token}"
      note: "counter; includes reasoning tokens; do not sum token attributes over all spans"
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway; tokens as reported by software"
      maturity: "Development; names have changed"
    - term: tokens_counted_input
      metric: "gen_ai.client.inference.usage.input_tokens"
      unit: "{token}"
      note: "counter; includes cached tokens"
      defined_by: "OpenTelemetry GenAI conventions [2315]"
      boundary: "API client or gateway"
      maturity: "Development"
    - term: time_to_first_token
      metric: "histogram, seconds"
      defined_by: "OpenTelemetry GenAI conventions [2314]"
      boundary: "request"
      maturity: "Development"
    - term: time_per_output_token
      metric: "histogram, seconds; (request duration - time to first token) / output tokens after the first"
      defined_by: "OpenTelemetry GenAI conventions [2314]"
      boundary: "request, decode phase"
      maturity: "Development"
    - term: tokens_per_second_per_user
      metric: "tokens_counted_output per request / request duration"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the percentile and the latency target"
      maturity: "derived"
    - term: tokens_per_second_per_accelerator
      metric: "tokens_counted_output / window_seconds / accelerator_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the accelerator count and whether idle devices are counted"
      maturity: "derived"
    - term: tokens_per_second_per_rack
      metric: "tokens_counted_output / window_seconds / rack_count"
      defined_by: "derived by the book; no source defines it"
      boundary: "state the rack definition"
      maturity: "derived"
    - term: gpu_board_power
      metric: "DCGM field 155 (BOARD_POWER_WATTS in current documentation)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU board; not wall power"
      maturity: "vendor documentation; names differ by DCGM release"
    - term: gpu_energy
      metric: "DCGM field 156, millijoules since the driver was loaded"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU board; resets at driver reload, so use deltas"
      maturity: "vendor documentation"
    - term: joules_per_token_gpu
      metric: "DCGM total energy (mJ) delta / tokens_counted_output delta"
      defined_by: "NVIDIA DCGM [2312], derived"
      boundary: "gpu: GPU board only; excludes host CPU, memory, network, conversion, cooling"
      maturity: "vendor documentation; derived"
    - term: joules_per_token_system
      metric: "system energy under the MLPerf Power method / tokens"
      defined_by: "MLPerf Power [2316]"
      boundary: "system: system as submitted; cooling excluded; switches estimated at 10,000-GPU scale"
      maturity: "published method"
    - term: joules_per_token_it_at_ups
      metric: "E_IT, energy measured at every UPS connected to IT equipment, / tokens"
      defined_by: "Delegated Regulation (EU) 2024/1364 for E_IT [2226]"
      boundary: "it_at_ups: IT equipment energy measured at the UPS (EN 50600-4-2 category 1); cooling and conversion before the UPS excluded"
      maturity: "defined for reporting; the token join is the book's"
    - term: joules_per_token_wall
      metric: "facility energy at the supply input / tokens"
      defined_by: "none; E_DC of Regulation 2024/1364 [2226] is the facility-side figure"
      boundary: "wall: supply input before the transfer switchgear, whole building or a stated share"
      maturity: "no source gives a published fleet method"
    - term: joules_per_token_meter
      metric: "facility energy at a named meter / tokens"
      defined_by: "named meter; PUE categories in ISO/IEC 30134-2 [2324]"
      boundary: "meter: state the meter, the PUE category and the share of the building it serves"
      maturity: "no source gives a published fleet method; edition in force unverified"
    - term: gpu_utilisation_driver
      metric: "DCGM field 203 (GPU_UTIL_RATIO in current documentation)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: share of time a kernel runs; not FLOPs achieved"
      maturity: "vendor documentation; a weak indicator [2303]"
    - term: tensor_pipe_activity
      metric: "DCGM profiling field 1004"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: cycles any tensor pipe is active over peak sustained elapsed cycles"
      maturity: "vendor documentation; name differs by version"
    - term: scheduler_allocation
      metric: "allocated GPU-hours / available GPU-hours"
      defined_by: "as in [2302]"
      boundary: "allocation, not use"
      maturity: "operator-defined"
    - term: goodput
      metric: "one of: Meta ETTR, ByteDance effective training time, Google ML Productivity Goodput"
      defined_by: "[2302], [2304], [2317]"
      boundary: "name the definition; state what counts as productive and as elapsed; never compare across definitions"
      maturity: "authors' definitions; not interchangeable"
    - term: model_flops_utilisation
      metric: "observed tokens per second / theoretical maximum at peak FLOPs, forward and backward only"
      defined_by: "PaLM [2318]"
      boundary: "peak depends on the precision and the published peak used"
      maturity: "authors' definition"
    - term: interruption_rate
      metric: "unexpected interruptions per day; MTTF by job size"
      defined_by: "[2301], [2302]"
      boundary: "one fleet and one health-check policy"
      maturity: "operator-defined"
    - term: sdc_suspects
      metric: "count of devices quarantined after a replay or screening mismatch"
      defined_by: "derived by the book from [2309], [2310]"
      boundary: "detected devices only; a lower bound"
      maturity: "derived"
    - term: device_error_counters
      metric: "DCGM XID (230), ECC single and double bit (310 to 313), retired pages (390 to 392), row remapping (393 to 396)"
      defined_by: "NVIDIA DCGM [2312]"
      boundary: "gpu: GPU-reported"
      maturity: "vendor documentation"
    - term: euro_per_million_tokens
      metric: "cost model of Chapter 21 / tokens_counted_output"
      defined_by: "Chapter 21"
      boundary: "cost basis stated there"
      maturity: "derived"
```

## A.2 Interruption log fields (Chapter 23)

```yaml
interruption_log_entry:
  id: "INT-0001"                      # illustrative
  job: "job-name"
  job_gpus: 1024
  class: unexpected                   # planned | unexpected
  cause_class: gpu                    # gpu | gpu_memory | software | network | host_maintenance | corruption_suspected | other
  detected_by: "health check"
  start: "2027-03-01T02:14:00Z"
  recovered: "2027-03-01T02:41:00Z"
  lost_work_minutes: 12
  manual_intervention: false
  device_quarantined: false
```

## A.3 Tenant register (Chapter 23)

```yaml
tenant_register:
  - tenant: "citizen-facing assistant"
    trust: "same organisation, public-facing, restricted data excluded"
    rung: "dedicated node"
    reason: "external users reach the application"
    residual_memory_clearing: true
    patch_policy: "critical 7 days, high 30 days"      # adjustable default
    confidential_computing: "not used; threat model is logical access, pilot considered"
  - tenant: "unit fine-tuning"
    trust: "same organisation, single data classification"
    rung: "MPS"
    reason: "one team, shared quota"
    residual_memory_clearing: true
    patch_policy: "critical 7 days, high 30 days"
    confidential_computing: "not used"
```

## A.4 Retirement record, long version (Chapter 23)

Illustrative format `RDR-HM-2301`; the example gives no instruction for performing any step. The chapter prints an excerpt with three of the five assets and the same keys.

```yaml
retirement_record:
  record: RDR-HM-2301
  ledger_target: TKL-HM-2301
  site: "German colocation, tranche 1"
  trigger: "planned refresh"
  decided_by: "head of security with third-party risk manager"
  contract:
    provider_register_entry: "updated"             # DORA Art 28(3)
    data_return_clause: "applied"                  # DORA Art 30(2)(d)
    exit_plan_checked: true                        # DORA Art 28(8)
  assets:
    - asset: ACC-BASEBOARD-0001
      kind: accelerator_baseboard
      persistent_state: "firmware, vendor to state"
      volatility_statement:
        requested: true
        received: false
        reference: ""
      method: "pending vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: ""
    - asset: BMC-0001
      kind: bmc
      persistent_state: "credentials, logs, firmware, keys"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "vendor reset and erase procedure"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "head of security delegate"
      evidence: "EVD-0002"
    - asset: NIC-DPU-0001
      kind: network_card_or_dpu
      persistent_state: "unknown; vendor to state"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "pending vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: ""
    - asset: SSD-0001
      kind: drive
      persistent_state: "model weights, prompts, caches"
      volatility_statement: {requested: true, received: true, reference: "VND-0003"}
      method: "purge by cryptographic erase"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: "asset manager"
      evidence: "EVD-0004"
    - asset: HOST-FW-0001
      kind: host_firmware_and_tpm
      persistent_state: "BIOS settings, TPM keys"
      volatility_statement: {requested: true, received: false, reference: ""}
      method: "vendor secure erase, pending the vendor statement"
      standard: "NIST SP 800-88 Rev 2"
      verified_by: ""
      evidence: "vendor statement not yet received"
  export_check:
    destination: "inside the Union"
    re_export_considered: true                     # Regulation (EU) 2021/821 Art 2(2)
    annex_i_text_checked: "consolidated 21 September 2026 or later"
    classification_reviewed: true
    authorisation_needed: "not if the item stays inside the Union"
    reviewed_by: "legal counsel"
  weee:
    treatment_channel: "named in contract"
    producer_financing_checked: true               # Directive 2012/19/EU Art 13
  registers_updated:
    ict_asset_inventory: true                      # DORA Art 8(4), 8(6)
    change_record: "CHG-2027-0007"                 # DORA Art 9(4)(e)
    tenant_register: true
    ledger_target: true
  disposition: "resale to a reseller inside the Union"
  status: open
```
