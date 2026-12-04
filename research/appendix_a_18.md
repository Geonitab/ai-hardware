## Appendix A, Chapter 18: power-supply plan (long versions)

Illustrative. Every input is cited or marked as an assumption. Source numbers refer to the bibliography of Chapter 18 (1801 to 1899); ledger identifiers refer to `research/claims_18_a.md` to `claims_18_d.md`. The short record is in Chapter 18; this is the long version, with the routes, the claim, the reporting duties, the ride-through data and the evidence list.

### A.18.1 Power-supply record for Hansa Mutual (YAML)

```yaml
record: SRD-HM-1801
title: Power-supply section of a site readiness record (illustrative)
as_of: 2026-12-04
status: illustrative                # every figure below is an assumption or a cited value
owner_role: head of infrastructure
reviewers: [grid_liaison, sustainability_reporting_lead, third_party_risk_manager, legal_counsel]
subject:
  site: colocation hall, Germany
  connection_holder: colocation provider
  hall_connection_mw: 20            # assumption, at the meter
  hansa_contracted_mw: 2            # assumption
  grid_level: distribution          # assumption; the TSO maturity procedure applies at transmission level
boundary: meter                     # cooling and power conversion inside
assumptions:
  hours_per_year: 8760
  load_factor:
    low: 0.34                       # EirGrid, about 34% of contracted capacity (C18-A27)
    central: 0.44                   # Ember, 44% of nominal rating, Europe 2024 (C18-A27)
    ceiling: 1.0                    # the rating
  intensity_g_per_kwh:              # Ember 2025, lifecycle, generation-based (C18-B44)
    sweden: 35.6
    germany: 334.1
  joules_per_token_at_meter: 5      # assumption, not a measurement; the measured ledger is in Chapter 15
derived:
  hall_energy_gwh: {low: 59.6, central: 77.1, ceiling: 175.2}
  hansa_energy_gwh_central: 7.7
  hall_tco2e_central: {germany: 25800, sweden: 2700}
  tokens_per_year_central: 5.55e13
  tokens_per_second_central_millions: 1.76
routes:
  - route: grid
    holder: colocation provider
    rule_that_allocates: unknown     # order of arrival, readiness cycle or supply condition
    reservation: {status: unknown, evidence: written confirmation from the provider}
    energisation: {status: unknown, evidence: the provider's dated programme}
    time_to_power: {low_months: null, high_months: null, label: unknown}
  - route: contracted_supply
    form: virtual_ppa                # financial settlement; physical delivery stays with the grid
    profile: as_produced             # volume and profile risk with the offtaker
    term_years: null
    status: announced                # no contract yet
  - route: on_site_generation
    status: not_used
    note: lead times of about three years for heavy-duty turbines and up to four for transformers are in the evidence
  - route: flexibility
    declared_flexible_share: 0       # counted only when measured
    contractual_obligation: none
claim:
  method: market_based
  matching: annual                   # annual or hourly
  additionality: none_required       # no EU rule for data centres; stated so that it is not assumed
  guarantees_of_origin: retired_by_provider_for_hansa_share
  location_based_reported_alongside: true
reporting:
  delegated_regulation_2024_1364: {applies_at_kw: 500, reporter: colocation provider, data_requested_by_hansa: true}
  enefg_11_5: {addressee: data_centre_operator, tenant_status: question_for_chapter_22}
ride_through:
  data_to_obtain: [ups_transfer_logic, disturbances_before_transfer, ramp_rate_mw_per_min, protection_settings]
  reference_ranges:                  # ENTSO-E position paper, recommendations only (C18-D22)
    post_fault_recovery_s: [0.5, 5]
    post_fault_active_power_share: [0.8, 1.0]
    oscillation_limit_hz: [0.01, 50]
evidence:
  - {ledger: C18-B01, source: 1821, grade: E2, note: Swedish queue 8200 MW on 2026-11-01}
  - {ledger: C18-A27, source: 1817, grade: E5, note: use is 30 to 44 percent of rating}
  - {ledger: C18-B44, source: 1839, grade: E5, note: grid intensity by country, 2025}
  - {ledger: C18-B39, source: 1831, grade: E2, note: renewable energy factor, annual volume basis}
review:
  interval_days: 90
  triggers: [rule_change, queue_status_change, contract_change, ride_through_requirement_published]
  next_review: 2027-03-04
sign_off: {accountable: head_of_infrastructure, grid_liaison: pending}
```

