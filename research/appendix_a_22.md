## Appendix A, Chapter 22: the data-centre disclosure record (long version)

This is the long version of the record in the practical guide of Chapter 22. The format (`DCDR`) is the chapter's own illustration and no instrument defines it. Values marked as assumptions are chosen to sit above the thresholds of Directive (EU) 2023/1791 Articles 12 and 26 for the worked example; Chapter 25 sets the values of the Nordvik Region site. Every `null` is a figure to be measured or a reason to be written next to it.

```yaml
# DCDR (data-centre disclosure record): illustrative format of Chapter 22.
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
  installed_it_kw: 1200              # assumption; nameplate sum of network, server, storage equipment
  rated_energy_input_mw: 1.8         # assumption; theoretical maximum, not measured use
  eed_art12_report: true             # installed IT power at least 500 kW
  eed_art26_cba: true                # rated energy input above 1 MW, newly planned
  waste_heat_duty_sweden: proposed   # 4 a § lagen (2014:268), Prop. 2026/27:20, not in force
  nis2_service_provider: unresolved  # depends on whether services are offered to others
  security_exemption_claimed: false  # Lag (2025:570) 4 §
eed_data:                            # Delegated Regulation 2024/1364, Annexes II and III
  period: {from: 2027-01-01, to: 2027-12-31}
  energy_mwh:
    e_dc: null                       # at the input, before the supply transfer switchgear
    e_it: null                       # at the UPS output (EN 50600-4-2 category 1)
    e_reuse: null                    # only energy leaving the data-centre boundary
    e_res_tot: null                  # renewable energy, with guarantees of origin shown separately
    e_res_guarantees_of_origin: null
  water_m3:
    w_in: null                       # freshwater input
  heat_c:
    waste_heat_temperature: null
    set_point_temperature: null
  utilisation:
    power_utilisation: null          # Annex VII indicator, as defined in the Regulation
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
label_2026_act:                      # adopted by the Commission 2026-09-21, not in force on 2026-12-04
  applies_from: 2027-08-15           # expected, if scrutiny ends without objection
  pue_class: null                    # A (at most 1.15) to G (above 1.9)
  wue_class: null                    # A (at most 0.1) to G (above 1.0)
  waste_heat_reuse_ready: null
corporate_links:
  esrs_e1_7_total_energy_mwh: null   # revised ESRS, from financial years starting 2027
  esrs_scope2_location_and_market: null
  esrs_e3_4_water: {withdrawal_m3: null, discharge_m3: null, consumption_m3: null}
token_ledger:                        # voluntary: no instrument requires it
  boundary: facility_at_meter        # it_at_ups | facility_at_wall | facility_at_meter
  workload: W3                       # W1 to W5, Chapter 2
  model: null
  precision: null
  context_tokens: null
  latency_target_ms: null
  tokens_served: null
  joules_per_token: null             # energy at the boundary x 3.6e9 J per MWh / tokens
  euro_per_million_tokens: null      # Chapter 21 model
  evidence_grade: null               # E1 to E5, for the weakest input
review:
  recomputed_by_second_person: false
  confidentiality_checked_by: null   # trade secrets removed before reporting
  reported_on: null                  # by 15 May of the following year
change_log:
  - {date: 2026-12-04, change: initial record, planned site}
```

The threshold check of the worked arithmetic (Article 51(2) of the AI Act and the guidelines' hardware-based estimate) as a small script. The inputs are the Commission's example inputs (989 × 10^12 FLOP/s, utilisation 0.5); the 989 figure is a vendor peak (E3) not checked against a datasheet. The output is the book's own arithmetic (E5).

```python
"""Hardware-based estimate of cumulative training compute: C = N * L * H * U."""
PEAK_FLOPS = 989e12          # H100 peak, as in the Commission's example (E3, unchecked)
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
    print(f"modification criterion (1/3 of 1e23): {gpu_hours_for(INDICATIVE / 3):.2e} H100-hours")
```
