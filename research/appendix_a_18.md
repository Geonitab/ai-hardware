## Appendix A, Chapter 18: power-supply plan (long versions)

Illustrative. Every input is cited or marked as an assumption. Source numbers refer to the bibliography of Chapter 18 (1801 to 1899); ledger identifiers refer to `research/claims_18_a.md` to `claims_18_d.md`. The short record is in Chapter 18; this is the long version, with the routes, the claim, the reporting duties, the ride-through data and the evidence list.

### A.18.1 Power-supply record for Hansa Mutual (YAML)

```yaml
record: SRD-HM-1801
title: Power-supply section of a site readiness record (illustrative)
as_of: 2026-12-04
status: illustrative                # every figure below is an assumption or a cited value
owner_role: engineering lead
reviewers: [procurement, third_party_risk_manager, legal_counsel]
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
    low: 0.34                       # EirGrid, about 34% of contracted capacity (C18-A27); fleet average of all data centres
    reference: 0.44                   # Ember, 44% of nominal rating, Europe 2024 (C18-A27); fleet average, a reference and not a prediction
    high: 0.70                      # assumption, steady inference estate
    ceiling: 1.0                    # the rating
  intensity_g_per_kwh:              # Ember 2025, lifecycle, generation-based (C18-B44)
    sweden: 35.6
    germany: 334.1
  joules_per_token_at_meter: 5      # assumption, no anchor; one generated token of an unstated model, precision, context and latency
derived:
  hall_energy_gwh: {low: 59.6, reference: 77.1, high: 122.6, ceiling: 175.2}
  share_of_german_data_centre_use_reference_pct: 0.37
  hansa_energy_gwh_reference: 7.7
  hall_tco2e_reference: {germany: 25800, sweden: 2700}
  tokens_per_year_reference: 5.55e13
  tokens_per_second_reference_millions: 1.76
  tokens_per_year_reference_at_2_and_10_j: [1.39e14, 2.78e13]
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
    note: reported lead times of about three years for heavy-duty turbines and up to four for transformers are United States figures
  - route: flexibility
    declared_flexible_share: 0       # counted only when measured
    contractual_obligation: none
claim:
  method: market_based
  matching: annual                   # annual or hourly
  additionality: none_required       # no EU rule for data centres; stated so that it is not assumed
  guarantees_of_origin: to_be_agreed_in_the_contract
  location_based_reported_alongside: true
reporting:
  directive_2023_1791_article_12_and_delegated_regulation_2024_1364: {applies_at_kw: 500, reporter: colocation provider, data_requested_by_hansa: true}
  enefg_11_5: {addressee: data_centre_operator, tenant_status: question_for_chapter_22}
ride_through:
  data_to_obtain: [ups_transfer_logic, disturbances_before_transfer, ramp_rate_mw_per_min, protection_settings]
  reference_ranges:                  # ENTSO-E position paper, recommendations only (C18-D22)
    post_fault_recovery_s: [0.5, 5]
    post_fault_active_power_share: [0.8, 1.0]
    oscillation_limit_hz: [0.01, 50]
evidence:
  - {ledger: C18-B01, source: 1821, grade: E2, note: Swedish queue 8200 MW on 2026-11-01}
  - {ledger: C18-A27, source: 1817, grade: E5, note: use is 34 to 44 percent of contracted capacity or nominal rating (fleet averages); Norway 30 percent of connected capacity}
  - {ledger: C18-B44, source: 1839, grade: E5, note: grid intensity by country, 2025}
  - {ledger: C18-B39, source: 1831, grade: E2, note: renewable energy factor, annual volume basis}
  - {ledger: C18-B58, source: 1890, grade: E2, note: Directive 2023/1791 Article 12, 500 kW reporting duty}
  - {ledger: C18-B57, source: 1883, grade: E2, note: Regulation 2016/1388 Article 3, transmission-connected demand facilities}
review:
  interval_days: 90
  triggers: [rule_change, queue_status_change, contract_change, ride_through_requirement_published]
  next_review: 2027-03-04
sign_off: {accountable: engineering_lead}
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
owner: architecture_board
note: The transmission-grid queue of Svenska kraftnät is not Nordvik's; the grid level of the site decides which queue applies. Load, area, distance to the district-heating network and temperature are set in Chapter 25.
```

### A.18.3 Worked-example calculation (Python)

Recomputes every derived value of the worked example in Chapter 18. The load factors of 0.34 (EirGrid, of contracted capacity) and 0.44 (Ember, of nominal rating), the intensities and the queue figures are cited values; the hall size, Hansa's share, the load factor of 0.70 and the joules per token are assumptions.

```python
"""Recompute the derived values of the Chapter 18 worked example (illustrative inputs)."""
HOURS = 8760
hall_mw = 20.0                       # assumption, at the meter
hansa_mw = 2.0                       # assumption
load_factor = {"low": 0.34, "reference": 0.44, "high": 0.70, "ceiling": 1.0}   # EirGrid, Ember, assumption, rating
intensity = {"sweden": 35.579, "germany": 334.117}             # gCO2e/kWh, Ember 2025
joules_per_token = (2.0, 5.0, 10.0)  # assumptions, no anchor; one generated token of an unstated model
de_use_twh = 21.0                    # German data centres 2025 (Borderstep, federal strategy)

energy_gwh = {k: hall_mw * HOURS * v / 1000 for k, v in load_factor.items()}
print("hall energy GWh:", {k: round(v, 1) for k, v in energy_gwh.items()})
print("Hansa share GWh (reference):", round(hansa_mw * HOURS * load_factor["reference"] / 1000, 1))
print("share of German data-centre use, reference %:", round(energy_gwh["reference"] / (de_use_twh * 1000) * 100, 2))
kwh = energy_gwh["reference"] * 1e6
print("tCO2e at reference, Sweden / Germany:", round(kwh * intensity["sweden"] / 1e6), round(kwh * intensity["germany"] / 1e6),
      "| ratio:", round(intensity["germany"] / intensity["sweden"], 1))
joules = energy_gwh["reference"] * 1e9 * 3600
print("energy J at reference: %.4g" % joules)
for e in joules_per_token:
    tokens = joules / e
    print("J per token", e, "| tokens per year: %.3g" % tokens,
          "| average tokens per second (millions):", round(tokens / (HOURS * 3600) / 1e6, 2))
print("Svenska kraftnät queue: data centres of use queue %:", round(8200 / 26700 * 100, 1),
      "| SE3 of data-centre queue %:", round(6000 / 8200 * 100, 1), "| rise since Nov 2025 %:", round((8200 - 5500) / 5500 * 100, 1),
      "| of national peak %:", round(8200 / 22500 * 100, 1))
print("German first cycle: offers as % of power applied for:", round(23.4 / 156 * 100, 1), "| storage share Q3 2025 %:", round(211 / 270 * 100, 1))
```