### A.18.2 Power-supply record for Nordvik Region (YAML)

```yaml
record: SRD-NR-1801
title: Power-supply section for the Nordvik candidate site (illustrative)
as_of: 2026-12-04
status: illustrative
subject: {site: candidate site, connection_holder: Nordvik Region, electricity_area: not_stated_in_profile}
grid_path:
  counterparty: regional_grid_company        # applies in turn to Svenska kraftnät
  rule_that_allocates: order_of_arrival_with_maturity_requirement   # current process; proposals of 2026-04-29 are not rules
  reservation: {status: unknown}
note: Load, area, distance to the district-heating network and temperature are set in Chapter 25.
```

### A.18.3 Worked-example calculation (Python)

Recomputes every derived value of the worked example in Chapter 18. The load factors, intensities and queue figures are the cited values; the hall size, Hansa's share and the joules per token are assumptions.

```python
"""Recompute the derived values of the Chapter 18 worked example (illustrative inputs)."""
HOURS = 8760
hall_mw = 20.0                       # assumption, at the meter
hansa_mw = 2.0                       # assumption
load_factor = {"low": 0.34, "central": 0.44, "ceiling": 1.0}   # EirGrid, Ember, rating
intensity = {"sweden": 35.579, "germany": 334.117}             # gCO2e/kWh, Ember 2025
joules_per_token = 5.0               # assumption, not a measurement
queue_se_mw, queue_se3_mw, peak_se_mw = 8200.0, 6000.0, 22500.0
se_total_twh, se_generation_twh = 136.0, 166.9
ie_metered_gwh, de_offers_mw, de_use_twh = 32986.0, 5600.0, 21.0

energy_gwh = {k: hall_mw * HOURS * v / 1000 for k, v in load_factor.items()}
print("hall energy GWh:", {k: round(v, 1) for k, v in energy_gwh.items()})
print("Hansa share GWh (central):", round(hansa_mw * HOURS * load_factor["central"] / 1000, 1))
print("share of Irish metered electricity at ceiling %:", round(energy_gwh["ceiling"] / ie_metered_gwh * 100, 2))
print("share of Swedish 136 TWh at central %:", round(energy_gwh["central"] / (se_total_twh * 1000) * 100, 3))
print("share of SE data-centre queue %, SE3 queue %, national peak %:",
      round(hall_mw / queue_se_mw * 100, 2), round(hall_mw / queue_se3_mw * 100, 2), round(hall_mw / peak_se_mw * 100, 2))
queue_twh = queue_se_mw * HOURS * load_factor["central"] / 1e6
print("whole Swedish queue at central, TWh:", round(queue_twh, 1),
      "| % of 136 TWh:", round(queue_twh / se_total_twh * 100, 1),
      "| % of 166.9 TWh generation:", round(queue_twh / se_generation_twh * 100, 1))
de_twh = de_offers_mw * HOURS * load_factor["central"] / 1e6
print("German offers 5.6 GW at central, TWh:", round(de_twh, 1), "| against 21 TWh used in 2025:", round(de_twh / de_use_twh * 100))
kwh = energy_gwh["central"] * 1e6
print("tCO2e at central, Sweden / Germany:", round(kwh * intensity["sweden"] / 1e6), round(kwh * intensity["germany"] / 1e6),
      "| ratio:", round(intensity["germany"] / intensity["sweden"], 1))
joules = energy_gwh["central"] * 1e9 * 3600
tokens = joules / joules_per_token
print("energy J at central: %.4g" % joules, "| tokens per year at 5 J/token: %.3g" % tokens,
      "| average tokens per second (millions):", round(tokens / (HOURS * 3600) / 1e6, 2))
print("Svenska kraftnät queue shares: data centres of use queue %:", round(8200 / 26700 * 100, 1),
      "| SE3 of data-centre queue %:", round(6000 / 8200 * 100, 1), "| rise since Nov 2025 %:", round((8200 - 5500) / 5500 * 100, 1),
      "| of national peak %:", round(8200 / 22500 * 100, 1))
```
