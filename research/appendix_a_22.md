## Appendix A, Chapter 22: the data-centre disclosure record (long version)

This is the long version of the record in the practical guide of Chapter 22. The format (`DCDR`) is the chapter's own illustration and no instrument defines it. Values marked as assumptions are a design case chosen to sit above the thresholds of Directive (EU) 2023/1791 Articles 12 and 26, not a sizing; Chapter 25 sets the values of the Nordvik Region site. The record in the chapter is an excerpt with the same keys. Every `null` is a figure to be measured or a reason to be written next to it.

```yaml
# DCDR (data-centre disclosure record): illustrative format of Chapter 22.
# The chapter block is an excerpt of this record; the keys are the same.
record: DCDR-NR-2201
as_of: 2026-12-04
reporting_year: 2027                 # assumption: first full year of operation
status: planned                      # planned | operating
owner_role: Head of the technical department
reviewer_role: Legal counsel
site:
  name: Candidate site, Nordvik Region
  type: enterprise                   # enterprise | colocation | co-hosting (Delegated Regulation 2024/1364)
  member_state: SE
  owner_or_manager: Nordvik Region   # Lag (2025:570) 3 §: whoever owns or manages
  municipality: null
  start_date: null
  floor_area_m2: null
scope:
  installed_it_kw: 1200              # assumption: a design case that crosses both thresholds, not a sizing; Chapter 25 sets site values
  rated_energy_input_mw: 1.8         # assumption: 1,200 kW x design ratio of 1.5, the assumed ratio of total to IT power; theoretical maximum at the electricity delivery boundary
  eed_art12_report: true             # installed IT power at least 500 kW
  eed_art26_cba: true                # rated energy input above 1 MW, newly planned
  waste_heat_duty_sweden: proposed   # 4 a § lagen (2014:268), Prop. 2026/27:20, before the Riksdag, undecided
  nis2_service_provider: unresolved  # depends on whether services are offered to others
  security_exemption_claimed: false  # Lag (2025:570) 4 §
eed_data:                            # Delegated Regulation 2024/1364, Annexes II and III
  period: {from: 2027-01-01, to: 2027-12-31}
  energy_mwh:
    e_dc: null                       # at the input, before the supply transfer switchgear
    e_it: null                       # summed over every UPS connected to IT equipment (EN 50600-4-2 category 1)
    e_reuse: null                    # only energy leaving the data-centre boundary
    e_res_tot: null                  # renewable energy
    e_res_guarantees_of_origin: null # guarantees of origin shown separately
  water_m3:
    w_in: null                       # total water input (W_IN); the 2026 act, once in force, uses freshwater input
  heat_c:
    waste_heat_temperature: null
    set_point_temperature: null
  utilisation:
    power_utilisation: null          # Annex VII indicator; its definition in the Regulation was not established (22B-10)
  ict_capacity:
    servers_sert_sum: null           # SERT active-state performance (2019/424) or equivalent
    storage_raw_pb: null
    traffic_provisioned_gb_s: null   # removed once the 2026 act applies
    traffic_eb: {incoming: null, outgoing: null}   # removed once the 2026 act applies
  indicators:
    pue: e_dc / e_it
    wue_m3_per_mwh: w_in / e_it
    erf: e_reuse / e_dc
    ref: e_res_tot / e_dc
label_2026_act:                      # adopted by the Commission 2026-09-21, not shown to be in force on 2026-12-04
  applies_from: 2027-08-15           # expected, once the act is published
  pue_class: null                    # A (at most 1.15) to G (above 1.9)
  wue_class: null                    # A (at most 0.1) to G (above 1.0)
  waste_heat_reuse_ready: null
corporate_links:
  esrs_e1_7_total_energy_mwh: null   # revised ESRS, from financial years starting 2027
  esrs_scope2_location_and_market: null
  esrs_e3_4_water: {withdrawal_m3: null, discharge_m3: null, consumption_m3: null}
token_ledger:                        # voluntary: no instrument requires it
  # boundary mapping (the book's reading): it_at_ups = E_IT; wall = E_DC at the input; meter = a named facility meter,
  # with the share of the building it serves stated (Chapter 23)
  energy_allocation:
    method: null                     # sub_metering | apportionment | dedicated_site
    basis: null                      # the meter, or the stated share and its reason
  blocks:                            # one block per workload class (W1 to W5, Chapter 2)
    - workload: W3
      model: null
      precision: null
      context_tokens: null
      latency_target_ms: null
      tokens_served: null
      tokens_per_s: {per_user: null, per_accelerator: null, per_rack: null}
      joules_per_token: {it_at_ups: null, wall: null, meter: null}   # energy at the boundary x 3.6e9 J per MWh / tokens
      euro_per_million_tokens: null  # Chapter 21 model
  evidence_grade: null               # E1 to E5, for the weakest input
review:
  recomputed_by_second_person: false
  confidentiality_checked_by: null   # trade secrets removed before reporting
  reported_on: null                  # by 15 May of the following year
change_log:
  - {date: 2026-12-04, change: initial record, planned site}
```

The threshold check of the worked arithmetic (Article 51(2) of the AI Act and the guidelines' hardware-based estimate) as a small script. The inputs are the Commission's example inputs (989 × 10^12 FLOP/s, the dense BF16 peak of one H100 SXM, which is half of the 1,979 teraFLOPS that NVIDIA's page lists "with sparsity", and utilisation 0.5); the dense FP8 peak of 1,979 is the book's halving of the page's 3,958. The output is the book's own arithmetic (E5).

```python
"""Hardware-based estimate of cumulative training compute: C = N * L * H * U."""
PEAK_FLOPS = 989e12          # H100 SXM dense BF16 peak, as in the Commission's example (E3)
PEAK_FP8_DENSE = 1979e12     # book's halving of the page's 3,958 TFLOPS with sparsity (assumption)
UTILISATION = 0.5            # the Commission's example value
THRESHOLD = 1e25             # Article 51(2) presumption
INDICATIVE = 1e23            # indicative criterion for a general-purpose AI model

def compute_flop(gpu_hours: float, h=PEAK_FLOPS, u=UTILISATION) -> float:
    return gpu_hours * 3600 * h * u

def gpu_hours_for(flop: float, h=PEAK_FLOPS, u=UTILISATION) -> float:
    return flop / (3600 * h * u)

if __name__ == "__main__":
    print(f"to reach 1e25 FLOP: {gpu_hours_for(THRESHOLD):.2e} H100-hours")
    print(f"same at U=0.3: {gpu_hours_for(THRESHOLD, u=0.3):.2e} H100-hours")
    print(f"Commission example: {compute_flop(370_000):.2e} FLOP")
    print(f"512 accelerators, 90 days: {compute_flop(512 * 90 * 24):.2e} FLOP")
    print(f"same at dense FP8 peak, U=0.5: {gpu_hours_for(THRESHOLD, h=PEAK_FP8_DENSE):.2e} H100-hours")
    print(f"modification criterion (1/3 of 1e23): {gpu_hours_for(INDICATIVE / 3):.2e} H100-hours")
    print(f"fine-tune, 1,000 H100-hours: {compute_flop(1000):.2e} FLOP")
    print(f"10,000 H100 to 1e25, days: {gpu_hours_for(THRESHOLD) / 10_000 / 24:.1f}")
```
